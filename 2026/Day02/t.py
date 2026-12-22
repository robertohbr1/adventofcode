cal = open("input.txt", "r", encoding="utf-8").read().split("\n")

caminho = list('roygbv')
robo = cal[0]

i = -1

def busca(letra):
    #Como caminho tem letras que não se repetem, podemos usar index para achar a posição da letra
    global i

    x = caminho.index(letra)

    if x > i:
        dist = x - i
    else:
        dist = len(caminho) - i + x
    i = x
    return dist
    
result = -1
for letra in robo:
    result += busca(letra) 

print('Answer 1: ', result) # 3714

#movi o R para o final e depois inverti a ordem das letras pois é o caminho mais longo
caminho2 = list('oygbvr')[::-1]
result = 1
for letra in caminho2:
    count = robo.count(letra)
    result += count * len(caminho) - 1
print('Answer 2: ', result) # 6097
