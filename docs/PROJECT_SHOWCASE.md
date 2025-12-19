# Support Operations Performance Reporting Dashboard

> A robust, role-based analytics solution for tracking Support KPIs, SLA performance, and Customer Satisfaction.

## 📖 Project Overview
This project is a **Streamlit-based BI Dashboard** designed to provide real-time visibility into support operations. It ingests raw ticket and effort data to calculate critical KPIs, visualize trends, and provide actionable insights for different stakeholders (Analysts, Managers, CXOs).

## 🚀 Key Features

*   **Role-Based Access Control (RBAC)**: Secure login with tailored views for Analysts, Managers, and Executives.
*   **Automated Data Pipeline**: Ingests CSV/Excel data, validates schema, and cleans dirty data automatically.
*   **Comprehensive KPI Engine**: Calculates SLA Compliance, Resolution Time, CSAT, Backlog, Reopen Rate, and Agent Utilization.
*   **Hub Comparison Architecture**: Dedicated tabs in every view to explicitly compare performance between Hub A and Hub B.
*   **Executive Summary**: Auto-generated "Management Summary" highlighting top achievements and critical improvement areas.
*   **Audit Logging**: Tracks user logins and data export actions for compliance.

## 🛠️ Architecture & Tech Stack

*   **Frontend**: Streamlit (Python)
*   **Data Processing**: Pandas, NumPy
*   **Visualization**: Plotly Express
*   **Configuration**: YAML
*   **Testing**: Unittest

### System Data Flow
```mermaid
graph LR
    RawData[CSV Inputs] --> DataHandler[Data Cleaning & Validation]
    DataHandler --> KPIEngine[KPI Computation]
    KPIEngine --> Dashboard[Streamlit UI]
    Config[User Config] --> Auth[Auth Module]
    Auth --> Dashboard
    Dashboard --> Exports[CSV/Excel Reports]
```

## 📐 Coding Principles & Best Practices

This project was built adhering to industry-standard software engineering principles:

### 1. Modularity (Separation of Concerns)
The codebase is structured to isolate responsibilities:
*   `src/data_handler.py`: Pure ETL logic.
*   `src/kpi_engine.py`: Pure business logic (stateless functions).
*   `src/auth.py`: Security logic.
*   `src/app.py`: UI and composition layer.

### 2. Single Responsibility Principle (SRP)
Every function performs exactly one task.
*   *Example*: `compute_sla_compliance()` calculates a percentage. It does not fetch data, nor does it format it for display.

### 3. Defensive Programming
*   **Schema Validation**: Input files are checked for required columns before processing.
*   **Error Handling**: The app gracefully handles missing files, empty datasets, or divide-by-zero errors.

### 4. DRY (Don't Repeat Yourself)
*   Reused calculation logic across multiple dashboard views.
*   Shared components for rendering comparison metrics and charts.

### 5. Testability
*   The modular design allows for 100% unit test coverage of the business logic (`kpi_engine`) and data transformations (`data_handler`) without needing to spin up the UI.

## 📂 Project Structure

```text
gen-ai-dec-shashank/
├── config/
│   └── users.yaml         # User credentials and roles
├── data/                  # Raw data directory
├── src/
│   ├── app.py             # Main application entry point
│   ├── auth.py            # Authentication logic
│   ├── data_handler.py    # Data ingestion and cleaning
│   ├── kpi_engine.py      # KPI calculation algorithms
│   └── logger.py          # Audit logging
├── tests/                 # Unit and Integration tests
├── requirements.txt       # Python dependencies
└── README.md              # Setup instructions
```

## 🏃 How to Run

1.  **Install Dependencies**:
    ```bash
    uv sync
    ```
2.  **Start the Dashboard**:
    ```bash
    uv run streamlit run src/app.py
    ```
3.  **Login**:
    *   **User**: `cxo`
    *   **Password**: `cxopass`
