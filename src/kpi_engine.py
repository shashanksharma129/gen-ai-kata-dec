def compute_volume_metrics(df):
    """Computes total tickets and breakdown by channel, priority, and category."""
    metrics = {
        "total_tickets": len(df),
        "by_channel": df["channel"].value_counts().to_dict(),
        "by_priority": df["priority"].value_counts().to_dict(),
        "by_category": df["category"].value_counts().to_dict(),
    }
    return metrics


def compute_sla_compliance(df):
    """Computes SLA compliance percentage."""
    if df.empty:
        return 0.0

    # SLA compliance: resolution_hours <= sla_target_hours
    # Filter for resolved tickets
    resolved_df = df[df["resolved_datetime"].notna()].copy()
    if resolved_df.empty:
        return 0.0

    compliant_tickets = resolved_df[
        resolved_df["resolution_hours"] <= resolved_df["sla_target_hours"]
    ]
    compliance_rate = (len(compliant_tickets) / len(resolved_df)) * 100
    return round(compliance_rate, 2)


def compute_avg_resolution_time(df):
    """Computes average resolution time in hours."""
    resolved_df = df[df["resolved_datetime"].notna()]
    if resolved_df.empty:
        return 0.0
    return round(resolved_df["resolution_hours"].mean(), 2)


def compute_reopen_rate(df):
    """Computes the reopen rate as a percentage."""
    if df.empty:
        return 0.0
    reopened_count = df["reopened_flag"].sum()
    rate = (reopened_count / len(df)) * 100
    return round(rate, 2)


def compute_backlog(df):
    """Computes total pending (not resolved) tickets."""
    return len(df[df["resolved_datetime"].isna()])


def compute_csat_metrics(df):
    """Computes CSAT metrics: Average, % High (4-5), % Low (1-2)."""
    csat_df = df[df["csat_score"] > 0]
    if csat_df.empty:
        return {"avg_csat": 0.0, "high_sat_pct": 0.0, "low_sat_pct": 0.0}

    avg_csat = csat_df["csat_score"].mean()
    high_sat = len(csat_df[csat_df["csat_score"] >= 4])
    low_sat = len(csat_df[csat_df["csat_score"] <= 2])

    return {
        "avg_csat": round(avg_csat, 2),
        "high_sat_pct": round((high_sat / len(csat_df)) * 100, 2),
        "low_sat_pct": round((low_sat / len(csat_df)) * 100, 2),
    }


def compute_productivity_metrics(ticket_df, effort_df):
    """Computes productivity metrics: Tickets per Agent and Work Utilization."""
    if effort_df.empty:
        return {"tickets_per_agent": 0.0, "utilization_pct": 0.0}

    num_agents = effort_df["agent_id"].nunique()
    total_tickets = len(ticket_df)

    tickets_per_agent = total_tickets / num_agents if num_agents > 0 else 0.0

    total_working = effort_df["total_working_hours"].sum()
    ticket_work = effort_df["ticket_work_hours"].sum()

    utilization = (ticket_work / total_working) * 100 if total_working > 0 else 0.0

    return {
        "tickets_per_agent": round(tickets_per_agent, 2),
        "utilization_pct": round(utilization, 2),
    }
