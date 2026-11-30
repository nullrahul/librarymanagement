import json
import os
import mysql.connector

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db_config.json")
DATABASE_NAME = "library_management"


def get_db_config():
    """Load saved MySQL credentials or prompt once and save locally."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    print("\n--- First-Time MySQL Setup ---")
    host = input("Enter MySQL host [localhost]: ").strip() or "localhost"
    user = input("Enter MySQL user [root]: ").strip() or "root"
    password = input("Enter MySQL password: ")

    config = {
        "host": host,
        "user": user,
        "password": password,
        "database": DATABASE_NAME,
    }
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)
    return config


def connect_database(use_db=True):
    """Establish and return a connection to the MySQL library_management database."""
    config = get_db_config()
    try:
        kwargs = {
            "host": config["host"],
            "user": config["user"],
            "password": config["password"],
        }
        if use_db:
            kwargs["database"] = config.get("database", DATABASE_NAME)
        return mysql.connector.connect(**kwargs)
    except mysql.connector.Error as err:
        if err.errno == 1049:
            print(f"Database '{DATABASE_NAME}' not found. Please run setup_db.py (or start.bat) first.")
        elif err.errno == 1045:
            print("Access denied: Incorrect MySQL username or password.")
            if os.path.exists(CONFIG_FILE):
                os.remove(CONFIG_FILE)
                print("Cleared saved config. Run again to re-enter your MySQL password.")
        else:
            print("Database connection error:", err)
        return None
