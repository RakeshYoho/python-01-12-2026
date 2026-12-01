#Task 1

a = 10
b = 3.14
c = "Hello"
d = [1, 2, 3]
e = {"name": "Rakesh", "age": 22}
f = {1, 2, 3}
g = (4, 5, 6)

sales = [12000, 0, 8500, 15000, -200, 9800]
total = 0

for x in sales:
    if x <= 0:
        print("Skipped invalid value", x)
        continue

    total += x
    print("Added", x, "total", total)
    if total > 30000:
        break

if total > 30000:
    print("Target reached. Stopped at", total)
elif total == 30000:
    print("Target exactly 30000")
else:
    print("Target not reached")
