import json
import time
from datetime import date


def main():
    name = input("Hi! I am Ben. Enter your name: ")
    print(f"Welcome: {name}")

    age = int(input("What is your age? "))
    email = input("What is your email address? ")

    print("I am your activities tracker.")
    time.sleep(2)

    try:
        with open("activities.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    data["user"] = {
        "username": name,
        "age": age,
        "email": email,
        "maximum_work_time": 480
    }

    if "daily_activities" not in data:
        data["daily_activities"] = {}

    with open("activities.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("Profile saved!")
    add_activities()


def add_activities():
    with open("activities.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    today = str(date.today())

    if today not in data["daily_activities"]:
        data["daily_activities"][today] = []

    activity_name = input("Activity name: ")
    work_time = int(input("Work time (minutes): "))

    activities = data["daily_activities"][today]

    total_time = sum(a["work_time"] for a in activities)

    if work_time <= 0 or total_time + work_time > 480:
        print("Invalid work time or daily limit exceeded!")
        return

    activities.append({
        "name": activity_name,
        "work_time": work_time,
        "score": work_time
    })

    with open("activities.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Activity added! +{work_time} score")


main()
add_activities()