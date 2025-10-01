a = True
b = False
print(a and b)
print(a or b)
print(not a)

x = 10
print(x == 5)
print(x != 5)
print(x > 5)
print(x < 5)
print(x >= 10)
print(x <= 10)

num = 7
if num > 10:
    print("больше 10")
elif num == 10:
    print("равно 10")
else:
    print("меньше 10")

res = "да" if num > 5 else "нет"
print(res)

if num > 0 and num < 20:
    print("в пределах от 1 до 19")

i = 0
while i < 5:
    print("i =", i)
    i += 1

for ch in "Python":
    print(ch)

for i in range(5):
    print(i)

for i in range(2, 10, 2):
    print(i)

for i in range(3):
    for j in range(2):
        print(i, j)

for i in range(10):
    if i == 5:
        break
    if i % 2 == 0:
        continue
    print("нечетное", i)
