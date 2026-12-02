import csv
student_data = [
    {"id": 101, "name": "aman", "grade": "A+"},
    {"id": 102, "name": "babu", "grade": "A"},
    {"id": 103, "name": "ravi", "grade": "A+"}
]
f = open("CO5/student_data.csv", "w", newline="")
writer = csv.DictWriter(f, fieldnames=["id", "name", "grade"])
writer.writeheader()
writer.writerows(student_data)
f.close()
f = open("CO5/student_data.csv", "r")
for i in csv.reader(f):
    print(i)
