print("Hello, world!")

x = 5
y = "Привет"
print(x, y)

a = 10
b = 3.14
c = "строка"
d = True
print(type(a), type(b), type(c), type(d))

sum_ = a + 7
diff = a - 2
prod = a * 3
div = a / 2
floor_div = a // 3
mod = a % 4
exp = 2 ** 3
print(sum_, diff, prod, div, floor_div, mod, exp)

s = "123"
num = int(s)
f = float(s)
st = str(456)
print(num, f, st, type(num), type(f), type(st))

s = "Hello, Python!"
print(s[0])
print(s[-1])
print(s[2:5])
print(s[:5])
print(s[6:])
print(s + " World")
print(s * 2)

s2 = "  hello world  "
print(s2.strip())
print(s2.upper())
print(s2.lower())
print(s2.replace("hello", "hi"))
print(s2.split())
print(" ".join(["join", "these", "words"]))

print("world" in s2)
print(s2.find("world"))
print(s2.startswith("  h"))
print(s2.endswith("d  "))
