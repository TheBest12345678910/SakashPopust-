import random
import names
from datetime import datetime, timedelta
import string

def get_phone_number():
    digits = "0123456789"
    return "+3897" + "".join([random.choice(digits) for x in range(7)])

def get_email(name, surname):
    different_emails = ["gmail.com", "yahoo.com", "live.com"]
    symbols = "._-"
    digits = "0123456789"
    different_email_combinations = [
        f"{name}{random.choice(symbols)}{surname}",
        f"{surname}{name}",
        f"{name}{''.join([random.choice(digits) for x in range(3)])}",
        f"{surname}{''.join([random.choice(digits) for x in range(4)])}"
    ]

    return (f'{random.choice(different_email_combinations)}@{random.choice(different_emails)}')


def get_city_municipality():
    cities = ["Skopje", "Berovo", "Bitola", "Bogdanci", "Debar", "Delcevo", "Demir Hisar", "Demir Kapija", "Gevgelija", "Gostivar", "Kavadarci", "Kicevo", "Kocani", "Kratovo", "Kriva Palanka", "Krusevo", "Kumanovo", "Makedonska Kamenica", "Makedonski Brod", "Negotino", "Ohrid", "Pehcevo", "Prilep", "Probistip", "Radovis", "Resen", "Sveti Nikole", "Stip", "Struga", "Strumica", "Tetovo", "Valandovo", "Veles", "Vinica"]
    municipalities = ["Centar", "Cair", "Karpos", "Gazi Baba", "Butel", "Kisela Voda", "Aerodrom", "Gjorce Petrov", "Suto Orizari", "Saraj", "Arachinovo", "Zelenikovo", "Ilinden", "Petrovec", "Studenicani", "Sopiste", "Cucer-Sandevo"]

    random_city = random.choice(cities)
    random_municipality = random.choice(municipalities)

    if random_city == "Skopje":
        return (random_city, random_municipality)
    else:
        return (random_city, "null")


def get_random_date(start_date = datetime(1990, 1, 1), end_date = datetime(2010, 12, 31)):
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return str((start_date + timedelta(days=random_days)).date())

def get_random_password():
    chars = string.ascii_letters + string.digits + "!#$%&()*+,-./:;<=>?@[\]^_`|~"
    return "".join(random.choice(chars) for _ in range(random.randint(8, 12)))

def get_payload():
    phone_number = get_phone_number()

    name, surname, gender = random.choice(names.macedonian_people)

    email = get_email(name, surname)

    city, municipality = get_city_municipality()

    birth_day = get_random_date()

    password = get_random_password()

    payload = {
        "phone_num" : phone_number,
        "name" : name,
        "surname" : surname,
        "email" : email,
        "city" : city,
        "municipality" : municipality,
        "gender" : gender,
        "birthdate" : birth_day,
        "password" : password
    }

    return payload