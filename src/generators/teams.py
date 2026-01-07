import uuid

def generate_teams(conn, org_id, num_teams):
    teams = []
    for i in range(num_teams):
        teams.append((str(uuid.uuid4()), org_id, f"Team {i}", "Engineering"))
    conn.executemany(
        "INSERT INTO teams VALUES (?, ?, ?, ?)", teams
    )
    return [t[0] for t in teams]
