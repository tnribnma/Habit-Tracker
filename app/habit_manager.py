from datetime import datetime, timedelta
import psycopg2
from database import get_db_connection

def add_habit(user_id, name, description=""):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        created_date = datetime.now().strftime("%Y-%m-%d")
        cursor.execute("""
            INSERT INTO habits (user_id, name, description, created_date)
            VALUES (%s, %s, %s, %s) RETURNING id
        """, (user_id, name, description, created_date))
        habit_id = cursor.fetchone()[0]
        conn.commit()
        return habit_id
    finally:
        cursor.close()
        conn.close()

def get_user_habits(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT id, name, description, created_date
            FROM habits WHERE user_id=%s
        """, (user_id,))
        habits = cursor.fetchall()
        return habits
    finally:
        cursor.close()
        conn.close()

def delete_habit(habit_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM habits WHERE id=%s", (habit_id,))
        cursor.execute("DELETE FROM habit_completions WHERE habit_id=%s", (habit_id,))
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def mark_habit_completed(habit_id, date=None):
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT id FROM habit_completions
            WHERE habit_id=%s AND completion_date=%s
        """, (habit_id, date))
        if cursor.fetchone():
            return False

        cursor.execute("""
            INSERT INTO habit_completions (habit_id, completion_date)
            VALUES (%s, %s)
        """, (habit_id, date))
        conn.commit()
        return True
    finally:
        cursor.close()
        conn.close()

def get_habit_streak(habit_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT completion_date FROM habit_completions
            WHERE habit_id=%s ORDER BY completion_date DESC
        """, (habit_id,))
        dates = [row[0] for row in cursor.fetchall()]

        if not dates:
            return 0

        streak = 0
        current_date = datetime.now().date()
        for i, d in enumerate(dates):
            date_obj = datetime.strptime(d, "%Y-%m-%d").date()
            if date_obj == current_date - timedelta(days=i):
                streak += 1
            else:
                break
        return streak
    finally:
        cursor.close()
        conn.close()

def get_habit_history(habit_id, days=30):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
        cursor.execute("""
            SELECT completion_date FROM habit_completions
            WHERE habit_id=%s AND completion_date BETWEEN %s AND %s
            ORDER BY completion_date
        """, (habit_id, start_date, end_date))
        history = [row[0] for row in cursor.fetchall()]
        return history
    finally:
        cursor.close()
        conn.close()
