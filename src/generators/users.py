import uuid
from datetime import datetime
from scrapers.names import generate_name

def generate_users(conn, num_users):
    users = []
    for _ in range(num_users):
        uid = str(uuid.uuid4())
        name = generate_name()
        email = name.lower().replace(" ", ".") + "@company.com"
        users.append((uid, name, email, "Software Engineer", "member", datetime.now()))
    conn.executemany(
        "INSERT INTO users VALUES (?, ?, ?, ?, ?, ?)", users
    )
