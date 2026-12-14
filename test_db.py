import db

def test_add_and_get():
    """Проверка добавления и получения привычки."""
    db.init_db()
    db.add_item("Чтение", "100 дней")
    items = db.get_all_items()
    assert any(item[1] == "Чтение" for item in items)

def test_delete_item():
    """Проверка удаления привычки."""
    db.init_db()
    db.add_item("Временная", "Цель")
    items = db.get_all_items()
    habit_id = items[-1][0]
    db.delete_item(habit_id)
    items_after = db.get_all_items()
    assert not any(item[0] == habit_id for item in items_after)

def test_statistics():
    """Проверка получения статистики."""
    db.init_db()
    max_streak, active = db.get_statistics()
    assert isinstance(max_streak, int)
    assert isinstance(active, int)

def test_update_streak():
    """Проверка обновления серии."""
    db.init_db()
    db.add_item("Спорт", "30 дней")
    items = db.get_all_items()
    habit_id = items[-1][0]
    db.update_streak(habit_id, 5)
    items_after = db.get_all_items()
    for item in items_after:
        if item[0] == habit_id:
            assert item[3] == 5
            break
