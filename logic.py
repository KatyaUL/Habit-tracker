import db

def increase_streak(habit_id):
    """Увеличивает серию, если привычка активна."""
    for h in db.get_all_items():
        if h[0] == habit_id:
            if h[4] == 'на паузе':
                return "Пауза"
            db.update_streak(habit_id, h[3] + 1)
            return "ОК"
    return "Не найдено"

def reset_streak(habit_id):
    """Сбрасывает серию в 0."""
    for h in db.get_all_items():
        if h[0] == habit_id:
            db.update_streak(habit_id, 0)
            return True
    return False

def toggle_status(habit_id):
    """Переключает статус между 'активна' и 'на паузе'."""
    for h in db.get_all_items():
        if h[0] == habit_id:
            new_status = 'на паузе' if h[4] == 'активна' else 'активна'
            db.update_status(habit_id, new_status)
            return new_status
    return None

def search_habits(keyword):
    """Поиск привычки по ключевому слову """
    results = []
    for h in db.get_all_items():
        if keyword.lower() in h[1].lower():
            results.append(h)
    return results
