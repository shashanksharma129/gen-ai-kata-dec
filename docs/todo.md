---

```markdown
# Support Operations Performance Reporting Solution – MVP
## Project Checklist

---

## 1. Project Setup & Environment

- [x] Initialize Python project and virtual environment
- [x] Create `requirements.txt` with dependencies:
    - [x] streamlit
    - [x] pandas
    - [x] plotly
    - [x] openpyxl
    - [x] pyyaml
- [x] Set up folder structure:
    - [x] src/
    - [x] tests/
    - [x] config/
    - [x] data/
- [x] Create sample config file (`config/users.yaml` or `config/users.json`) for user authentication and roles

---

## 2. Data Ingestion & Validation

- [x] Write function to load ticket data Excel file
- [x] Write function to load agent effort data Excel file
- [x] Validate required columns in both files
- [x] Raise descriptive errors for missing columns
- [x] Write unit tests for file loading and validation

---

## 3. Data Cleaning & Standardization

- [x] Implement function to fill missing text fields with "Unknown"/"NA"
- [x] Implement function to fill missing numeric fields with 0
- [x] Remove duplicate ticket IDs
- [x] Validate and parse date fields
- [x] Ensure resolution times are positive
- [x] Cross-check agent IDs between files
- [x] Write unit tests for data cleaning and validation

---

## 4. KPI Computation

- [x] Implement function for ticket volume metrics
    - [x] Total Tickets
    - [x] Tickets by Channel, Priority, Category
- [x] Implement function for SLA compliance (%)
- [x] Implement function for average resolution time (hours)
- [x] Implement function for reopen rate (%)
- [x] Implement function for backlog (pending tickets at month-end)
- [x] Implement function for CSAT metrics
    - [x] Average CSAT
    - [x] % High Satisfaction
    - [x] % Low Satisfaction
- [x] Implement function for productivity metrics
    - [x] Tickets per Agent
    - [x] Ticket Work Utilization (%)
- [x] Write unit tests for each KPI function

---

## 5. Authentication & Access Control

- [x] Write function to read config file and load user credentials/roles
- [x] Implement simple username/password login logic
- [x] Implement role-based access control for dashboard views
- [x] Write unit tests for authentication and role logic

---

## 6. Streamlit Dashboard Skeleton

- [x] Create Streamlit app entry point
- [x] Add login screen using authentication logic
- [x] Implement session management for logged-in users and roles
- [x] Add navigation for dashboard views based on user role

---

## 7. Dashboard Views & Filtering

- [x] Implement Volume & Distribution dashboard view
- [x] Implement SLA & Performance dashboard view
- [x] Implement CSAT dashboard view
- [x] Implement Executive Summary view (auto-identify highlights/improvements)
- [x] Add filtering controls for:
    - [x] Hub
    - [x] Function
    - [x] Month
    - [x] Channel
    - [x] Priority
- [x] Ensure correct KPIs and charts display for selected filters and user role

---

## 8. Export & Notifications

- [x] Add export to Excel/CSV for filtered data
- [x] Enable chart/image download feature (Natively supported by Plotly)
- [x] Implement dashboard pop-up notifications for:
    - [x] Data ingestion errors
    - [x] KPI threshold breaches

---

## 9. Audit Logging

- [x] Implement audit logging for:
    - [x] User logins
    - [x] Export actions
- [x] Store logs in a simple text file
- [x] Write unit tests for logging functionality

---

## 10. Testing Suite

- [x] Write unit tests for:
    - [x] Data handling
    - [x] KPI computation
    - [x] Authentication
    - [x] Logging
- [x] Write integration tests for end-to-end workflow:
    - [x] File upload
    - [x] Dashboard rendering
    - [x] Export
- [x] Simulate user workflows for each persona and verify correct access/views
- [x] Test error scenarios:
    - [x] Missing columns
    - [x] Invalid dates
    - [x] Duplicate IDs
    - [x] Proper alerts

---

## 11. Integration & Final Wiring

- [x] Wire all modules together in Streamlit app
- [x] Ensure full integration of:
    - [x] Data ingestion
    - [x] Cleaning
    - [x] KPI computation
    - [x] Authentication
    - [x] Dashboard views
    - [x] Filtering
    - [x] Export
    - [x] Notifications
    - [x] Logging
- [x] Run final end-to-end tests to verify complete workflow

---

## 12. Deliverables

- [x] Python codebase (Streamlit app, supporting modules)
- [x] Sample config file for user authentication
- [x] Sample input Excel files (CSV files provided as input)
- [x] README with setup instructions

---

```