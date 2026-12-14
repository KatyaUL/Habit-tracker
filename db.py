import sqlite3

DB_NAME = "habits.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    """Создает таблицу привычек, если её нет."""
    conn = get_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            goal TEXT,
            streak INTEGER DEFAULT 0,
            status TEXT DEFAULT 'активна'
        )
    ''')
    conn.commit()
    conn.close()

def add_item(name, goal):
    """Добавляет новую привычку со статусом 'активна'."""
    conn = get_connection()
    conn.execute('INSERT INTO habits (name, goal, status) VALUES (?, ?, ?)', (name, goal, 'активна'))
    conn.commit()
    conn.close()

def get_all_items():
    """Возвращает все привычки."""
    conn = get_connection()
    items = conn.execute('SELECT * FROM habits').fetchall()
    conn.close()
    return items

def delete_item(item_id):
    """Удаляет привычку по ID."""
    conn = get_connection()
    conn.execute('DELETE FROM habits WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()

def update_streak(item_id, new_streak):
    """Обновляет серию дней."""
    conn = get_connection()
    conn.execute('UPDATE habits SET streak = ? WHERE id = ?', (new_streak, item_id))
    conn.commit()
    conn.close()

def update_status(item_id, new_status):
    """Меняет статус ('активна' / 'на паузе')."""
    conn = get_connection()
    conn.execute('UPDATE habits SET status = ? WHERE id = ?', (new_status, item_id))
    conn.commit()
    conn.close()

def get_statistics():
    """Возвращает макс. серию и количество активных привычек."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT MAX(streak) FROM habits')
    max_streak = cursor.fetchone()[0] or 0
    cursor.execute("SELECT COUNT(*) FROM habits WHERE status = 'активна'")
    active_count = cursor.fetchone()[0]
    conn.close()
    return max_streak, active_count

