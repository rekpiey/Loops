name = "Xylophone"
for c in name:
    print(c)

for x in range(1,30, 2):
    print(x)

for _ in range(5):
    print("Jaden")

for x in range(1, 13):
    print(f"(23 * {x}) = {23 * x}")

for i in range(1,8):
    for j in range(i):
        print("x", end="")
    print()

print("x", end="")
print("x")

total_sum = 0
num = 1
while num <= 10:
    total_sum = total_sum + num
    num += 1
print(total_sum)