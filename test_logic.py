import logic
import db

def test_increase_streak_valid():
    db.init_db()
    db.add_item("Тест", "Цель")
    items = db.get_all_items()
    habit_id = items[0][0]
    assert logic.increase_streak(habit_id) == "ОК"

def test_increase_streak_invalid():
    assert logic.increase_streak(9999) == "Не найдено"

