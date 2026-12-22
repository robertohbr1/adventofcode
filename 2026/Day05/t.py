import itertools
import re

cal = open("Day05/input.txt", "r", encoding="utf-8").read().split("\n")

teclas = ("] " + cal[0] + " [").split("] [")[1:-1]

resp = {0}

def soma(qtd):
    for x in range(qtd):
        # print(x)
        copResp = resp.copy()
        for numAtual in copResp:
            for val in teclas:
                if val =="oct":
                    num = int(oct(numAtual)[2:])
                elif val == "bksp":
                    num = numAtual // 10
                elif val.startswith("*"):
                    num = numAtual * int(val[1])
                elif val.startswith("/"):
                    num = numAtual // int(val[1])
                elif val[1:3] == "->":
                    num = int(str(numAtual).replace(val[0], val[3]))
                elif val == "":
                    pass
                else:
                    num = numAtual * 10 + int(val)

                if num < 10_000:
                    resp.add(num)

        if len(copResp) == len(resp):
            break

    conta = 0
    for x in resp:
        # print(x)
        conta += x
    return conta

print('Answer 1: ', soma(3)) # 23972

print('Answer 2: ', soma(1000)) # 41361389