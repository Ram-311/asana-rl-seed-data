import uuid
from datetime import datetime

def generate_projects(conn, team_ids, num_projects):
    projects = []
    for i in range(num_projects):
        projects.append((
            str(uuid.uuid4()),
            team_ids[i % len(team_ids)],
            f"Project {i}",
            "Sprint",
            datetime.now(),
            False
        ))
    conn.executemany(
        "INSERT INTO projects VALUES (?, ?, ?, ?, ?, ?)", projects
    )
    return [p[0] for p in projects]
