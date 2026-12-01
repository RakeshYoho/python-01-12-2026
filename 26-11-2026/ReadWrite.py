import csv, json

names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]
with open("names.txt", "w") as f:
    for n in names:
        f.write(n + "\n")

with open("names.txt") as f:
    for i, line in enumerate(f, 1):
        print(f"{i}. {line.strip()}")

students = [("Arun", 55), ("Priya", 45), ("Rahul", 72),
            ("Divya", 88), ("Karthik", 60)]
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "marks"])
    w.writerows(students)

with open("students.csv") as f:
    rows = list(csv.DictReader(f))

above = [f"{r['name']} {r['marks']}" for r in rows if int(r["marks"]) > 60]
print("Above 60:", " | ".join(above))

data = [{"name": r["name"], "marks": int(r["marks"])} for r in rows]
with open("students.json", "w") as f:
    json.dump(data, f, indent=2)

#with open("students.json") as f:
#    print(json.load(f))

try:
    with open("missing.txt") as f:
        f.read()
except FileNotFoundError:
    print("missing.txt -> File not found")