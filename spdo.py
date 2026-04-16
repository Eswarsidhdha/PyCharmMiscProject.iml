# ===== SPDO - SMART PERSONAL DATA ORGANIZER =====

import re
import json
import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ---------- PERSON CLASS ----------
class Person:

    def __init__(self, pid, name, age, phone, email, gender, city, interests):
        self.__id = pid
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email
        self.gender = gender
        self.city = city
        self.interests = interests

    def to_dict(self):
        return {
            "id": self.__id,
            "name": self.name,
            "age": self.age,
            "phone": self.phone,
            "email": self.email,
            "gender": self.gender,
            "city": self.city,
            "interests": self.interests
        }


# ---------- VALIDATORS ----------
def validate_email(email):
    return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email)

def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

def validate_age(age):
    try:
        age = int(age)
        return 0 < age < 120
    except:
        return False


# ---------- FILE OPERATIONS ----------
def save_json(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)

def load_json():
    try:
        with open("data.json", "r") as f:
            return json.load(f)
    except:
        return []

def export_csv(data):
    if not data:
        print("No data to export")
        return

    with open("data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


# ---------- ANALYSIS ----------
def analyze_data(records):
    if not records:
        print("No data available")
        return

    df = pd.DataFrame(records)

    print("\nAverage Age:", np.mean(df["age"]))
    print("\nGender Count:\n", df["gender"].value_counts())
    print("\nCity Count:\n", df["city"].value_counts())


# ---------- VISUALIZATION ----------
def show_charts(records):
    if not records:
        print("No data available")
        return

    df = pd.DataFrame(records)

    df["gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Gender Distribution")
    plt.show()

    df["age"].plot(kind="hist")
    plt.title("Age Distribution")
    plt.show()

    df["city"].value_counts().plot(kind="bar")
    plt.title("City Distribution")
    plt.show()


# ---------- MAIN ----------
records = load_json()

def add_record():
    name = input("Name: ")

    age = input("Age: ")
    if not validate_age(age):
        print("Invalid Age")
        return

    phone = input("Phone: ")
    if not validate_phone(phone):
        print("Invalid Phone")
        return

    email = input("Email: ")
    if not validate_email(email):
        print("Invalid Email")
        return

    gender = input("Gender: ")
    city = input("City: ")
    interests = input("Interests (comma): ").split(",")

    pid = len(records) + 1
    p = Person(pid, name, int(age), phone, email, gender, city, interests)

    records.append(p.to_dict())
    print("Record Added ✅")


def display_records():
    if not records:
        print("No records")
        return

    for r in records:
        print(r)


def search_record():
    key = input("Search name: ").lower()

    found = False
    for r in records:
        if key in r["name"].lower():
            print(r)
            found = True

    if not found:
        print("No match found")


# ---------- MENU ----------
while True:

    print("\n==== SPDO MENU ====")
    print("1 Add")
    print("2 Display")
    print("3 Search")
    print("4 Save JSON")
    print("5 Export CSV")
    print("6 Analyze")
    print("7 Charts")
    print("8 Exit")

    ch = input("Choice: ")

    if ch == "1":
        add_record()

    elif ch == "2":
        display_records()

    elif ch == "3":
        search_record()

    elif ch == "4":
        save_json(records)

    elif ch == "5":
        export_csv(records)

    elif ch == "6":
        analyze_data(records)

    elif ch == "7":
        show_charts(records)

    elif ch == "8":
        break