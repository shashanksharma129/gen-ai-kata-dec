# Test Plan: Support Operations Performance Reporting Dashboard

## 1. Introduction
This document outlines the testing strategy for the Support Operations Performance Reporting Dashboard. The purpose is to verify that all functionalities are implemented as per requirements, the application is stable, and the user experience is intuitive.

## 2. Testing Scope

### In Scope:
- **Authentication**: User login with different roles.
- **Role-Based Access Control**: Correct view and data visibility for each role.
- **Data Handling**: Loading, validation, and cleaning of ticket and effort data.
- **KPI Computation**: Accuracy of all calculated metrics.
- **Dashboard Views**: Correct rendering of all charts, tables, and metrics in each view.
- **Filtering**: Functionality of all filters (Hub, Function, Month, etc.).
- **Export**: Data export to CSV and Excel.
- **Notifications**: Pop-up alerts for KPI breaches and errors.
- **Audit Logging**: Correct logging of user actions.

### Out of Scope:
- **Performance/Load Testing**: Testing the application with a very large number of concurrent users or massive datasets.
- **Security Penetration Testing**: Advanced security vulnerability checks.
- **UI Testing Automation**: Automated browser-based testing (manual UI testing will be performed).

## 3. Testing Types
- **Unit Testing**: Already implemented. Verifies individual functions (e.g., KPI calculations, data cleaning).
- **Integration Testing**: Already implemented. Verifies the interaction between different modules (e.g., data loading -> cleaning -> KPI calculation).
- **Manual End-to-End Testing**: Simulates user workflows from login to data export.
- **Usability Testing**: Assesses the user-friendliness and intuitiveness of the dashboard.

## 4. Test Cases

---

### 4.1. Authentication & Access Control

| Test Case ID | Description | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| AUTH-01 | Login with valid credentials (Analyst) | 1. Enter username `analyst` and password `password123`. 2. Click Login. | User is logged in and sees the Analyst dashboard views. | Pass |
| AUTH-02 | Login with valid credentials (Manager) | 1. Enter username `manager` and password `managerpass`. 2. Click Login. | User is logged in and sees Manager views, including Executive Summary. | Pass |
| AUTH-03 | Login with valid credentials (CXO) | 1. Enter username `cxo` and password `cxopass`. 2. Click Login. | User is logged in and sees all views, including Executive Summary. | Pass |
| AUTH-04 | Login with invalid credentials | 1. Enter incorrect username/password. 2. Click Login. | An "Invalid username or password" error is displayed. | Pass |
| AUTH-05 | Analyst View Restriction | 1. Login as `analyst`. 2. Check sidebar navigation. | "Executive Summary" view should not be visible. | Pass |
| AUTH-06 | Logout | 1. Login to the application. 2. Click the Logout button. | User is logged out and returned to the login screen. | Pass |

---

### 4.2. Data Loading & Validation

| Test Case ID | Description | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| DATA-01 | Load valid CSV files | 1. Ensure `tickets 1.csv` and `effort 1.csv` are in the root. 2. Run the app. | Data loads successfully, and the dashboard renders without data errors. | Pass |
| DATA-02 | Handle missing data file | 1. Rename `tickets 1.csv`. 2. Run the app and login. | An informative error message "File not found..." is displayed. | Pass |
| DATA-03 | Handle missing columns | 1. Remove a required column from `tickets 1.csv`. 2. Run the app and login. | An error "Missing columns in Tickets..." is displayed. | Pass |

---

### 4.3. Dashboard Views & Filtering

| Test Case ID | Description | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| VIEW-01 | Volume View | 1. Login and navigate to "Volume & Distribution". | All charts (Trend, Channel, Priority, Hub, Function, Category) render correctly. | Pass |
| VIEW-02 | SLA View | 1. Navigate to "SLA & Performance". | All metrics, trends, and comparison charts render correctly. | Pass |
| VIEW-03 | CSAT View | 1. Navigate to "CSAT View". | All metrics, trends, and breakdown charts render correctly. | Pass |
| VIEW-04 | Agent Performance View | 1. Navigate to "Agent Performance". | All metrics and charts (monthly, utilization) render correctly. | Pass |
| VIEW-05 | Executive Summary | 1. Login as `manager` or `cxo`. 2. Navigate to "Executive Summary". | Summary KPIs and Top 3 Highlights/Improvements are displayed. | Pass |
| FILTER-01 | Filter by Hub | 1. Select a specific Hub from the sidebar filter. | All charts and metrics on the current view update to reflect data for the selected Hub only. | Pass |
| FILTER-02 | Filter by Month | 1. Select a specific Month from the filter. | All data on the current view updates to reflect the selected Month. | Pass |
| FILTER-03 | Combined Filtering | 1. Apply filters for Hub, Function, and Month simultaneously. | Data is filtered correctly based on all active filter criteria. | Pass |
| FILTER-04 | Reset Filter ("All") | 1. After filtering, change a filter back to "All". | The filter is reset, and data for all values of that dimension is shown. | Pass |

---

### 4.4. Export & Notifications

| Test Case ID | Description | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| EXPORT-01 | Export to CSV | 1. Apply a filter. 2. Click "Download Filtered Tickets (CSV)". | A CSV file is downloaded containing only the filtered data. | Pass |
| EXPORT-02 | Export to Excel | 1. Apply a filter. 2. Click "Download Filtered Tickets (Excel)". | An Excel file is downloaded containing only the filtered data. | Pass |
| NOTIF-01 | KPI Breach Notification | 1. (Simulate data where SLA < 85%). 2. Navigate to SLA view. | A toast notification `🚨 SLA Compliance Alert...` appears. | Pass |

---

### 4.5. Audit Logging

| Test Case ID | Description | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| LOG-01 | Log Successful Login | 1. Login successfully. 2. Check `audit_log.txt`. | A new log entry for "Successful login" is created with the correct username. | Pass |
| LOG-02 | Log Failed Login | 1. Attempt a failed login. 2. Check `audit_log.txt`. | A new log entry for "Failed login attempt" is created. | Pass |
| LOG-03 | Log Export Action | 1. Download a CSV or Excel file. 2. Check `audit_log.txt`. | A new log entry for "Export" is created with details. | Pass |

## 5. Test Environment
- **Python Version**: 3.10+
- **`uv` Version**: 0.1+
- **Browser**: Google Chrome, Mozilla Firefox
- **Operating System**: Linux / Windows / macOS

## 6. Defect Management
- **Reporting**: Any test case that fails will be documented with a description of the failure, steps to reproduce, and expected vs. actual results.
- **Tracking**: Defects will be tracked in a simple issue list or project board.
- **Resolution**: The development team will prioritize and fix the defects, after which the failed test case will be re-run to verify the fix.
