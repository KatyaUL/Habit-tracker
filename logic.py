import db
from datetime import datetime

def increase_streak(habit_id):
    """Увеличивает серию дней на 1."""
    habits = db.get_all_items()
    for h in habits:
        if h[0] == habit_id:
            conn = db.get_connection()
            cursor = conn.cursor()
            cursor.execute('UPDATE habits SET streak = streak + 1, last_updated = ? WHERE id = ?',
                           (datetime.now().strftime("%Y-%m-%d"), habit_id))
            conn.commit()
            conn.close()
            return True
    return False

