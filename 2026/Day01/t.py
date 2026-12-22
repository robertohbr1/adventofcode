cal = open("input.txt", "r", encoding="utf-8").read().split("\n")

values = []
for i in cal:
    for l in values:
        if l[1] == int(i):
            l[0] += 1
            break
    else:
        values.append([1, int(i)])

#ordene values pela primeira coluna (quantidade de ocorrências) em ordem decrescente
values.sort(key=lambda x: x[0], reverse=True)

#multiplique os tres primeiros valores da segunda coluna (os números) e imprima o resultado
result = 1
for x in values[0:3]:
    result *= x[1]
print('Answer 1: ', result) # 136963232

#multiplique os tres ultimos valores da segunda coluna (os números) e imprima o resultado
result = 1
for x in values[-3:]:
    result *= x[1]
print('Answer 2: ', result) # 482478000
