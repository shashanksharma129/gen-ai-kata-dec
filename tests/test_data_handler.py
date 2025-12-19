import unittest
import pandas as pd
from src.data_handler import (
    validate_columns,
    clean_ticket_data,
    clean_effort_data,
    REQUIRED_TICKET_COLUMNS,
)


class TestDataHandler(unittest.TestCase):

    def setUp(self):
        self.ticket_data = pd.DataFrame(
            {
                "ticket_id": [1, 2, 2, 3],
                "hub": ["Hub A", None, "Hub A", "Hub B"],
                "function": ["Support", "Sales", "Sales", "Support"],
                "channel": ["Email", "Chat", "Chat", "Phone"],
                "created_datetime": [
                    "2023-01-01 10:00",
                    "2023-01-02 11:00",
                    "2023-01-02 11:00",
                    "2023-01-03 12:00",
                ],
                "resolved_datetime": [
                    "2023-01-01 12:00",
                    "2023-01-02 14:00",
                    "2023-01-02 14:00",
                    None,
                ],
                "status": ["Closed", "Closed", "Closed", "Open"],
                "priority": ["High", "Medium", "Medium", "Low"],
                "sla_target_hours": [4, 8, 8, None],
                "assigned_agent_id": ["A1", "A2", "A2", "A3"],
                "category": ["Technical", "Billing", "Billing", "General"],
                "csat_score": [5, 4, 4, None],
                "reopened_flag": [0, 1, 1, 0],
            }
        )

        self.effort_data = pd.DataFrame(
            {
                "agent_id": ["A1", "A2"],
                "hub": ["Hub A", "Hub B"],
                "function": ["Support", "Sales"],
                "month": ["2023-01", "2023-01"],
                "total_working_hours": [160, 160],
                "ticket_work_hours": [120, 100],
            }
        )

    def test_validate_columns_success(self):
        self.assertTrue(validate_columns(self.ticket_data, REQUIRED_TICKET_COLUMNS))

    def test_validate_columns_failure(self):
        df_missing = self.ticket_data.drop(columns=["ticket_id"])
        with self.assertRaises(ValueError):
            validate_columns(df_missing, REQUIRED_TICKET_COLUMNS)

    def test_clean_ticket_data(self):
        cleaned_df = clean_ticket_data(self.ticket_data)
        # Check duplicates removed
        self.assertEqual(len(cleaned_df), 3)
        # Check missing values filled
        self.assertEqual(
            cleaned_df.loc[cleaned_df["ticket_id"] == 2, "hub"].iloc[0], "Unknown"
        )
        self.assertEqual(
            cleaned_df.loc[cleaned_df["ticket_id"] == 3, "sla_target_hours"].iloc[0], 0
        )
        # Check date parsing
        self.assertTrue(
            pd.api.types.is_datetime64_any_dtype(cleaned_df["created_datetime"])
        )

    def test_clean_effort_data(self):
        cleaned_df = clean_effort_data(self.effort_data)
        self.assertEqual(len(cleaned_df), 2)
        self.assertEqual(cleaned_df.iloc[0]["agent_id"], "A1")


if __name__ == "__main__":
    unittest.main()
