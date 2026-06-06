# Financial Document Analyzer

An AI-assisted system that ingests financial documents (PDF / scanned), extracts
structured data, reconciles invoices against payments, flags delayed and anomalous
payments, and answers natural-language questions over the data using RAG.

Built as an end-to-end learning project. Stack: FastAPI + PostgreSQL + React + LangChain.

## Project status

- [x] Phase 0 — Foundation & project setup
- [ ] Phase 1 — Document parsing & storage
- [ ] Phase 2 — Reconciliation & delay detection
- [ ] Phase 3 — RAG natural-language query interface
- [ ] Phase 4 — React dashboard
- [ ] Phase 5 — Auth & hardening
- [ ] Phase 6 — Docker, deployment, CI/CD

## Local setup

```bash
# 1. Clone and enter
git clone <your-repo-url> && cd findoc-analyzer

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy environment template and fill in values
cp .env.example .env

# 5. Run the API (added in Phase 1)
uvicorn app.main:app --reload
```

## Project structure

```
findoc-analyzer/
├── app/                 # Application source code (a Python package)
│   ├── api/             # HTTP route handlers (endpoints)
│   ├── core/            # Config, settings, shared utilities
│   ├── models/          # Database models (SQLAlchemy ORM)
│   ├── schemas/         # Pydantic schemas (request/response shapes)
│   ├── services/        # Business logic (parsing, reconciliation, RAG)
│   └── main.py          # FastAPI app entry point (Phase 1)
├── tests/               # Test suite
├── scripts/             # One-off scripts and utilities
├── data/uploads/        # Local uploaded documents (git-ignored)
├── requirements.txt     # Pinned dependencies
├── .env.example         # Template for environment variables
├── .gitignore
└── README.md
```
