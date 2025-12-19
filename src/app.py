import streamlit as st
import pandas as pd
import plotly.express as px
from auth import load_users, authenticate, get_allowed_views
from data_handler import (
    load_data,
    validate_columns,
    clean_ticket_data,
    clean_effort_data,
    REQUIRED_TICKET_COLUMNS,
    REQUIRED_EFFORT_COLUMNS,
)
from kpi_engine import (
    compute_volume_metrics,
    compute_sla_compliance,
    compute_avg_resolution_time,
    compute_reopen_rate,
    compute_backlog,
    compute_csat_metrics,
    compute_productivity_metrics,
)
from logger import log_action
import io

# Set page config
st.set_page_config(page_title="Support Ops Dashboard", layout="wide")


@st.cache_data
def get_processed_data():
    """Loads and cleans data from local files."""
    try:
        tickets_raw = load_data("data/tickets 1.csv")
        effort_raw = load_data("data/effort 1.csv")

        validate_columns(tickets_raw, REQUIRED_TICKET_COLUMNS, "Tickets")
        validate_columns(effort_raw, REQUIRED_EFFORT_COLUMNS, "Effort")

        tickets_clean = clean_ticket_data(tickets_raw)
        effort_clean = clean_effort_data(effort_raw)

        # Add Month column for filtering if not present
        tickets_clean["month"] = tickets_clean["created_datetime"].dt.strftime("%Y-%m")

        return tickets_clean, effort_clean
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None


def export_data(df, format="csv"):
    """Helper to export dataframe."""
    if format == "csv":
        return df.to_csv(index=False).encode("utf-8")
    elif format == "xlsx":
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False)
        return output.getvalue()


def login_screen():
    st.title("Support Operations Performance Reporting")
    st.subheader("Please login to continue")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        users = load_users()
        user = authenticate(username, password, users)
        if user:
            st.session_state["authenticated"] = True
            st.session_state["user"] = user
            log_action(username, "Login", "Successful login")
            st.rerun()
        else:
            log_action(username, "Login", "Failed login attempt")
            st.error("Invalid username or password")


def render_comparison_metrics(label, val_a, val_b, format_str="{}"):
    """Helper to render side-by-side metrics."""
    c1, c2 = st.columns(2)
    c1.metric(f"Hub A: {label}", format_str.format(val_a))
    c2.metric(f"Hub B: {label}", format_str.format(val_b))


def render_volume_view(df):
    st.header("Volume & Distribution")

    tab1, tab2 = st.tabs(["Overview", "Hub Comparison"])

    with tab1:
        # Notifications for breaches
        reopen_rate = compute_reopen_rate(df)
        if reopen_rate > 15:
            st.toast(f"⚠️ High Reopen Rate detected: {reopen_rate}%", icon="⚠️")

        metrics = compute_volume_metrics(df)

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Tickets", metrics["total_tickets"])
        col2.metric("Backlog", compute_backlog(df))
        col3.metric("Reopen Rate", f"{reopen_rate}%")

        # 1. Trend of ticket volumes by month
        if not df.empty and "month" in df.columns:
            monthly_vol = df.groupby("month").size().reset_index(name="Count")
            fig_trend = px.line(
                monthly_vol,
                x="month",
                y="Count",
                title="Ticket Volume Trend by Month",
                markers=True,
            )
            st.plotly_chart(fig_trend, use_container_width=True)

        # 2. Breakdowns
        c1, c2 = st.columns(2)
        with c1:
            fig_channel = px.pie(
                values=list(metrics["by_channel"].values()),
                names=list(metrics["by_channel"].keys()),
                title="Tickets by Channel",
            )
            st.plotly_chart(fig_channel, use_container_width=True)

        with c2:
            fig_priority = px.bar(
                x=list(metrics["by_priority"].keys()),
                y=list(metrics["by_priority"].values()),
                title="Tickets by Priority",
                labels={"x": "Priority", "y": "Count"},
            )
            st.plotly_chart(fig_priority, use_container_width=True)

        c3, c4 = st.columns(2)
        with c3:
            hub_counts = df["hub"].value_counts().reset_index()
            hub_counts.columns = ["hub", "count"]
            fig_hub = px.bar(hub_counts, x="hub", y="count", title="Tickets by Hub")
            st.plotly_chart(fig_hub, use_container_width=True)

        with c4:
            func_counts = df["function"].value_counts().reset_index()
            func_counts.columns = ["function", "count"]
            fig_func = px.bar(
                func_counts, x="function", y="count", title="Tickets by Function"
            )
            st.plotly_chart(fig_func, use_container_width=True)

        fig_category = px.bar(
            x=list(metrics["by_category"].keys()),
            y=list(metrics["by_category"].values()),
            title="Tickets by Category",
            labels={"x": "Category", "y": "Count"},
        )
        st.plotly_chart(fig_category, use_container_width=True)

    with tab2:
        st.subheader("Hub A vs Hub B: Volume")
        hub_a = df[df["hub"] == "A"]
        hub_b = df[df["hub"] == "B"]

        render_comparison_metrics("Total Tickets", len(hub_a), len(hub_b))

        # Side-by-Side Charts
        c1, c2 = st.columns(2)
        with c1:
            st.caption("Tickets by Channel (Comparison)")
            channel_comp = (
                df.groupby(["hub", "channel"]).size().reset_index(name="Count")
            )
            fig_ch = px.bar(
                channel_comp, x="channel", y="Count", color="hub", barmode="group"
            )
            st.plotly_chart(fig_ch, use_container_width=True)

        with c2:
            st.caption("Tickets by Priority (Comparison)")
            prio_comp = df.groupby(["hub", "priority"]).size().reset_index(name="Count")
            fig_pr = px.bar(
                prio_comp, x="priority", y="Count", color="hub", barmode="group"
            )
            st.plotly_chart(fig_pr, use_container_width=True)

        # Monthly Trend Comparison
        st.subheader("Monthly Ticket Volume Trend")
        monthly_trend = df.groupby(["month", "hub"]).size().reset_index(name="Count")
        fig_trend = px.line(
            monthly_trend, x="month", y="Count", color="hub", markers=True
        )
        st.plotly_chart(fig_trend, use_container_width=True)


def render_sla_view(df):
    st.header("SLA & Performance")

    tab1, tab2 = st.tabs(["Overview", "Hub Comparison"])

    with tab1:
        sla = compute_sla_compliance(df)
        if sla < 85:
            st.toast(f"🚨 SLA Compliance Alert: {sla}%", icon="🚨")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("SLA Compliance", f"{sla}%")
        col2.metric("Avg Resolution Time", f"{compute_avg_resolution_time(df)} hrs")
        col3.metric("Backlog", compute_backlog(df))
        col4.metric("Reopen Rate", f"{compute_reopen_rate(df)}%")

        if not df.empty:
            monthly_metrics = []
            for month, group in df.groupby("month"):
                monthly_metrics.append(
                    {
                        "month": month,
                        "SLA %": compute_sla_compliance(group),
                        "Avg Res Time": compute_avg_resolution_time(group),
                    }
                )

            if monthly_metrics:
                monthly_df = pd.DataFrame(monthly_metrics)
                c_trend1, c_trend2 = st.columns(2)
                with c_trend1:
                    fig_sla_trend = px.line(
                        monthly_df,
                        x="month",
                        y="SLA %",
                        title="SLA Compliance Trend (%)",
                        markers=True,
                    )
                    st.plotly_chart(fig_sla_trend, use_container_width=True)
                with c_trend2:
                    fig_time_trend = px.line(
                        monthly_df,
                        x="month",
                        y="Avg Res Time",
                        title="Avg Resolution Time Trend (hrs)",
                        markers=True,
                    )
                    st.plotly_chart(fig_time_trend, use_container_width=True)

            st.subheader("Worst Performing Categories")
            cat_metrics = []
            for cat, group in df.groupby("category"):
                cat_metrics.append(
                    {
                        "Category": cat,
                        "SLA Compliance (%)": compute_sla_compliance(group),
                        "Avg Resolution Time (hrs)": compute_avg_resolution_time(group),
                    }
                )

            if cat_metrics:
                cat_df = pd.DataFrame(cat_metrics)
                worst_sla = cat_df.sort_values(
                    "SLA Compliance (%)", ascending=True
                ).head(5)
                highest_time = cat_df.sort_values(
                    "Avg Resolution Time (hrs)", ascending=False
                ).head(5)

                c3, c4 = st.columns(2)
                with c3:
                    fig_worst_sla = px.bar(
                        worst_sla,
                        x="SLA Compliance (%)",
                        y="Category",
                        orientation="h",
                        title="Top 5 Categories: Lowest SLA %",
                        color="SLA Compliance (%)",
                        color_continuous_scale="RdYlGn",
                    )
                    fig_worst_sla.update_yaxes(autorange="reversed")
                    st.plotly_chart(fig_worst_sla, use_container_width=True)

                with c4:
                    fig_highest_time = px.bar(
                        highest_time,
                        x="Avg Resolution Time (hrs)",
                        y="Category",
                        orientation="h",
                        title="Top 5 Categories: Highest Resolution Time",
                        color="Avg Resolution Time (hrs)",
                        color_continuous_scale="Reds",
                    )
                    fig_highest_time.update_yaxes(autorange="reversed")
                    st.plotly_chart(fig_highest_time, use_container_width=True)

    with tab2:
        st.subheader("Hub A vs Hub B: SLA & Performance")
        hub_a = df[df["hub"] == "A"]
        hub_b = df[df["hub"] == "B"]

        render_comparison_metrics(
            "SLA Compliance",
            f"{compute_sla_compliance(hub_a)}%",
            f"{compute_sla_compliance(hub_b)}%",
        )
        render_comparison_metrics(
            "Avg Res Time",
            f"{compute_avg_resolution_time(hub_a)} hrs",
            f"{compute_avg_resolution_time(hub_b)} hrs",
        )
        render_comparison_metrics(
            "Backlog", compute_backlog(hub_a), compute_backlog(hub_b)
        )
        render_comparison_metrics(
            "Reopen Rate",
            f"{compute_reopen_rate(hub_a)}%",
            f"{compute_reopen_rate(hub_b)}%",
        )

        st.divider()
        st.subheader("Top 5 Worst Categories (Comparison)")

        def get_worst_cats(d, metric, ascending=True):
            m = []
            for cat, group in d.groupby("category"):
                val = (
                    compute_sla_compliance(group)
                    if metric == "sla"
                    else compute_avg_resolution_time(group)
                )
                m.append({"Category": cat, "Value": val})
            return pd.DataFrame(m).sort_values("Value", ascending=ascending).head(5)

        c1, c2 = st.columns(2)
        with c1:
            st.caption("Hub A: Lowest SLA %")
            w_a = get_worst_cats(hub_a, "sla", True)
            if not w_a.empty:
                fig_wa = px.bar(
                    w_a,
                    x="Value",
                    y="Category",
                    orientation="h",
                    title="Hub A: Worst SLA",
                )
                fig_wa.update_yaxes(autorange="reversed")
                st.plotly_chart(fig_wa, use_container_width=True)

        with c2:
            st.caption("Hub B: Lowest SLA %")
            w_b = get_worst_cats(hub_b, "sla", True)
            if not w_b.empty:
                fig_wb = px.bar(
                    w_b,
                    x="Value",
                    y="Category",
                    orientation="h",
                    title="Hub B: Worst SLA",
                )
                fig_wb.update_yaxes(autorange="reversed")
                st.plotly_chart(fig_wb, use_container_width=True)


def render_csat_view(df):
    st.header("CSAT View")

    tab1, tab2 = st.tabs(["Overview", "Hub Comparison"])

    with tab1:
        metrics = compute_csat_metrics(df)
        if metrics["avg_csat"] < 3.5:
            st.toast(f"📉 Low CSAT Score: {metrics['avg_csat']}", icon="📉")

        col1, col2, col3 = st.columns(3)
        col1.metric("Avg CSAT Score", metrics["avg_csat"])
        col2.metric("% High Satisfaction", f"{metrics['high_sat_pct']}%")
        col3.metric("% Low Satisfaction", f"{metrics['low_sat_pct']}%")

        if not df.empty and "month" in df.columns:
            csat_trend = (
                df[df["csat_score"] > 0]
                .groupby("month")["csat_score"]
                .mean()
                .reset_index(name="Avg CSAT")
            )
            fig_trend = px.line(
                csat_trend,
                x="month",
                y="Avg CSAT",
                title="CSAT Score Trend",
                markers=True,
            )
            st.plotly_chart(fig_trend, use_container_width=True)

        scores = df[df["csat_score"] > 0]["csat_score"].value_counts().sort_index()
        fig_dist = px.bar(
            x=scores.index,
            y=scores.values,
            title="CSAT Score Distribution",
            labels={"x": "Score", "y": "Count"},
        )
        st.plotly_chart(fig_dist, use_container_width=True)

        if not df.empty:
            st.subheader("CSAT Breakdown")
            csat_data = df[df["csat_score"] > 0]
            if not csat_data.empty:
                c_hub, c_func = st.columns(2)
                with c_hub:
                    hub_csat = (
                        csat_data.groupby("hub")["csat_score"].mean().reset_index()
                    )
                    hub_csat.columns = ["Hub", "Avg CSAT"]
                    fig_hub_csat = px.bar(
                        hub_csat,
                        x="Hub",
                        y="Avg CSAT",
                        title="Avg CSAT per Hub",
                        color="Hub",
                    )
                    st.plotly_chart(fig_hub_csat, use_container_width=True)
                with c_func:
                    func_csat = (
                        csat_data.groupby("function")["csat_score"].mean().reset_index()
                    )
                    func_csat.columns = ["Function", "Avg CSAT"]
                    fig_func_csat = px.bar(
                        func_csat,
                        x="Function",
                        y="Avg CSAT",
                        title="Avg CSAT per Function",
                        color="Function",
                    )
                    st.plotly_chart(fig_func_csat, use_container_width=True)

    with tab2:
        st.subheader("Hub A vs Hub B: CSAT")
        hub_a = df[df["hub"] == "A"]
        hub_b = df[df["hub"] == "B"]

        met_a = compute_csat_metrics(hub_a)
        met_b = compute_csat_metrics(hub_b)

        render_comparison_metrics("Avg CSAT", met_a["avg_csat"], met_b["avg_csat"])
        render_comparison_metrics(
            "% High Sat", f"{met_a['high_sat_pct']}%", f"{met_b['high_sat_pct']}%"
        )
        render_comparison_metrics(
            "% Low Sat", f"{met_a['low_sat_pct']}%", f"{met_b['low_sat_pct']}%"
        )

        st.subheader("Monthly CSAT Trend (Comparison)")
        if not df.empty:
            trend_data = (
                df[df["csat_score"] > 0]
                .groupby(["month", "hub"])["csat_score"]
                .mean()
                .reset_index(name="Avg CSAT")
            )
            fig_ctrend = px.line(
                trend_data, x="month", y="Avg CSAT", color="hub", markers=True
            )
            st.plotly_chart(fig_ctrend, use_container_width=True)


def render_agent_performance_view(ticket_df, effort_df):
    st.header("Agent Performance")

    tab1, tab2 = st.tabs(["Overview", "Hub Comparison"])

    with tab1:
        metrics = compute_productivity_metrics(ticket_df, effort_df)
        col1, col2 = st.columns(2)
        col1.metric("Avg Tickets per Agent", metrics["tickets_per_agent"])
        col2.metric("Overall Utilization", f"{metrics['utilization_pct']}%")

        st.subheader("Detailed Metrics")
        if not ticket_df.empty:
            monthly_counts = (
                ticket_df.groupby(["month", "assigned_agent_id"])
                .size()
                .reset_index(name="Ticket Count")
            )
            fig_monthly = px.bar(
                monthly_counts,
                x="month",
                y="Ticket Count",
                color="assigned_agent_id",
                barmode="group",
                title="Tickets per Agent per Month",
            )
            st.plotly_chart(fig_monthly, use_container_width=True)

        if not effort_df.empty:
            effort_plot = effort_df.copy()
            effort_plot["utilization"] = (
                effort_plot["ticket_work_hours"]
                / effort_plot["total_working_hours"]
                * 100
            ).fillna(0)
            fig_util = px.bar(
                effort_plot,
                x="agent_id",
                y="utilization",
                color="month",
                barmode="group",
                title="Ticket Work Utilization (%) per Agent",
            )
            st.plotly_chart(fig_util, use_container_width=True)
            st.subheader("Effort Data Details")
            st.dataframe(
                effort_plot[
                    [
                        "agent_id",
                        "month",
                        "total_working_hours",
                        "ticket_work_hours",
                        "utilization",
                    ]
                ]
            )

    with tab2:
        st.subheader("Hub A vs Hub B: Agent Metrics")

        # Tickets per agent
        def get_tpa(tdf, edf):
            return compute_productivity_metrics(tdf, edf)["tickets_per_agent"]

        def get_util(tdf, edf):
            return compute_productivity_metrics(tdf, edf)["utilization_pct"]

        t_a = ticket_df[ticket_df["hub"] == "A"]
        e_a = effort_df[effort_df["hub"] == "A"]
        t_b = ticket_df[ticket_df["hub"] == "B"]
        e_b = effort_df[effort_df["hub"] == "B"]

        render_comparison_metrics("Tickets/Agent", get_tpa(t_a, e_a), get_tpa(t_b, e_b))
        render_comparison_metrics(
            "Utilization %", f"{get_util(t_a, e_a)}%", f"{get_util(t_b, e_b)}%"
        )

        if not effort_df.empty:
            st.subheader("Utilization Comparison")
            # Compare Avg Utilization per Hub per Month
            e_plot = effort_df.copy()
            e_plot["utilization"] = (
                e_plot["ticket_work_hours"] / e_plot["total_working_hours"] * 100
            ).fillna(0)
            hub_util = (
                e_plot.groupby(["month", "hub"])["utilization"].mean().reset_index()
            )
            fig_hu = px.bar(
                hub_util,
                x="month",
                y="utilization",
                color="hub",
                barmode="group",
                title="Avg Utilization per Hub per Month",
            )
            st.plotly_chart(fig_hu, use_container_width=True)


def render_executive_summary(ticket_df, effort_df):
    st.header("Management Summary Report")

    tab1, tab2 = st.tabs(["Overview", "Hub Comparison"])

    with tab1:
        # (Existing Executive Summary Logic)
        vol_metrics = compute_volume_metrics(ticket_df)
        sla = compute_sla_compliance(ticket_df)
        csat = compute_csat_metrics(ticket_df)
        prod = compute_productivity_metrics(ticket_df, effort_df)

        st.subheader("Key KPIs Summary")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Tickets", vol_metrics["total_tickets"])
        c2.metric("SLA Compliance", f"{sla}%")
        c3.metric("Avg CSAT", csat["avg_csat"])
        c4.metric("Agent Utilization", f"{prod['utilization_pct']}%")

        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🌟 Top 3 Positive Highlights")
            highlights = []
            if not ticket_df.empty:
                cat_csat = (
                    ticket_df[ticket_df["csat_score"] > 0]
                    .groupby("category")["csat_score"]
                    .mean()
                    .sort_values(ascending=False)
                    .head(3)
                )
                for cat, score in cat_csat.items():
                    if score >= 4.5:
                        highlights.append(
                            f"Category **{cat}** has exceptional CSAT: **{score:.2f}**"
                        )
                for hub, group in ticket_df.groupby("hub"):
                    hub_sla = compute_sla_compliance(group)
                    if hub_sla >= 95:
                        highlights.append(
                            f"Hub **{hub}** achieved **{hub_sla}%** SLA compliance."
                        )
            if prod["utilization_pct"] >= 70 and prod["utilization_pct"] <= 85:
                highlights.append(
                    f"Overall Agent Utilization is in the optimal range: **{prod['utilization_pct']}%**"
                )
            if not highlights:
                if sla >= 90:
                    highlights.append(f"Overall SLA is healthy at **{sla}%**")
                if csat["avg_csat"] >= 4:
                    highlights.append(
                        f"Overall CSAT is strong at **{csat['avg_csat']}**"
                    )
            for h in highlights[:3]:
                st.success(h)

        with c2:
            st.subheader("🔧 Top 3 Improvement Areas")
            improvements = []
            if not ticket_df.empty:
                cat_sla = []
                for cat, group in ticket_df.groupby("category"):
                    cat_sla.append((cat, compute_sla_compliance(group)))
                cat_sla.sort(key=lambda x: x[1])
                for cat, score in cat_sla[:3]:
                    if score < 85:
                        improvements.append(
                            f"Category **{cat}** has low SLA: **{score}%**"
                        )
            reopen_rate = compute_reopen_rate(ticket_df)
            if reopen_rate > 10:
                improvements.append(
                    f"High Reopen Rate: **{reopen_rate}%** (Target: <10%)"
                )
            if not ticket_df.empty:
                func_csat = (
                    ticket_df[ticket_df["csat_score"] > 0]
                    .groupby("function")["csat_score"]
                    .mean()
                    .sort_values(ascending=True)
                    .head(3)
                )
                for func, score in func_csat.items():
                    if score < 3.5:
                        improvements.append(
                            f"Function **{func}** needs attention on CSAT: **{score:.2f}**"
                        )
            if not improvements:
                improvements.append("No critical issues detected based on thresholds.")
            for i in improvements[:3]:
                st.error(i)

    with tab2:
        st.subheader("Hub A vs Hub B: Management Summary")

        t_a = ticket_df[ticket_df["hub"] == "A"]
        t_b = ticket_df[ticket_df["hub"] == "B"]

        # Snapshot
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("### Hub A Snapshot")
            if not t_a.empty:
                st.metric("Total Tickets", len(t_a))
                st.metric("SLA %", f"{compute_sla_compliance(t_a)}%")
                st.metric("Avg CSAT", compute_csat_metrics(t_a)["avg_csat"])
        with c2:
            st.markdown("### Hub B Snapshot")
            if not t_b.empty:
                st.metric("Total Tickets", len(t_b))
                st.metric("SLA %", f"{compute_sla_compliance(t_b)}%")
                st.metric("Avg CSAT", compute_csat_metrics(t_b)["avg_csat"])

        st.divider()

        def get_highlights_improvements(d, name):
            pos, neg = [], []
            if d.empty:
                return pos, neg

            # Pos
            sla = compute_sla_compliance(d)
            if sla >= 90:
                pos.append("High SLA Compliance")
            csat = compute_csat_metrics(d)["avg_csat"]
            if csat >= 4:
                pos.append("Strong CSAT Score")

            # Neg
            if sla < 85:
                neg.append(f"Low SLA ({sla}%)")
            reopen = compute_reopen_rate(d)
            if reopen > 10:
                neg.append(f"High Reopen Rate ({reopen}%)")
            if csat < 3.5:
                neg.append(f"Low CSAT ({csat})")

            return pos, neg

        h_a, i_a = get_highlights_improvements(t_a, "Hub A")
        h_b, i_b = get_highlights_improvements(t_b, "Hub B")

        c3, c4 = st.columns(2)
        with c3:
            st.markdown("#### Hub A: Highlights & Improvements")
            if h_a:
                for h in h_a:
                    st.success(h)
            else:
                st.info("No major highlights.")

            if i_a:
                for i in i_a:
                    st.error(i)
            else:
                st.info("No major issues.")

        with c4:
            st.markdown("#### Hub B: Highlights & Improvements")
            if h_b:
                for h in h_b:
                    st.success(h)
            else:
                st.info("No major highlights.")

            if i_b:
                for i in i_b:
                    st.error(i)
            else:
                st.info("No major issues.")


def main():
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False

    if not st.session_state["authenticated"]:
        login_screen()
        return

    user = st.session_state["user"]
    st.sidebar.title(f"Welcome, {user['name']}")
    st.sidebar.write(f"Role: {user['role']}")

    if st.sidebar.button("Logout"):
        log_action(user["username"], "Logout")
        st.session_state["authenticated"] = False
        st.session_state["user"] = None
        st.rerun()

    # Load data
    tickets_df, effort_df = get_processed_data()
    if tickets_df is None:
        return

    # Sidebar Filters
    st.sidebar.header("Filters")

    hubs = ["All"] + sorted(tickets_df["hub"].unique().tolist())
    selected_hub = st.sidebar.selectbox("Hub", hubs)

    functions = ["All"] + sorted(tickets_df["function"].unique().tolist())
    selected_function = st.sidebar.selectbox("Function", functions)

    months = ["All"] + sorted(tickets_df["month"].unique().tolist())
    selected_month = st.sidebar.selectbox("Month", months)

    channels = ["All"] + sorted(tickets_df["channel"].unique().tolist())
    selected_channel = st.sidebar.selectbox("Channel", channels)

    # Filter data
    filtered_tickets = tickets_df.copy()
    filtered_effort = effort_df.copy()

    if selected_hub != "All":
        filtered_tickets = filtered_tickets[filtered_tickets["hub"] == selected_hub]
        filtered_effort = filtered_effort[filtered_effort["hub"] == selected_hub]

    if selected_function != "All":
        filtered_tickets = filtered_tickets[
            filtered_tickets["function"] == selected_function
        ]
        filtered_effort = filtered_effort[
            filtered_effort["function"] == selected_function
        ]

    if selected_month != "All":
        filtered_tickets = filtered_tickets[filtered_tickets["month"] == selected_month]
        filtered_effort = filtered_effort[filtered_effort["month"] == selected_month]

    if selected_channel != "All":
        filtered_tickets = filtered_tickets[
            filtered_tickets["channel"] == selected_channel
        ]

    # Export options in sidebar
    st.sidebar.header("Export Data")
    csv_data = export_data(filtered_tickets, "csv")
    if st.sidebar.download_button(
        "Download Filtered Tickets (CSV)",
        data=csv_data,
        file_name="filtered_tickets.csv",
        mime="text/csv",
    ):
        log_action(user["username"], "Export", "CSV Download")

    xlsx_data = export_data(filtered_tickets, "xlsx")
    if st.sidebar.download_button(
        "Download Filtered Tickets (Excel)",
        data=xlsx_data,
        file_name="filtered_tickets.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ):
        log_action(user["username"], "Export", "Excel Download")

    # Navigation
    allowed_views = get_allowed_views(user["role"])
    selected_view = st.sidebar.radio("Navigate to:", allowed_views)

    st.title(selected_view)

    if selected_view == "Volume & Distribution":
        render_volume_view(filtered_tickets)
    elif selected_view == "SLA & Performance":
        render_sla_view(filtered_tickets)
    elif selected_view == "CSAT View":
        render_csat_view(filtered_tickets)
    elif selected_view == "Agent Performance":
        render_agent_performance_view(filtered_tickets, filtered_effort)
    elif selected_view == "Executive Summary":
        render_executive_summary(filtered_tickets, filtered_effort)


if __name__ == "__main__":
    main()
