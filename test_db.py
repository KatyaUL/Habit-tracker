import db

def test_add_and_get():
    db.init_db()
    db.add_item("Чтение", "100 дней")
    items = db.get_all_items()
    assert any(item[1] == "Чтение" for item in items)

def test_statistics():
    db.init_db()
    max_streak, active = db.get_statistics()
    assert isinstance(max_streak, int)
    assert isinstance(active, int)

