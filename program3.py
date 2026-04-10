import csv
from datetime import datetime, date
import matplotlib.pyplot as plt

def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year

    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age

def get_age_category(age):
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 46 <= age <= 70:
        return "45-70"
    else:
        return "older_70"

def main():
    csv_file = "employees.csv"

    try:
        with open(csv_file, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, delimiter=";")
            employees = list(reader)

        print("Ok")

    except Exception:
        print("Помилка: відсутній файл CSV або проблема при його відкритті")
        return

    male_count = 0
    female_count = 0

    age_categories = {
        "younger_18": 0,
        "18-45": 0,
        "45-70": 0,
        "older_70": 0
    }

    gender_age_categories = {
        "younger_18": {"Чоловіча": 0, "Жіноча": 0},
        "18-45": {"Чоловіча": 0, "Жіноча": 0},
        "45-70": {"Чоловіча": 0, "Жіноча": 0},
        "older_70": {"Чоловіча": 0, "Жіноча": 0}
    }

    for person in employees:
        gender = person["Стать"]

        if gender == "Чоловіча":
            male_count += 1
        elif gender == "Жіноча":
            female_count += 1

        birth_date = datetime.strptime(person["Дата народження"], "%d.%m.%Y").date()
        age = calculate_age(birth_date)
        category = get_age_category(age)

        age_categories[category] += 1
        gender_age_categories[category][gender] += 1

    print("\nКількість співробітників за статтю:")
    print("Чоловіків:", male_count)
    print("Жінок:", female_count)

    print("\nКількість співробітників за віковими категоріями:")
    for category, count in age_categories.items():
        print(category + ":", count)

    print("\nКількість чоловіків і жінок у кожній віковій категорії:")
    for category, values in gender_age_categories.items():
        print(category + ":")
        print("  Чоловіча:", values["Чоловіча"])
        print("  Жіноча:", values["Жіноча"])

    # Діаграма 1. Чоловіки / жінки
    plt.figure(figsize=(6, 4))
    plt.bar(["Чоловіки", "Жінки"], [male_count, female_count])
    plt.title("Кількість співробітників за статтю")
    plt.xlabel("Стать")
    plt.ylabel("Кількість")
    plt.show()

    # Діаграма 2. Вікові категорії
    plt.figure(figsize=(8, 4))
    plt.bar(
        list(age_categories.keys()),
        list(age_categories.values())
    )
    plt.title("Кількість співробітників за віковими категоріями")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.show()

    # Діаграма 3. Чоловіки по вікових категоріях
    male_by_age = [gender_age_categories[cat]["Чоловіча"] for cat in age_categories.keys()]
    plt.figure(figsize=(8, 4))
    plt.bar(list(age_categories.keys()), male_by_age)
    plt.title("Кількість чоловіків у вікових категоріях")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.show()

    # Діаграма 4. Жінки по вікових категоріях
    female_by_age = [gender_age_categories[cat]["Жіноча"] for cat in age_categories.keys()]
    plt.figure(figsize=(8, 4))
    plt.bar(list(age_categories.keys()), female_by_age)
    plt.title("Кількість жінок у вікових категоріях")
    plt.xlabel("Вікова категорія")
    plt.ylabel("Кількість")
    plt.show()

if __name__ == "__main__":
    main()