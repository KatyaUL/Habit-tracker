import logic
import db

def test_increase_streak_valid():
    db.init_db()
    db.add_item("Тест", "Цель")
    items = db.get_all_items()
    habit_id = items[0][0]
    # Функция возвращает строку 'ОК', поэтому проверяем её
    assert logic.increase_streak(habit_id) == "ОК"

def test_increase_streak_invalid():
    # Функция возвращает строку 'Не найдено', если ID нет
    assert logic.increase_streak(9999) == "Не найдено"
