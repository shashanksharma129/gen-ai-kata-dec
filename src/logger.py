import datetime
import os

LOG_FILE = "audit_log.txt"


def log_action(username, action, details=""):
    """Logs a user action with timestamp."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = (
        f"[{timestamp}] User: {username} | Action: {action} | Details: {details}\n"
    )

    with open(LOG_FILE, "a") as f:
        f.write(log_entry)


def get_logs():
    """Reads the log file."""
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r") as f:
        return f.readlines()
