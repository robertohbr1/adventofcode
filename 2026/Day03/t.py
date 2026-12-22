cal = open("input.txt", "r", encoding="utf-8").read().split("\n")

#converter cal em um array de letras
cal = [list(line) for line in cal]

conta = 0
squares = set()

def busca(x, y):
    global conta

    n = 1
    while 1 == 1:
        while cal[x][y + n] != '#':
            n += 1
            if y + n >= len(cal[x]):
                return
        if x + n >= len(cal):
            return
        if cal[x + n][y] + cal[x + n][y + n] == '##':
            conta += 1
        n += 1
        if y + n >= len(cal):
            return

def busca2(x, y, z):
    global squares

    n = 1
    while 1 == 1:
        while cal[x + z][y + n] != '#':
            n += 1
            if y + n >=len(cal):
                return
        if x + n + z >= len(cal):
            return
        if y - z < 0:
            return
        if  cal[x + n][y - z] + cal[x + n + z][y + n - z] == '##':
            squares.add(frozenset(((x, y), (x + z, y + n), (x + n, y - z), (x + n + z, y + n - z))))
        n += 1
        if y + n >= len(cal) or  x + n >= len(cal):
            return


for x in range(len(cal) - 1):
    for y in range(len(cal[x])-1):
        if cal[x][y] == '#':
            busca(x, y)


print('Answer 1: ', conta) # 325

for x in range(len(cal) - 1):
    for y in range(len(cal[x])-1):
        for z in range(0, len(cal[x]) - x):
            if cal[x][y] == '#':
                busca2(x, y, z)

# print(squares)

print('Answer 2: ', len(squares)) # 1252
