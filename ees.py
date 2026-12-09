def show(p):
    s = ""
    for i in range(len(p) - 1, -1, -1):
        if p[i] != 0:
            s += " + " + str(p[i]) + "x^" + str(i)
    return s[3:] if s else "0"


def read(name):
    n = int(input("Degree of " + name + ": "))
    p = []
    for i in range(n + 1):
        p.append(float(input("Coefficient of x^" + str(i) + ": ")))
    return p


def add(a, b):
    size = max(len(a), len(b))
    r = []
    for i in range(size):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        r.append(x + y)
    return r


def sub(a, b):
    size = max(len(a), len(b))
    r = []
    for i in range(size):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        r.append(x - y)
    return r


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            r[i + j] += a[i] * b[j]
    return r


p1 = [0]
p2 = [0]
while True:
    print("\n1. Enter P1")
    print("2. Enter P2")
    print("3. Add")
    print("4. Subtract")
    print("5. Multiply")
    print("0. Exit")
    c = input("Choice: ")
    if c == "1":
        p1 = read("P1")
        print("P1 =", show(p1))
    elif c == "2":
        p2 = read("P2")
        print("P2 =", show(p2))
    elif c == "3":
        print("Sum =", show(add(p1, p2)))
    elif c == "4":
        print("Difference =", show(sub(p1, p2)))
    elif c == "5":
        print("Product =", show(mul(p1, p2)))
    elif c == "0":
        break
    else:
        print("Wrong choice")