import psycopg2
import os
from datetime import datetime

DB_CONFIG = {
    'dbname': os.getenv('HABIT_DB_NAME', 'habit_tracker'),
    'user': os.getenv('HABIT_DB_USER', 'postgres'),
    'password': os.getenv('HABIT_DB_PASSWORD', 'password'),
    'host': os.getenv('HABIT_DB_HOST', 'localhost'),
    'port': os.getenv('HABIT_DB_PORT', '5432')
}

def get_db_connection():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.OperationalError as e:
        print("Database Connection Failed!")
        print(f"Error: {e}")
        print("\n Troubleshooting tips:")
        print("   1. Make sure PostgreSQL server is running")
        print("   2. Check if password is correct")
        print("   3. Run: sudo -u postgres psql -c \"ALTER USER postgres PASSWORD 'password';\"")
        raise
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise


def init_db():
    conn = None
    cur = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        ''')

        cur.execute('''
            CREATE TABLE IF NOT EXISTS habits (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                description TEXT,
                created_date DATE DEFAULT CURRENT_DATE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        ''')

        cur.execute('''
            CREATE TABLE IF NOT EXISTS habit_completions (
                id SERIAL PRIMARY KEY,
                habit_id INTEGER NOT NULL,
                completion_date DATE NOT NULL,
                FOREIGN KEY (habit_id) REFERENCES habits(id) ON DELETE CASCADE,
                UNIQUE(habit_id, completion_date)
            )
        ''')

        conn.commit()
        print("Database initialized successfully! Tables are ready.")

    except Exception as e:
        print(f"Error during database initialization: {e}")
        if conn:
            conn.rollback()
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


def test_connection():
    try:
        conn = get_db_connection()
        print(" Successfully connected to PostgreSQL!")
        conn.close()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    test_connection()
