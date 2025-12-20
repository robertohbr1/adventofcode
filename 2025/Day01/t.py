cal = open("2025\Day01\input.txt", "r", encoding="utf-8").read().split("\n")

x1 = x2 = 0
p = 50
for i in cal:
    n = int(i.replace("L", "-").replace("R", ""))

    z = p == 0
    r, p = divmod(p + n, 100)

    x1 += p == 0

    x2 += abs(r)
    if n < 0:
        x2 += (p == 0) - z

print('Answer 1: ', x1) # 1147

print('Answer 2: ', x2) #6789
