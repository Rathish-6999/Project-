# Task 1: Sales Report Basics Variables and types
a = 10
b = 10.5
c = "Sales Report"
d = [12000, 0, 8500, 15000, -200, 9800]
e = {"name": "Sales", "target": 30000}
f = {1, 2, 3, 4}
g = (100, 200, 300)

# Print each value and its type
print("----- Variable Types -----")
print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))
print(g, type(g))
# 2. Sales calculation
print("\n----- Sales Report -----")
sales = [12000, 0, 8500, 15000, -200, 9800]
total = 0
target = 30000
for x in sales:
    if x <= 0:
        print("Skipped invalid value", x)
        continue
    total += x
    print("Added", x, "total", total)
    if total > target:
        break
# 3. Check target status
if total > target:
    print("Target reached. Stopped at", total)
elif total == target:
    print("Target reached")
else:
    print("Target not reached")
