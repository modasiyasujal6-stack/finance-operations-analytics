# 📊 Finance Operations Analytics Project

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Database-orange?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Business_Logic-blue?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Qwen_2.5-000000?style=for-the-badge&logo=ollama&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-FF6F00?style=for-the-badge)
![RAG](https://img.shields.io/badge/Local_RAG-AI_Assistant-10B981?style=for-the-badge)

### 🚀 End-to-End Finance Analytics & Local AI Solution

From **Synthetic Data Generation → PostgreSQL → SQL Transformations → Power BI Dashboard → [🤖 Local RAG Assistant](#-local-rag-assistant-ollama--chromadb)**

Transforming raw financial transactions into actionable business insights and natural-language Q&A.

</div>

---

# 📖 Project Overview

Finance Operations Analytics is an end-to-end Business Intelligence project designed to monitor an organization's financial performance across **Receivables, Payables, Treasury (Cash Flow), and Budget vs Actual Analysis**.

The project demonstrates a complete analytics pipeline, starting from **synthetic data generation using Python**, storing data in **PostgreSQL**, transforming it using **SQL Views**, and finally building an interactive **Power BI dashboard** for business decision-making.

---

# ❓ Problem Statement

Finance teams often work with large volumes of transactional data spread across multiple systems such as sales, receivables, payables, bank transactions, and budgets.

Because this data is scattered across different tables and systems, management faces several challenges:

🔴 Unable to track outstanding customer receivables efficiently

🔴 Difficult to identify overdue vendor payments

🔴 Limited visibility into daily cash flow and liquidity position

🔴 No centralized monitoring of Budget vs Actual spending

🔴 Heavy dependency on manual Excel reports

A centralized analytics solution was required to transform raw financial data into meaningful business insights.

---

# 🎯 Project Objective

The objective of this project was to build a centralized Finance Operations Analytics Dashboard that enables stakeholders to:

✅ Monitor company financial health

✅ Track receivables and overdue collections

✅ Monitor vendor liabilities and payment efficiency

✅ Analyze cash flow and treasury position

✅ Compare actual spending against planned budgets

✅ Make faster and data-driven financial decisions

---

# ⚙️ Solution Approach

## 🐍 Step 1 — Data Generation

Python was used to generate realistic finance data including:

* Customers
* Vendors
* Sales Transactions
* Receivables
* Payables
* Budget Data
* Expense Entries
* Bank Transactions

---

## 🗄️ Step 2 — Database Layer

Generated data is stored in a normalized PostgreSQL database.

---

## 🧮 Step 3 — SQL Transformation Layer

Business logic was implemented using SQL Views such as:

* Receivables Aging
* Payables Aging
* Running Cash Balance
* Daily Cash Summary
* Monthly Closing
* Budget vs Actual Summary

These transformation layers simplify reporting and improve dashboard performance.

---

## 📊 Step 4 — Power BI Data Modeling

A Star Schema data model was created using Fact and Dimension tables.

Dynamic DAX measures were developed for KPIs including:

* Total Revenue
* Net Profit
* Profit Margin
* Outstanding Receivables
* Outstanding Payables
* Current Cash Balance
* DSO
* DPO
* Budget Variance
* Net Cash Flow

---

## 🎨 Step 5 — Dashboard Development

Interactive dashboards were built for:

###  Executive Dashboard

High-level financial performance overview

###  Receivables Analysis

Collection monitoring and aging analysis

###  Payables Analysis

Vendor liability and payment tracking

###  Treasury / Cash Flow Analysis

Liquidity and cash movement tracking

###  Budget vs Actual Analysis

Budget performance monitoring

###  Data Dictionary

Business definitions and metric explanations

---

# 🛠️ Tech Stack

| Category        | Technologies  |
| --------------- | ------------- |
| Programming     | Python        |
| Database        | PostgreSQL    |
| Query Language  | SQL           |
| BI Tool         | Power BI      |
| Analytics       | DAX           |
| Data Generation | Faker         |
| ORM             | SQLAlchemy    |
| Data Processing | Pandas, NumPy |

---

# 📈 Business Impact

This solution provides a **single source of truth** for finance operations and helps stakeholders:

✅ Improve collection monitoring

✅ Identify overdue receivables and payables

✅ Track cash position in real time

✅ Analyze budget utilization across departments

✅ Reduce manual reporting efforts

✅ Enable faster financial decision-making

---

# 🏗️ Project Architecture

```text
Python Data Generator
        │
        ▼
PostgreSQL Database
        │
        ▼
SQL Views & Transformations
        │
        ▼
Power BI Data Model
        │
        ▼
DAX Measures
        │
        ▼
Interactive Dashboard
        │
        ▼
Business Insights
```

---

# 📌 Key Features

### 🔹 Data Engineering

* Automated synthetic financial data generation
* Normalized PostgreSQL database design
* SQL View-based transformation layer

### 🔹 Analytics

* Receivables Aging Analysis
* Payables Aging Analysis
* Cash Flow Monitoring
* Budget Variance Analysis

### 🔹 Business Intelligence

* Executive KPI Dashboard
* Interactive Drill-Down Reports
* Financial Performance Tracking
* Department-wise Analysis

### 🔹 Documentation

* Data Dictionary
* Metric Definitions
* Business KPI Documentation

---

# 🚀 Key Skills Demonstrated

###  Power BI

* Dashboard Design
* Interactive Reporting
* Data Storytelling
* KPI Monitoring

###  SQL

* Complex Queries
* Views
* Aggregations
* Financial Calculations

###  Python

* Synthetic Data Generation
* Data Processing
* Automation

###  Data Modeling

* Star Schema
* Fact & Dimension Tables
* Relationship Management

---

# Future Enhancements

*  Scheduled ETL Pipelines
*  Power BI Service Deployment
*  Row-Level Security (RLS)
*  Automated Data Refresh
*  Automated Financial Reporting

---

---

## 🤖 Local RAG Assistant (Ollama + ChromaDB)

To enable natural-language Q&A over finance policies and operational database records **without any cloud API costs or data privacy risks**, this project includes a modular, 100% local Retrieval-Augmented Generation (RAG) pipeline.

### 🏗️ Architecture
```text
PostgreSQL (finance_ops) + Policy SOPs (rag_docs/)
        │
        ▼  (build_docs_and_ingest.py)
Ollama (nomic-embed-text) ──► Vector Embeddings ──► ChromaDB (local store)
                                                          │
                                                          ▼  (Top-k Retrieval)
User Question ──► ask_rag.py ──► Ollama (qwen2.5:3b) ──► Grounded Answer + Sources
```

### 🛠️ Tech Stack (RAG Module)
* **LLM (Local Inference):** Ollama (`qwen2.5:3b`)
* **Embeddings:** Ollama (`nomic-embed-text`)
* **Vector Database:** ChromaDB (`finance_ops_rag` collection)
* **Structured Data Source:** PostgreSQL (`finance_ops` metadata & memos)
* **Unstructured Data Source:** Markdown Policy SOPs (`credit_policy.md`, `payables_policy.md`, `budget_policy.md`)
* **Environment Management:** `python-dotenv`, `pathlib` (root-relative paths)

### ✨ Key Features
* **100% Local & Private:** Zero external LLM API calls; financial data stays entirely on-premises.
* **Source Citation:** Every response cites the exact policy document or database source used.
* **Hallucination Guardrails:** Strict context-only prompting ensures out-of-scope queries return an honest *"I don't know"* instead of fabricated rules.

### 🚀 How to Run Locally

1. **Install RAG dependencies**
   ```bash
   pip install -r requirements_rag.txt
   ```

2. **Configure environment variables**
   Copy `.env.example` to `.env` and update your local PostgreSQL credentials:
   ```bash
   cp .env.example .env
   ```

3. **Start Ollama & pull required models**
   ```bash
   ollama pull nomic-embed-text
   ollama pull qwen2.5:3b
   ```

4. **Ingest SOPs & database records into ChromaDB**
   ```bash
   python rag/build_docs_and_ingest.py
   ```

5. **Ask questions via CLI**
   ```bash
   python rag/ask_rag.py
   ```

### 🧪 Sample Verified Queries
* *"Which SOP applies when a customer has overdue receivables?"* → Retrieves `credit_policy.md` (`> 30 days` overdue → soft hold).
* *"Which vendors have payment terms under 15 days?"* → Retrieves `payables_policy.md` + matching `vendors_payables` records.
* *"What does our budget policy say about variance?"* → Retrieves `budget_policy.md` (`> 10%` variance threshold) + `budget_variance` notes.
* *"What is our refund policy for international shipping?"* → Correctly declines to answer (negative/grounding test passed).

---

# 👨‍💻 Author

## Sujal Modasiya

Data Analyst & Engineer passionate about Finance Analytics, SQL, Python, and Business Intelligence.

This project was built to demonstrate practical skills in building a complete analytics solution from data generation to executive-level reporting.

---

⭐ If you found this project useful, consider giving it a star.
