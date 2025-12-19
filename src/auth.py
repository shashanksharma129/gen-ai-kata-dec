import yaml
import os


def load_users(config_path="config/users.yaml"):
    """Loads users from the configuration file."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config.get("users", [])


def authenticate(username, password, users):
    """Authenticates a user based on username and password."""
    for user in users:
        if user["username"] == username and user["password"] == password:
            return {
                "username": user["username"],
                "name": user["name"],
                "role": user["role"],
            }
    return None


def get_allowed_views(role):
    """Returns the list of dashboard views allowed for a given role."""
    # Define role-based access rules
    views = [
        "Volume & Distribution",
        "SLA & Performance",
        "CSAT View",
        "Agent Performance",
    ]

    if role == "CXO":
        return views + ["Executive Summary"]
    elif role == "Support Manager":
        return views + ["Executive Summary"]
    elif role == "Reporting Analyst":
        return views
    else:
        return []
