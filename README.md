# Support Operations Performance Reporting Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://gen-ai-kata-dec-ffp8dr7uwme7tubvzhvnfu.streamlit.app/)


A Streamlit-based dashboard for monitoring support operations KPIs, featuring role-based access control, data cleaning, and export functionality.

## Features
- **Authentication**: Role-based access (Reporting Analyst, Support Manager, CXO).
- **Data Ingestion**: Automatic loading and cleaning of ticket and agent effort data.
- **KPIs**: SLA Compliance, Average Resolution Time, Reopen Rate, CSAT, Agent Utilization, etc.
- **Visualizations**: Interactive Plotly charts for volume, distribution, and trends.
- **Filtering**: Filter by Hub, Function, Month, Channel, and Priority.
- **Export**: Download filtered data in CSV or Excel format.
- **Audit Logging**: Tracking of user logins and export actions.

## Documentation
- [Project Showcase](docs/PROJECT_SHOWCASE.md): Overview, features, and architecture.
- [Diagrams](docs/diagrams.md): System architecture and data flow diagrams.
- [Specification](docs/spec.md): Detailed project specification.
- [Test Plan](docs/Test%20Plan.md): Strategy and coverage for testing.
- [Prompt Plan](docs/prompt_plan.md): Development plan and prompt history.

## Setup Instructions

1. **Install uv** (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. **Install dependencies**:
   ```bash
   uv sync
   ```

3. **Run the application**:
   ```bash
   uv run streamlit run src/app.py
   ```

## User Credentials (config/users.yaml)
- **Reporting Analyst**: `analyst` / `password123`
- **Support Manager**: `manager` / `managerpass`
- **CXO**: `cxo` / `cxopass`

## Running Tests
To run all unit and integration tests:
```bash
uv run python -m unittest discover tests
```


