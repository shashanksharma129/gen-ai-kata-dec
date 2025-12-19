import unittest
import pandas as pd
from src.data_handler import clean_ticket_data, clean_effort_data
from src.kpi_engine import (
    compute_volume_metrics,
    compute_sla_compliance,
    compute_productivity_metrics,
)
from src.auth import authenticate


class TestIntegration(unittest.TestCase):

    def test_end_to_end_flow(self):
        # 1. Simulate Auth
        users = [
            {
                "username": "analyst",
                "name": "Analyst User",
                "password": "password123",
                "role": "Reporting Analyst",
            }
        ]
        user = authenticate("analyst", "password123", users)
        self.assertIsNotNone(user)
        self.assertEqual(user["role"], "Reporting Analyst")

        # 2. Simulate Data Ingestion & Cleaning
        raw_tickets = pd.DataFrame(
            {
                "ticket_id": [101, 102],
                "hub": ["Hub A", "Hub A"],
                "function": ["Support", "Support"],
                "channel": ["Email", "Email"],
                "created_datetime": ["2023-01-01 10:00", "2023-01-01 11:00"],
                "resolved_datetime": ["2023-01-01 12:00", None],
                "status": ["Closed", "Open"],
                "priority": ["High", "High"],
                "sla_target_hours": [4, 4],
                "assigned_agent_id": ["A1", "A1"],
                "category": ["Tech", "Tech"],
                "csat_score": [5, None],
                "reopened_flag": [0, 0],
            }
        )

        raw_effort = pd.DataFrame(
            {
                "agent_id": ["A1"],
                "hub": ["Hub A"],
                "function": ["Support"],
                "month": ["2023-01"],
                "total_working_hours": [100],
                "ticket_work_hours": [80],
            }
        )

        clean_tickets = clean_ticket_data(raw_tickets)
        clean_efforts = clean_effort_data(raw_effort)

        # 3. Simulate KPI Computation
        vol = compute_volume_metrics(clean_tickets)
        sla = compute_sla_compliance(clean_tickets)
        prod = compute_productivity_metrics(clean_tickets, clean_efforts)

        self.assertEqual(vol["total_tickets"], 2)
        self.assertEqual(sla, 100.0)  # 1 resolved, 1 compliant
        self.assertEqual(prod["utilization_pct"], 80.0)


if __name__ == "__main__":
    unittest.main()
