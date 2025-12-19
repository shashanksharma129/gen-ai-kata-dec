import pandas as pd
import os

REQUIRED_TICKET_COLUMNS = [
    "ticket_id",
    "hub",
    "function",
    "channel",
    "created_datetime",
    "resolved_datetime",
    "status",
    "priority",
    "sla_target_hours",
    "assigned_agent_id",
    "category",
    "csat_score",
    "reopened_flag",
]

REQUIRED_EFFORT_COLUMNS = [
    "agent_id",
    "hub",
    "function",
    "month",
    "total_working_hours",
    "ticket_work_hours",
]


def load_data(file_path):
    """Loads data from CSV or Excel files."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.endswith(".csv"):
        return pd.read_csv(file_path)
    elif file_path.endswith((".xls", ".xlsx")):
        return pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format. Please provide a CSV or Excel file.")


def validate_columns(df, required_columns, file_name="Data"):
    """Validates that all required columns are present in the dataframe."""
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(
            f"Missing columns in {file_name}: {', '.join(missing_columns)}"
        )
    return True


def clean_ticket_data(df):
    """Cleans and standardizes ticket data."""
    df = df.copy()

    # Fill missing text fields
    text_cols = [
        "hub",
        "function",
        "channel",
        "status",
        "priority",
        "assigned_agent_id",
        "category",
    ]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown")

    # Fill missing numeric fields
    num_cols = ["sla_target_hours", "csat_score"]
    for col in num_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0)

    # Reopened flag: fill missing with False/0
    if "reopened_flag" in df.columns:
        df["reopened_flag"] = df["reopened_flag"].fillna(0)

    # Remove duplicates
    df = df.drop_duplicates(subset=["ticket_id"])

    # Parse dates
    df["created_datetime"] = pd.to_datetime(df["created_datetime"], errors="coerce")
    df["resolved_datetime"] = pd.to_datetime(df["resolved_datetime"], errors="coerce")

    # Ensure resolution times are positive if resolved
    # We'll calculate resolution_hours for validation
    resolved_mask = df["resolved_datetime"].notna() & df["created_datetime"].notna()
    df.loc[resolved_mask, "resolution_hours"] = (
        df["resolved_datetime"] - df["created_datetime"]
    ).dt.total_seconds() / 3600

    # If resolution_hours is negative, it means date sequence is wrong - set to 0 or handle
    df.loc[df["resolution_hours"] < 0, "resolution_hours"] = 0

    return df


def clean_effort_data(df):
    """Cleans and standardizes agent effort data."""
    df = df.copy()

    # Fill missing text fields
    text_cols = ["agent_id", "hub", "function", "month"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown")

    # Fill missing numeric fields
    num_cols = ["total_working_hours", "ticket_work_hours"]
    for col in num_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0)

    return df


def cross_check_agents(ticket_df, effort_df):
    """Cross-checks agent IDs between ticket and effort data."""
    ticket_agents = set(ticket_df["assigned_agent_id"].unique())
    effort_agents = set(effort_df["agent_id"].unique())

    missing_in_effort = ticket_agents - effort_agents - {"Unknown"}
    if missing_in_effort:
        # We could raise a warning or just log it
        print(
            f"Warning: Agents in tickets but missing in effort data: {missing_in_effort}"
        )

    return missing_in_effort
