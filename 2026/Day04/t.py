import itertools
import re

cal = open("Day04/input.txt", "r", encoding="utf-8").read().split("\n")

conta = 0

def corresponde(texto, busca):
    return re.fullmatch(texto, busca) is not None

def corresponde2(texto1, texto2):
   texto2 += '.' * (len(texto1) - len(texto2))      
   padrao = []
   for c1, c2 in zip(texto1, texto2):
        if c1 == "." and c2 == ".":
            pass
        elif c1 == ".":
            pass
        elif c2 == ".":
            pass
        elif c1 == c2:
            pass
        else:
            return False

   return True


def procura(texto):
    letras = list(dict.fromkeys([char for char in texto if char != '?']))
    #se letras for vazio, significa que o texto é composto apenas por '?', então podemos retornar qualquer letra, por exemplo 'b'
    if not letras:
        return 'b'

    tam = len(texto)
    texto = ".*" + texto.replace("?", ".") + ".*"
    for x in range(1, tam + 1):
        print(x)
        for combinacao in itertools.product(letras, repeat=x):
            candidato = ''.join(combinacao)
            if corresponde(texto, candidato * tam):
                return candidato

teste2 = ""
for lin in cal:
    teste2 += lin
    busca = procura(lin)

    # print(busca, len(busca))
    conta += len(busca)

print('Answer 1: ', conta) # 7920

def busca2(texto):
    texto = texto.replace("?", ".")
    for x in range(1, len(texto) + 1):
        #quebra texto em um array de strings de tamanho x
        partes = [texto[i : i + x] for i in range(0, len(texto), x)]
        encontrou = True
        for y in range(len(partes) - 1):
            #compare regex partes[y] com partes[y +1], aceitando '.' como curinga em qualquer dos dois
            if not corresponde2(partes[y], partes[y + 1]):
                encontrou = False
        if encontrou:
            return x

print('Answer 2: ', busca2(teste2)) # 1912
