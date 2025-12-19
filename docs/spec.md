---

# Support Operations Performance Reporting Solution – MVP Specification

## 1. Overview & Problem Statement

OrionEdge Corp. operates two Shared Service Centers (Hub A: India, Hub B: Europe) supporting IT, HR, and Finance. Reporting is fragmented due to disparate systems (ServiceNow, Jira Service Management), manual data handling, and lack of unified visibility.  
**Objective:** Build a Python-based, locally deployed Streamlit dashboard that ingests monthly Excel files, standardizes data, computes KPIs, and provides automated, role-based reporting for leadership.

---

## 2. Architecture & Technology Choices

- **Language:** Python 3.x
- **Framework:** Streamlit (dashboard UI)
- **Visualization:** Plotly (charts), Streamlit built-ins
- **Authentication:** Simple username/password, managed via a config file (YAML/JSON)
- **Data Storage:** In-memory (Pandas DataFrames); no persistent database for MVP
- **Deployment:** Local machine; no cloud or external integrations

---

## 3. Data Ingestion & Handling

### Input Files

- **Ticket Data:** Excel file with columns  
  `ticket_id, hub, function, channel, created_datetime, resolved_datetime, status, priority, sla_target_hours, assigned_agent_id, requester_department, category, csat_score, reopened_flag`
- **Agent Effort Data:** Excel file with columns  
  `agent_id, hub, function, month, total_working_hours, ticket_work_hours`

### Data Consistency & Validation

- **Missing Values:**  
  - Text fields (e.g., csat_score, priority, channel, category): Populate with `"Unknown"` or `"NA"`
  - Numeric fields: Populate with `0` if appropriate
- **Validation Checks:**  
  - Remove duplicate `ticket_id`
  - Validate date fields (parseable, logical order)
  - Ensure positive resolution times
  - Cross-check agent IDs between files
  - Flag and alert on ingestion errors (dashboard pop-up)

### Data Model

- Standardize all columns to a unified schema
- Store monthly data in memory for analysis and visualization

---

## 4. KPI Computation

For each month, hub, and function, compute:

| Category      | Metrics                                      |
|---------------|----------------------------------------------|
| Volume        | Total Tickets, Tickets by Channel, Priority, Category |
| Performance   | SLA Compliance (%), Avg Resolution Time (hours), Reopen Rate (%) |
| Backlog       | Total pending tickets at month-end           |
| Satisfaction  | Average CSAT, % High Satisfaction, % Low Satisfaction |
| Productivity  | Tickets per Agent, Ticket Work Utilization (%) |

- **SLA Compliance:** % of tickets resolved within `sla_target_hours`
- **Avg Resolution Time:** Mean of (resolved_datetime - created_datetime)
- **Reopen Rate:** % of tickets with `reopened_flag` true
- **CSAT:** Average and distribution of `csat_score`
- **Productivity:** Tickets per agent, ticket work hours vs. total working hours

---

## 5. Dashboard & Reporting

### Views

1. **Volume & Distribution:**  
   - Trends over time, breakdown by hub, function, channel
2. **SLA & Performance:**  
   - Hub A vs. Hub B comparison, Top 5 worst-performing categories
3. **CSAT View:**  
   - Average scores and trends per hub/function
4. **Executive Summary:**  
   - Last month’s KPIs, Top 3 improvement areas, Top 3 highlights (auto-identified by KPI trends)

### Features

- **Role-Based Access:**  
  - Reporting Analyst: Full data/filter access  
  - Support Manager: Functional KPIs, bottleneck identification  
  - CXO: High-level global trends, executive summary
- **Authentication:**  
  - Simple username/password, managed via config file
- **Filtering:**  
  - By hub, function, month, channel, priority (all roles)
- **Export:**  
  - Download filtered data as Excel/CSV  
  - Download charts as images  
  - Generate PDF summary (optional for MVP)
- **Notifications:**  
  - Dashboard pop-ups for ingestion errors, KPI threshold breaches

---

## 6. Error Handling & Logging

- **Ingestion Errors:**  
  - Validate files on upload; show pop-up alerts for missing/invalid data
- **Audit Logging:**  
  - Track user logins and export actions (simple log file)
- **Security:**  
  - Access restricted by authentication; no additional masking/encryption for MVP

---

## 7. Testing Plan

- **Unit Tests:**  
  - Data ingestion, cleaning, and validation functions
  - KPI computation logic
  - Authentication and role-based access
- **Integration Tests:**  
  - End-to-end workflow: file upload → dashboard rendering → export
- **User Acceptance:**  
  - Simulate each persona’s workflow and verify correct views/filters
- **Error Scenarios:**  
  - Test with missing columns, invalid dates, duplicate IDs, and ensure proper alerts

---

## 8. Future Considerations (Out of Scope for MVP)

- Cloud deployment, SSO integration, multi-language support, persistent database, advanced user management, external system integrations, backup/recovery, and documentation.

---

## 9. Deliverables

- Python codebase (Streamlit app, supporting modules)
- Sample config file for user authentication
- Sample input Excel files
- README with setup instructions

---
