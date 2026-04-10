import csv
import random
from faker import Faker
from datetime import date

fake = Faker('uk_UA')

male_patronymics = [
    "Іванович", "Петрович", "Олександрович", "Миколайович",
    "Сергійович", "Володимирович", "Андрійович", "Юрійович",
    "Олегович", "Дмитрович", "Богданович", "Тарасович",
    "Максимович", "Павлович", "Степанович", "Григорович",
    "Віталійович", "Євгенович", "Романович", "Васильович"
]

female_patronymics = [
    "Іванівна", "Петрівна", "Олександрівна", "Миколаївна",
    "Сергіївна", "Володимирівна", "Андріївна", "Юріївна",
    "Олегівна", "Дмитрівна", "Богданівна", "Тарасівна",
    "Максимівна", "Павлівна", "Степанівна", "Григорівна",
    "Віталіївна", "Євгенівна", "Романівна", "Василівна"
]

def translit(text):
    letters = {
        'а':'a','б':'b','в':'v','г':'h','д':'d','е':'e','є':'ie','ж':'zh',
        'з':'z','и':'y','і':'i','ї':'i','й':'i','к':'k','л':'l','м':'m',
        'н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f',
        'х':'kh','ц':'ts','ч':'ch','ш':'sh','щ':'shch','ю':'iu','я':'ia',
        'ь':'','ʼ':'','’':'','\'':''
    }

    text = text.lower()
    result = ""

    for char in text:
        result += letters.get(char, char)

    return result

def random_birth():
    start = date(1946, 1, 1)
    end = date(2011, 12, 31)
    days = (end - start).days
    return start.fromordinal(start.toordinal() + random.randint(0, days))

def generate_email(name, surname, number):
    name_en = translit(name)
    surname_en = translit(surname)
    return f"{name_en}.{surname_en}{number}@gmail.com"

def generate_phone():
    codes = ['50', '63', '66', '67', '68', '73', '91', '92', '93', '95', '96', '97', '98', '99']
    return "'" + f"+380{random.choice(codes)}{random.randint(1000000, 9999999)}"

def create_person(gender, number):
    if gender == "Чоловіча":
        surname = fake.last_name_male()
        name = fake.first_name_male()
        patronymic = random.choice(male_patronymics)
    else:
        surname = fake.last_name_female()
        name = fake.first_name_female()
        patronymic = random.choice(female_patronymics)

    return [
        surname,
        name,
        patronymic,
        gender,
        random_birth().strftime("%d.%m.%Y"),
        fake.job(),
        fake.city(),
        fake.street_address(),
        generate_phone(),
        generate_email(name, surname, number)
    ]

def main():
    file_name = "employees.csv"
    total = 500

    male_count = int(total * 0.6)
    female_count = total - male_count

    genders = ["Чоловіча"] * male_count + ["Жіноча"] * female_count
    random.shuffle(genders)

    try:
        with open(file_name, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file, delimiter=";")

            writer.writerow([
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
            ])

            for i, gender in enumerate(genders, start=1):
                writer.writerow(create_person(gender, i))

        print("Ok")

    except Exception as e:
        print("Помилка створення файлу")
        print(e)

if __name__ == "__main__":
    main()