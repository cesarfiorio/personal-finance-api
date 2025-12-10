#  Personal Finance API

A backend system designed to automate financial tracking and balance calculation. This project replaces manual spreadsheet logic with a structured API database solution.

# Project Overview

This API allows users to register, log income/expenses, and instantly retrieve their current financial status. It leverages the power of **Pandas** for real-time data aggregation and **SQLAlchemy** for relational database management.

#  How it works

1.  **Users** are created and stored in a relational SQLite database.
2.  **Transactions** are linked to users via Foreign Keys (Relational Data).
3.  **Balance Calculation:** When a balance is requested, the system queries the database and uses a **Pandas DataFrame** to calculate totals and group expenses by category dynamically.

# Technologies Used

* **FastAPI:** for rapid API development and documentation (Swagger UI).
* **SQLAlchemy:** for database interactions and model mapping.
* **Pandas:** for data manipulation and mathematical logic.
* **Git:** for version control.

This project represents my transition from low-code data tools to full-code engineering solutions.