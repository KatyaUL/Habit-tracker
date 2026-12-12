import db

def test_add_and_get():
    db.init_db()
    db.add_item("Чтение", "100 дней")
    items = db.get_all_items()
    assert any(item[1] == "Чтение" for item in items)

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

