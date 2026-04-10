import csv
from datetime import datetime, date
from openpyxl import Workbook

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
    xlsx_file = "employees.xlsx"

    try:
        with open(csv_file, "r", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, delimiter=";")
            employees = list(reader)

    except Exception:
        print("Помилка: відсутній файл CSV або проблема при його відкритті")
        return

    try:
        workbook = Workbook()

        sheet_all = workbook.active
        sheet_all.title = "all"

        sheet_younger_18 = workbook.create_sheet("younger_18")
        sheet_18_45 = workbook.create_sheet("18-45")
        sheet_45_70 = workbook.create_sheet("45-70")
        sheet_older_70 = workbook.create_sheet("older_70")

        # Аркуш all
        headers_all = [
            "Прізвище",
            "Ім'я",
            "По батькові",
            "Стать",
            "Дата народження",
            "Посада",
            "Місто проживання",
            "Адреса проживання",
            "Телефон",
            "Email"
        ]
        sheet_all.append(headers_all)

        for person in employees:
            sheet_all.append([
                person["Прізвище"],
                person["Ім'я"],
                person["По батькові"],
                person["Стать"],
                person["Дата народження"],
                person["Посада"],
                person["Місто проживання"],
                person["Адреса проживання"],
                person["Телефон"],
                person["Email"]
            ])
            
        age_headers = [
            "№",
            "Прізвище",
            "Ім'я",
            "По батькові",
            "Дата народження",
            "Вік"
        ]

        sheet_younger_18.append(age_headers)
        sheet_18_45.append(age_headers)
        sheet_45_70.append(age_headers)
        sheet_older_70.append(age_headers)

        counters = {
            "younger_18": 1,
            "18-45": 1,
            "45-70": 1,
            "older_70": 1
        }

        for person in employees:
            birth_date = datetime.strptime(person["Дата народження"], "%d.%m.%Y").date()
            age = calculate_age(birth_date)
            category = get_age_category(age)

            row = [
                counters[category],
                person["Прізвище"],
                person["Ім'я"],
                person["По батькові"],
                person["Дата народження"],
                age
            ]

            if category == "younger_18":
                sheet_younger_18.append(row)
            elif category == "18-45":
                sheet_18_45.append(row)
            elif category == "45-70":
                sheet_45_70.append(row)
            elif category == "older_70":
                sheet_older_70.append(row)

            counters[category] += 1

        workbook.save(xlsx_file)
        print("Ok")

    except Exception:
        print("Помилка: неможливо створити XLSX файл")

if __name__ == "__main__":
    main()