import logic
import db

def test_increase_streak_valid():
    """Успешное увеличение серии."""
    db.init_db()
    db.add_item("Тест", "Цель")
    items = db.get_all_items()
    habit_id = items[-1][0]
    assert logic.increase_streak(habit_id) == "ОК"

def test_increase_streak_invalid_id():
    """Попытка увеличить серию для несуществующего ID."""
    assert logic.increase_streak(99999) == "Не найдено"

def test_reset_streak():
    """Сброс серии в 0."""
    db.init_db()
    db.add_item("Тест сброса", "Цель")
    items = db.get_all_items()
    habit_id = items[-1][0]
    logic.increase_streak(habit_id)
    assert logic.reset_streak(habit_id) == True

def test_toggle_status():
    """Переключение статуса с активной на паузу."""
    db.init_db()
    db.add_item("Тест паузы", "Цель")
    items = db.get_all_items()
    habit_id = items[-1][0]
    new_status = logic.toggle_status(habit_id)
    assert new_status == 'на паузе'

def test_search_habits():
    """Проверка поиска привычки по ключевому слову. """
    db.init_db()
    db.add_item("Бег по утрам", "30 дней")
    results = logic.search_habits("бег")
    assert len(results) > 0
    assert any("Бег" in item[1] for item in results)
