import db
import logic

def main():
    db.init_db()
    while True:
        print("\n--- Трекер привычек ---")
        print("1. Добавить привычку")
        print("2. Показать все привычки")
        print("3. Отметить выполнение (+1) / Сбросить (0)")
        print("4. Изменить статус (Пауза/Активация)")
        print("5. Удалить привычку")
        print("6. Статистика")
        print("7. Поиск привычки")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == '0':
            print("До свидания!")
            break
        elif choice == '1':
            name = input("Название: ")
            goal = input("Цель: ")
            db.add_item(name, goal)
            print("Привычка добавлена!")
        elif choice == '2':
            items = db.get_all_items()
            if not items:
                print("Список пуст.")
            for item in items:
                print(f"ID: {item[0]} | {item[1]} | Цель: {item[2]} | Серия: {item[3]} | Статус: {item[4]}")
        elif choice == '3':
            try:
                habit_id = int(input("Введите ID привычки: "))
                action = input("1 - Отметить (+1), 2 - Сбросить (0): ")
                if action == '1':
                    result = logic.increase_streak(habit_id)
                    if result == "ОК": print("Серия увеличена!")
                    elif result == "Пауза": print("Привычка на паузе. Сначала активируйте.")
                    else: print("Не найдено.")
                elif action == '2':
                    if logic.reset_streak(habit_id): print("Серия сброшена.")
                    else: print("Не найдено.")
                else:
                    print("Неверный выбор действия.")
            except ValueError:
                print("Ошибка: введите число.")
        elif choice == '4':
            try:
                habit_id = int(input("Введите ID привычки: "))
                new_status = logic.toggle_status(habit_id)
                if new_status: print(f"Статус изменен на: {new_status}")
                else: print("Не найдено.")
            except ValueError:
                print("Ошибка: введите число.")
        elif choice == '5':
            try:
                habit_id = int(input("Введите ID для удаления: "))
                db.delete_item(habit_id)
                print("Удалено.")
            except ValueError:
                print("Ошибка: введите число.")
        elif choice == '6':
            max_streak, active_count = db.get_statistics()
            print(f"\nМаксимальная серия: {max_streak} дней")
            print(f"Активных привычек: {active_count}")
        elif choice == '7':
            keyword = input("Введите слово для поиска: ")
            results = logic.search_habits(keyword)
            if not results:
                print("Ничего не найдено")
            for item in results:
                print(f"ID: {item[0]} | {item[1]} | Цель: {item[2]} | Серия: {item[3]} | Статус: {item[4]}")
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()

