---

# 1. High-Level Blueprint

1. **Project Setup & Environment**
2. **Config File for Authentication & Roles**
3. **Data Ingestion & Validation**
4. **Data Cleaning & Standardization**
5. **KPI Computation Module**
6. **Role-Based Authentication Logic**
7. **Streamlit Dashboard Skeleton**
8. **Dashboard Views & Filtering**
9. **Export & Download Features**
10. **Notifications & Error Handling**
11. **Audit Logging**
12. **Testing Suite**
13. **Integration & Wiring**

---

# 2. Iterative Chunks

## Chunk 1: Project Foundation
- Set up Python environment and dependencies
- Create project structure
- Implement config file for user roles/authentication

## Chunk 2: Data Handling
- Build data ingestion functions for Excel files
- Implement validation and error handling
- Standardize and clean data

## Chunk 3: KPI Computation
- Develop KPI calculation functions
- Unit test KPI logic

## Chunk 4: Authentication & Access Control
- Implement simple username/password authentication
- Role-based access logic

## Chunk 5: Dashboard UI
- Create Streamlit app skeleton
- Add navigation and role-based views

## Chunk 6: Visualization & Filtering
- Implement dashboard views (Volume, SLA, CSAT, Executive Summary)
- Add filtering controls

## Chunk 7: Export & Notifications
- Add export/download features
- Implement dashboard pop-up notifications

## Chunk 8: Logging & Testing
- Add audit logging
- Build unit and integration tests

## Chunk 9: Integration
- Wire all modules together
- Final end-to-end test

---

# 3. Small, Testable Steps

## Chunk 1: Project Foundation

1. Initialize Python project and virtual environment
2. Create requirements.txt with dependencies (streamlit, pandas, plotly, openpyxl, pyyaml)
3. Set up basic project folder structure
4. Create sample config file for users/roles

## Chunk 2: Data Handling

1. Write function to load Excel files (tickets, agents)
2. Write function to validate file structure and required columns
3. Write function to clean and standardize missing values
4. Write function to remove duplicates and validate dates

## Chunk 3: KPI Computation

1. Implement function to compute ticket volume metrics
2. Implement function for SLA compliance and resolution time
3. Implement function for backlog and reopen rate
4. Implement function for CSAT metrics
5. Implement function for productivity metrics
6. Unit test each KPI function

## Chunk 4: Authentication & Access Control

1. Write function to read config file and load user credentials/roles
2. Implement login logic with password check
3. Implement role-based view selection

## Chunk 5: Dashboard UI

1. Create Streamlit app entry point
2. Add login screen and session management
3. Add navigation for dashboard views

## Chunk 6: Visualization & Filtering

1. Implement Volume & Distribution dashboard with filters
2. Implement SLA & Performance dashboard with filters
3. Implement CSAT dashboard with filters
4. Implement Executive Summary view (auto-identify highlights/improvements)
5. Add filtering controls for hub, function, month, etc.

## Chunk 7: Export & Notifications

1. Add export to Excel/CSV for filtered data
2. Add chart/image download feature
3. Implement dashboard pop-up notifications for errors/KPI breaches

## Chunk 8: Logging & Testing

1. Implement audit logging for logins and exports
2. Write unit tests for data handling and KPI functions
3. Write integration test for end-to-end workflow

## Chunk 9: Integration

1. Wire all modules together in Streamlit app
2. Final end-to-end test and review

---

# 4. Review & Right-Sizing

Each step is small, testable, and builds on previous work.  
No orphaned code; each module is integrated as soon as it’s built.  
Testing is prioritized early and often.

---

# 5. Code-Generation Prompts

Below are the prompts for a code-generation LLM, each tagged as text.  
Each prompt builds on the previous, and ends with integration.

---

## Prompt 1: Project Setup

```text
Create a Python project for a Streamlit dashboard.  
Initialize a virtual environment and requirements.txt with the following dependencies:  
- streamlit  
- pandas  
- plotly  
- openpyxl  
- pyyaml  
Set up a basic folder structure:  
- src/  
- tests/  
- config/  
- data/  
Create a sample config file (YAML or JSON) in config/ for user authentication and roles (Reporting Analyst, Support Manager, CXO).
```

---

## Prompt 2: Data Ingestion & Validation

```text
Write Python functions to load two Excel files:  
- Ticket data  
- Agent effort data  
Validate that required columns are present.  
If columns are missing, raise a descriptive error.  
Write unit tests for file loading and validation.
```

---

## Prompt 3: Data Cleaning & Standardization

```text
Implement functions to clean and standardize the loaded data:  
- Fill missing text fields with "Unknown" or "NA"  
- Fill missing numeric fields with 0  
- Remove duplicate ticket IDs  
- Validate and parse date fields  
- Ensure resolution times are positive  
Write unit tests for data cleaning and validation.
```

---

## Prompt 4: KPI Computation

```text
Develop functions to compute the following KPIs for each month, hub, and function:  
- Total Tickets  
- Tickets by Channel, Priority, Category  
- SLA Compliance (%)  
- Avg Resolution Time (hours)  
- Reopen Rate (%)  
- Total pending tickets at month-end  
- Average CSAT, % High Satisfaction, % Low Satisfaction  
- Tickets per Agent  
- Ticket Work Utilization (%)  
Write unit tests for each KPI function.
```

---

## Prompt 5: Authentication & Access Control

```text
Write functions to read the config file and load user credentials and roles.  
Implement a simple username/password login logic.  
Add role-based access control to determine which dashboard views each user can access.  
Write unit tests for authentication and role logic.
```

---

## Prompt 6: Streamlit Dashboard Skeleton

```text
Create a Streamlit app entry point.  
Add a login screen using the authentication logic.  
Implement session management to track logged-in users and their roles.  
Add navigation for dashboard views based on user role.
```

---

## Prompt 7: Dashboard Views & Filtering

```text
Implement the following dashboard views in Streamlit:  
- Volume & Distribution  
- SLA & Performance  
- CSAT View  
- Executive Summary  
Add filtering controls for hub, function, month, channel, and priority.  
Ensure each view displays the correct KPIs and charts for the selected filters and user role.
```

---

## Prompt 8: Export & Notifications

```text
Add features to export filtered data as Excel/CSV.  
Enable users to download charts as images.  
Implement dashboard pop-up notifications for data ingestion errors and KPI threshold breaches.
```

---

## Prompt 9: Audit Logging

```text
Implement audit logging to track user logins and export actions.  
Store logs in a simple text file.  
Write unit tests for logging
 functionality.
```

---

## Prompt 10: Testing Suite

```text
Write unit tests for all data handling, KPI computation, authentication, and logging functions.  
Write integration tests for the end-to-end workflow: file upload, dashboard rendering, export.  
Simulate user workflows for each persona and verify correct access and views.
```

---

## Prompt 11: Integration & Final Wiring

```text
Wire all modules together in the Streamlit app.  
Ensure that data ingestion, cleaning, KPI computation, authentication, dashboard views, filtering, export, notifications, and logging are fully integrated.  
Run final end-to-end tests to verify the complete workflow.
```

---