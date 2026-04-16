import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import re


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


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

def validate_age(age):
    try:
        age = int(age)
        return 0 < age < 120
    except:
        return False


def save_json(data):
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)
    print("Data saved successfully")

def load_json():
    try:
        with open("data.json", "r") as f:
            return json.load(f)
    except:
        return []


records = load_json()


def add_record():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    if not validate_age(age):
        print("Invalid Age")
        return
    phone = input("Enter Phone: ")
    if not validate_phone(phone):
        print("Invalid Phone")
        return
    email = input("Enter Email: ")
    if not validate_email(email):
        print("Invalid Email")
        return
    gender = input("Enter Gender: ")
    city = input("Enter City: ")
    interests = input("Enter Interests (comma separated): ").split(",")
    pid = len(records) + 1
    person = Person(pid, name, int(age), phone, email, gender, city, interests)
    records.append(person.to_dict())
    print("Record Added Successfully")

def display_records():
    if not records:
        print("No records found")
        return
    for r in records:
        print("\n----------------------")
        for key, value in r.items():
            print(f"{key}: {value}")

def search_record():
    key = input("Enter name to search: ").lower()
    for r in records:
        if r["name"].lower() == key:
            print("\nRecord Found:")
            print(r)
            return
    print("No record found")

def delete_record():
    try:
        pid = int(input("Enter ID to delete: "))
    except:
        print("Invalid ID")
        return
    global records
    records = [r for r in records if r["id"] != pid]
    print("Record deleted")

def analyze_data():
    if not records:
        print("No data to analyze")
        return
    df = pd.DataFrame(records)
    print("\n--- Data Analysis ---")
    print("Average Age:", round(np.mean(df["age"]), 2))
    print("\nGender Count:")
    for g, c in df["gender"].value_counts().items():
        print(f"{g} : {c}")
    print("\nCity Count:")
    for cty, c in df["city"].value_counts().items():
        print(f"{cty} : {c}")

def show_charts():
    if not records:
        print("No data to visualize")
        return
    df = pd.DataFrame(records)

    # Pie chart
    fig, ax = plt.subplots()
    df["gender"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax)
    ax.set_title("Gender Distribution")
    ax.set_ylabel("")
    plt.tight_layout()
    plt.savefig("gender_chart.png")
    plt.close(fig)

    # Histogram
    fig, ax = plt.subplots()
    df["age"].plot(kind="hist", ax=ax)
    ax.set_title("Age Distribution")
    plt.tight_layout()
    plt.savefig("age_chart.png")
    plt.close(fig)

    # Bar chart
    fig, ax = plt.subplots()
    df["city"].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("City Distribution")
    plt.tight_layout()
    plt.savefig("city_chart.png")
    plt.close(fig)

    print("Charts saved as images (PNG files)")


def main():
    while True:
        print("\n===== SPDO MENU =====")
        print("1. Add Record")
        print("2. Display Records")
        print("3. Search Record")
        print("4. Delete Record")
        print("5. Save Data")
        print("6. Analyze Data")
        print("7. Generate Charts")
        print("8. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_record()
        elif choice == "2":
            display_records()
        elif choice == "3":
            search_record()
        elif choice == "4":
            delete_record()
        elif choice == "5":
            save_json(records)
        elif choice == "6":
            analyze_data()
        elif choice == "7":
            show_charts()
        elif choice == "8":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()