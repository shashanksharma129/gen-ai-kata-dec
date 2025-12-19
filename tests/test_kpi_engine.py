import unittest
import pandas as pd
from src.kpi_engine import (
    compute_volume_metrics,
    compute_sla_compliance,
    compute_avg_resolution_time,
    compute_reopen_rate,
    compute_backlog,
    compute_csat_metrics,
    compute_productivity_metrics,
)


class TestKPIEngine(unittest.TestCase):

    def setUp(self):
        self.ticket_data = pd.DataFrame(
            {
                "ticket_id": [1, 2, 3, 4],
                "channel": ["Email", "Email", "Chat", "Phone"],
                "priority": ["High", "High", "Medium", "Low"],
                "category": ["Tech", "Billing", "Tech", "General"],
                "created_datetime": pd.to_datetime(
                    ["2023-01-01", "2023-01-01", "2023-01-01", "2023-01-01"]
                ),
                "resolved_datetime": pd.to_datetime(
                    ["2023-01-01 02:00", "2023-01-01 05:00", "2023-01-01 01:00", None]
                ),
                "resolution_hours": [2.0, 5.0, 1.0, None],
                "sla_target_hours": [4.0, 4.0, 4.0, 4.0],
                "reopened_flag": [0, 1, 0, 0],
                "csat_score": [5, 4, 2, 0],  # 0 means no score
            }
        )

        self.effort_data = pd.DataFrame(
            {
                "agent_id": ["A1", "A2"],
                "total_working_hours": [100, 100],
                "ticket_work_hours": [80, 70],
            }
        )

    def test_volume_metrics(self):
        metrics = compute_volume_metrics(self.ticket_data)
        self.assertEqual(metrics["total_tickets"], 4)
        self.assertEqual(metrics["by_channel"]["Email"], 2)

    def test_sla_compliance(self):
        compliance = compute_sla_compliance(self.ticket_data)
        # 3 resolved, 2 compliant (2.0 and 1.0 are <= 4.0; 5.0 is not)
        # 2/3 = 66.67
        self.assertEqual(compliance, 66.67)

    def test_avg_resolution_time(self):
        avg_time = compute_avg_resolution_time(self.ticket_data)
        # (2+5+1)/3 = 2.67
        self.assertEqual(avg_time, 2.67)

    def test_reopen_rate(self):
        rate = compute_reopen_rate(self.ticket_data)
        # 1/4 = 25%
        self.assertEqual(rate, 25.0)

    def test_backlog(self):
        backlog = compute_backlog(self.ticket_data)
        self.assertEqual(backlog, 1)

    def test_csat_metrics(self):
        metrics = compute_csat_metrics(self.ticket_data)
        # Scores: 5, 4, 2 (0 excluded)
        # Avg: (5+4+2)/3 = 3.67
        # High (>=4): 2/3 = 66.67%
        # Low (<=2): 1/3 = 33.33%
        self.assertEqual(metrics["avg_csat"], 3.67)
        self.assertEqual(metrics["high_sat_pct"], 66.67)
        self.assertEqual(metrics["low_sat_pct"], 33.33)

    def test_productivity_metrics(self):
        metrics = compute_productivity_metrics(self.ticket_data, self.effort_data)
        # Tickets per agent: 4/2 = 2.0
        # Utilization: (80+70)/(100+100) = 150/200 = 75%
        self.assertEqual(metrics["tickets_per_agent"], 2.0)
        self.assertEqual(metrics["utilization_pct"], 75.0)


if __name__ == "__main__":
    unittest.main()
