import csv
import json
import requests

# Function to calculate grade
def grade(x):
    if x >= 90:
        return "A"
    elif x >= 80:
        return "B"
    elif x >= 70:
        return "C"
    elif x >= 60:
        return "D"
    else:
        return "F"


# List to store student records
students = []

# Read CSV file
with open("students.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    for student in reader:

        total_marks = int(student["m1"]) + int(student["m2"]) + int(student["m3"])

        average = total_marks / 3

        record = {
            "roll": student["roll"],
            "name": student["name"],
            "dept": student["dept"],
            "total": total_marks,
            "average": average,
            "grade": grade(average)
        }

        students.append(record)


# Fetch supplementary data from API
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10
    )

    response.raise_for_status()
    api_data = response.json()

except requests.RequestException as e:
    print("API Error:", e)
    api_data = []


# Combine student and API data
result = {
    "students": students,
    "supplementary_data": api_data
}


# Save as JSON file
with open("result.json", "w") as file:
    json.dump(result, file, indent=4)


print("Student records processed successfully!")
print("JSON file created successfully!")