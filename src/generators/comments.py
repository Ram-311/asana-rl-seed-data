import uuid
import random
from datetime import datetime

def generate_comments(conn, task_ids, user_ids):
    comments = []
    for task_id in task_ids[: int(len(task_ids) * 0.3)]:
        comments.append((
            str(uuid.uuid4()),
            task_id,
            random.choice(user_ids),
            "Looks good to me.",
            datetime.now()
        ))
    conn.executemany(
        "INSERT INTO comments VALUES (?, ?, ?, ?, ?)", comments
    )
