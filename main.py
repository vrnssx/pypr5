
def print_dict(d):
    """Виведення всіх записів словника."""
    if not d:
        print("Словник порожній.")
        return

    for key, value in d.items():
        print(f"\nНазва закладу: {key}")
        print(f"  Тип: {value['тип']}")
        print(f"  Кількість учнів: {value['кількість учнів']}")


def add_record(d):
    """Додавання нового запису у словник."""
    name = input("Введіть назву нового закладу: ")

    if name in d:
        print("Такий заклад вже існує.")
        return

    type_ = input("Введіть тип (школа / технікум / училище): ").lower()

    if type_ not in ("школа", "технікум", "училище"):
        print("Помилка: невірний тип закладу.")
        return

    try:
        count = int(input("Введіть кількість учнів: "))
        if count < 0:
            raise ValueError
    except ValueError:
        print("Помилка: введено некоректну кількість.")
        return

    d[name] = {"тип": type_, "кількість учнів": count}
    print("Запис успішно додано.")


def delete_record(d):
    """Видалення запису зі словника."""
    name = input("Введіть назву закладу для видалення: ")

    try:
        del d[name]
        print("Запис успішно видалено.")
    except KeyError:
        print("Помилка: такого закладу не існує.")


def print_sorted(d):
    """Виведення словника за відсортованими ключами."""
    if not d:
        print("Словник порожній.")
        return

    for key in sorted(d.keys()):
        print(f"\nНазва закладу: {key}")
        print(f"  Тип: {d[key]['тип']}")
        print(f"  Кількість учнів: {d[key]['кількість учнів']}")


def count_school_students(d):
    """Розв’язання задачі: підрахунок учнів у школах."""
    total = 0
    for value in d.values():
        if value["тип"] == "школа":
            total += value["кількість учнів"]

    print(f"\nЗагальна кількість учнів у школах: {total}")


institutions = {
    "Ліцей №1": {"тип": "школа", "кількість учнів": 520},
    "Коледж Техно": {"тип": "технікум", "кількість учнів": 310},
    "Училище Мистецтв": {"тип": "училище", "кількість учнів": 200},
    "Школа №14": {"тип": "школа", "кількість учнів": 760},
    "Технікум Авто": {"тип": "технікум", "кількість учнів": 450},
    "Школа №9": {"тип": "школа", "кількість учнів": 610}
}


def menu():
    while True:
        print("\nМеню:")
        print("1 — Показати всі записи")
        print("2 — Додати запис")
        print("3 — Видалити запис")
        print("4 — Вивести за відсортованими ключами")
        print("5 — Порахувати учнів у школах")
        print("0 — Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            print_dict(institutions)
        elif choice == "2":
            add_record(institutions)
        elif choice == "3":
            delete_record(institutions)
        elif choice == "4":
            print_sorted(institutions)
        elif choice == "5":
            count_school_students(institutions)
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Помилка: невірний вибір.")


menu()
