import os
import sqlite3
import random
from datetime import datetime, timedelta

print("START: generating product usage events")

DB_PATH = "data/raw/retention.db"
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

random.seed(42)

def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.executescript("""
    DROP TABLE IF EXISTS users;
    DROP TABLE IF EXISTS events;

    CREATE TABLE users (
        user_id INTEGER PRIMARY KEY,
        signup_date DATE
    );

    CREATE TABLE events (
        event_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        event_date DATE,
        event_type TEXT
    );
    """)

    users = []
    events = []

    start_date = datetime(2024, 1, 1)

    user_id = 1
    event_id = 1

    for i in range(500):
        signup = start_date + timedelta(days=random.randint(0, 60))
        users.append((user_id, signup.date()))

        active_weeks = random.randint(1, 12)

        for w in range(active_weeks):
            event_date = signup + timedelta(weeks=w)
            events.append((
                event_id,
                user_id,
                event_date.date(),
                "app_open"
            ))
            event_id += 1

        user_id += 1

    cur.executemany("INSERT INTO users VALUES (?, ?)", users)
    cur.executemany("INSERT INTO events VALUES (?, ?, ?, ?)", events)

    conn.commit()
    conn.close()

    print("✅ retention.db created successfully")

if __name__ == "__main__":
    main()
