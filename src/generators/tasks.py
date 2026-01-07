import uuid
import random
from datetime import datetime, timedelta

def generate_tasks(conn, project_ids, user_ids, num_tasks):
    tasks = []
    for _ in range(num_tasks):
        created = datetime.now() - timedelta(days=random.randint(1, 90))
        completed = random.random() < 0.7
        completed_at = created + timedelta(days=random.randint(1, 14)) if completed else None

        tasks.append((
            str(uuid.uuid4()),
            random.choice(project_ids),
            None,
            None,
            "Implement feature",
            "Detailed task description",
            random.choice(user_ids),
            created.date(),
            completed,
            completed_at,
            created
        ))

    conn.executemany(
        "INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", tasks
    )
