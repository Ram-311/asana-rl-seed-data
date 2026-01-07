import random
from datetime import datetime, timedelta

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))
