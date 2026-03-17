💰 Personal Finance API

A backend system that replaces manual spreadsheet logic with a structured API and relational database solution — automating financial tracking, expense categorization, and balance calculation in real time.

<img width="1359" height="911" alt="image" src="https://github.com/user-attachments/assets/0c227c64-fd5d-4e05-9f06-b25b582a2376" />

📌 Project Overview
This API allows users to register, log income and expenses, and instantly retrieve their current financial status. Built with FastAPI, async SQLAlchemy, and SQLite, it demonstrates a clean transition from low-code tools (Excel/Power BI) to full-code backend engineering.
The problem it solves: Manual spreadsheet-based finance tracking is slow, error-prone, and doesn't scale. This API automates the entire flow — from transaction registration to real-time balance aggregation — through structured endpoints.

⚙️ How It Works

Users are created and stored in a local SQLite database (finance.db) via async SQLAlchemy
Transactions (income or expense) are linked to users via Foreign Keys
Balance Calculation — when a balance is requested, the system queries the database and uses a Pandas DataFrame to calculate totals and group expenses by category dynamically


🛠️ Tech Stack
TechnologyVersionRoleFastAPI0.122API framework + auto Swagger UI documentationSQLAlchemy (Async)2.0Async ORM for database interactions and model mappingaiosqlite0.21Async SQLite driverPandas2.3Data aggregation and balance calculation logicPydantic v22.12Data validation and serialization schemasPoetry—Dependency management and virtual environmentPython3.13Runtime

🚀 Getting Started
Prerequisites

Python 3.13+
Poetry

Installation
bash# Clone the repository
git clone https://github.com/cesarfiorio/personal-finance-api.git
cd personal-finance-api

# Install dependencies
poetry install

# Run the API
poetry run uvicorn main:app --reload
Access the API docs
Once running, open your browser at:
http://127.0.0.1:8000/docs
FastAPI generates interactive Swagger UI documentation automatically.

📡 API Endpoints
MethodEndpointDescriptionPOST/users/Create a new userGET/users/List all usersPOST/transactions/Log an income or expenseGET/transactions/List all transactionsDELETE/transactions/{transaction_id}Delete a transactionGET/users/{user_id}/balanceGet current balance + breakdown by category
Example: Balance Response
json{
  "user_id": 1,
  "current_balance": -245.90,
  "summary_by_category": {
    "Lazer": -45.90,
    "Alimentação": -120.00,
    "Salário": 500.00
  }
}

🗂️ Project Structure
personal-finance-manager-api/
├── main.py          # API routes and application logic
├── models.py        # SQLAlchemy ORM models (User, Transaction)
├── schemas.py       # Pydantic v2 validation schemas
├── database.py      # Async engine, session and table creation
├── client.py        # HTTP client for manual API testing
├── pyproject.toml   # Poetry dependency management
└── finance.db       # SQLite database (auto-generated, gitignored)

💡 Key Technical Decisions

Async SQLAlchemy + aiosqlite — fully async database layer, ready to migrate to PostgreSQL or any production database
Pydantic v2 — strict data validation with EmailStr and from_attributes config for ORM compatibility
Pandas for aggregation — vectorized operations for balance calculation instead of Python loops
FastAPI lifespan — uses the modern @asynccontextmanager lifespan pattern for database initialisation on startup
Poetry — clean, reproducible dependency management


🧠 Background & Motivation
This project was built as part of my transition from low-code data tools (Power BI, Power Automate, Excel) to full-code backend engineering. It reflects real-world patterns I've applied professionally — such as replacing manual workflows with automated, structured, data-driven systems.
At StubHub/Viagogo, I built similar solutions using Snowflake, Python (Streamlit + Pandas), and SQL pipelines to track financial risk in real time. This project applies those same principles in a backend API context.

👤 Author
Cesar Augusto Fiorio Ortiz
Data Analyst & Process Analyst @ StubHub/Viagogo
📍 Limerick, Ireland
