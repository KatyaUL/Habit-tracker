import sqlite3
from datetime import datetime

DB_NAME = "project.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    """Создает таблицу привычек, если её нет."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            goal TEXT,
            streak INTEGER DEFAULT 0,
            status TEXT DEFAULT 'активна',
            last_updated TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_item(name, goal):
    """Добавляет новую привычку."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO habits (name, goal, streak, status, last_updated) VALUES (?, ?, 0, ?, ?)',
                   (name, goal, 'активна', datetime.now().strftime("%Y-%m-%d")))
    conn.commit()
    conn.close()

def get_all_items():
    """Возвращает все привычки."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM habits')
    items = cursor.fetchall()
    conn.close()
    return items

def delete_item(item_id):
    """Удаляет привычку по ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM habits WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()

def get_statistics():
    """Возвращает статистику: макс. серия и кол-во активных."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT MAX(streak) FROM habits')
    max_streak = cursor.fetchone()[0] or 0
    cursor.execute("SELECT COUNT(*) FROM habits WHERE status = 'активна'")
    active_count = cursor.fetchone()[0]
    conn.close()
    return max_streak, active_count

