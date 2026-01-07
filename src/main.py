import os
import uuid
from datetime import datetime
from pathlib import Path

from utils.db import get_connection
from generators.users import generate_users
from generators.teams import generate_teams
from generators.projects import generate_projects
from generators.tasks import generate_tasks

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "output" / "asana_simulation.sqlite"
SCHEMA_PATH = BASE_DIR / "schema.sql"

# Default values
NUM_USERS = 500
NUM_TEAMS = 30
NUM_PROJECTS = 120
NUM_TASKS = 5000

def main():
    # Ensure output directory exists
    DB_PATH.parent.mkdir(exist_ok=True)

    # OPTION 1: Delete DB if it already exists
    if DB_PATH.exists():
        DB_PATH.unlink()

    # Create new database connection
    conn = get_connection(DB_PATH)

    # Load schema
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    # Create organization
    organization_id = str(uuid.uuid4())
    conn.execute(
        """
        INSERT INTO organizations (organization_id, name, domain, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (organization_id, "Example SaaS Co", "example.com", datetime.utcnow())
    )

    # Generate data
    generate_users(conn, NUM_USERS)
    team_ids = generate_teams(conn, organization_id, NUM_TEAMS)
    project_ids = generate_projects(conn, team_ids, NUM_PROJECTS)

    user_ids = [row[0] for row in conn.execute("SELECT user_id FROM users")]
    generate_tasks(conn, project_ids, user_ids, NUM_TASKS)

    conn.commit()
    conn.close()

    print("✅ Asana simulation database created successfully")

if __name__ == "__main__":
    main()
