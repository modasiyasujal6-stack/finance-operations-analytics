import os
import psycopg2
import requests
import chromadb
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # E:\RAG_Imp_finance_project
CHROMA_PATH = str(BASE_DIR / "chroma_finance_db")
DOCS_DIR = str(BASE_DIR / "rag_docs")

load_dotenv()

PG_CONFIG = {
    "host": os.getenv("PG_HOST", "localhost"),
    "port": int(os.getenv("PG_PORT", "5432")),
    "dbname": os.getenv("PG_DB", "postgres"),
    "user": os.getenv("PG_USER", "postgres"),
    "password": os.getenv("PG_PASSWORD", "postgres"),
}

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
CHROMA_PATH = "../chroma_finance_db"
COLLECTION_NAME = "finance_ops_rag"
DOCS_DIR = "../rag_docs"


def get_embedding(text: str) -> list[float]:
    resp = requests.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={"model": EMBED_MODEL, "prompt": text},
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["embedding"]


def write_fake_policy_docs():
    os.makedirs(DOCS_DIR, exist_ok=True)
    policies = {
        "credit_policy.md": (
            "# Credit & Receivables SOP (Fake Policy)\n"
            "- Customers with overdue receivables > 30 days should be placed on soft hold.\n"
            "- Partial payments require verification against bank_transactions inflow reference_id.\n"
            "- Credit limit breaches require CFO approval before issuing new sales invoices.\n"
        ),
        "payables_policy.md": (
            "# Vendor Payables SOP (Fake Policy)\n"
            "- Vendors with payment_terms <= 15 days get priority clearing.\n"
            "- Any payable bill past due_date must be flagged in weekly finance review.\n"
        ),
        "budget_policy.md": (
            "# Budget Variance SOP (Fake Policy)\n"
            "- Department expenses exceeding monthly budget by > 10% require variance commentary.\n"
            "- Manual bank transactions must include a clear description and account mapping.\n"
        ),
    }
    for fname, content in policies.items():
        with open(os.path.join(DOCS_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)


def fetch_db_documents() -> list[tuple[str, str, dict]]:
    conn = psycopg2.connect(**PG_CONFIG)
    cur = conn.cursor()
    cur.execute("SET search_path TO finance_ops;")

    docs = []

    cur.execute("""
        SELECT
            c.customer_id,
            c.customer_name,
            c.industry,
            c.credit_limit,
            COUNT(r.receivable_id) AS inv_count,
            COALESCE(SUM(r.amount_due - r.amount_received), 0) AS open_balance,
            COALESCE(SUM(CASE WHEN r.due_date < CURRENT_DATE AND r.status <> 'closed'
                             THEN (r.amount_due - r.amount_received) ELSE 0 END), 0) AS overdue_balance
        FROM finance_ops.customers c
        LEFT JOIN finance_ops.receivables r ON r.customer_id = c.customer_id
        GROUP BY c.customer_id, c.customer_name, c.industry, c.credit_limit
        ORDER BY c.customer_id
        LIMIT 10;
    """)
    for cid, name, industry, limit, inv_cnt, open_bal, overdue_bal in cur.fetchall():
        text = (
            f"[Customer Memo] {name} (ID: {cid}, Industry: {industry or 'N/A'}). "
            f"Credit Limit: INR {limit or 0}. Open Invoices: {inv_cnt}. "
            f"Open Receivable Balance: INR {open_bal}. Overdue Balance: INR {overdue_bal}."
        )
        docs.append((f"cust_{cid}", text, {"source": "customers_receivables", "customer_id": cid}))

    cur.execute("""
        SELECT
            v.vendor_id,
            v.vendor_name,
            v.category,
            v.payment_terms,
            COUNT(p.payable_id) AS bill_count,
            COALESCE(SUM(p.amount_due - p.amount_paid), 0) AS open_payable,
            COALESCE(SUM(CASE WHEN p.due_date < CURRENT_DATE AND p.status <> 'paid'
                             THEN (p.amount_due - p.amount_paid) ELSE 0 END), 0) AS overdue_payable
        FROM finance_ops.vendors v
        LEFT JOIN finance_ops.payables p ON p.vendor_id = v.vendor_id
        GROUP BY v.vendor_id, v.vendor_name, v.category, v.payment_terms
        ORDER BY v.vendor_id
        LIMIT 10;
    """)
    for vid, name, cat, terms, bill_cnt, open_pay, overdue_pay in cur.fetchall():
        text = (
            f"[Vendor Memo] {name} (ID: {vid}, Category: {cat or 'N/A'}, Terms: {terms or 0} days). "
            f"Bills: {bill_cnt}. Open Payable: INR {open_pay}. Overdue Payable: INR {overdue_pay}."
        )
        docs.append((f"vend_{vid}", text, {"source": "vendors_payables", "vendor_id": vid}))

    cur.execute("""
        SELECT
            b.department,
            DATE_TRUNC('month', b.month)::date AS m_date,
            b.budget_amount,
            COALESCE(e.spent, 0) AS actual_spent
        FROM finance_ops.budget b
        LEFT JOIN (
            SELECT department, DATE_TRUNC('month', expense_date)::date AS m_date, SUM(expense_amount) AS spent
            FROM finance_ops.expense_entries
            GROUP BY department, DATE_TRUNC('month', expense_date)::date
        ) e ON e.department = b.department AND e.m_date = DATE_TRUNC('month', b.month)::date
        ORDER BY m_date, b.department
        LIMIT 10;
    """)
    for idx, (dept, m_date, bud, spent) in enumerate(cur.fetchall()):
        variance = (spent or 0) - (bud or 0)
        text = (
            f"[Budget Note] Department: {dept}, Month: {m_date}. "
            f"Budget: INR {bud or 0}, Actual Expense: INR {spent or 0}, Variance (Spent-Budget): INR {variance}."
        )
        docs.append((f"bud_{idx}", text, {"source": "budget_variance", "department": dept}))

    cur.close()
    conn.close()
    return docs


def chunk_text(text: str, size: int = 500, overlap: int = 80) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += max(1, size - overlap)
    return chunks


def main():
    write_fake_policy_docs()

    client = chromadb.PersistentClient(path=CHROMA_PATH)
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = client.create_collection(name=COLLECTION_NAME)

    all_records = []

    for fname in sorted(os.listdir(DOCS_DIR)):
        path = os.path.join(DOCS_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        for i, ch in enumerate(chunk_text(content)):
            all_records.append((f"policy_{fname}_{i}", ch, {"source": fname}))

    for doc_id, text, meta in fetch_db_documents():
        all_records.append((doc_id, text, meta))

    ids = [r[0] for r in all_records]
    documents = [r[1] for r in all_records]
    metadatas = [r[2] for r in all_records]
    print(f"Total documents to embed: {len(documents)}", flush=True)
    embeddings = []
    for i, doc in enumerate(documents, 1):
        print(f"Embedding {i}/{len(documents)}...", flush=True)
        embeddings.append(get_embedding(doc))

    collection.add(ids=ids, documents=documents, metadatas=metadatas, embeddings=embeddings)
    print(f"Ingested {len(ids)} chunks into ChromaDB at {CHROMA_PATH}")


if __name__ == "__main__":
    main()
