import random as rn
from random import randint

def triangle(x, a, b, c, d):
    if x < a or x > d:
        return 0
    elif a < x <= b:
        return(x-a)/(b-a)
    elif b < x <= c:
        return 1
    elif c < x <=d:
        return(d-x)/(d-c)
def obrabotka(t):
    print("Это temp", t, ":", triangle(t, min, min_norm, max_norm, max))

print("Введите минимальную температуру, стабильный диапазон температур и предел температур по очереди по одному числу")
while True:
    try:
        min = int(input("min: "))
        if min < 0:
            print("Введите число более нуля")
            continue
        else:
            break
    except ValueError:
        print("Введите целое число")
while True:
    try:
        min_norm = int(input("min_norm: "))
        if min_norm <= min:
            print("Число должно быть больше минимального значения температуры")
            continue
        else:
            break
    except ValueError:
        print("Введите целое число")
while True:
    try:
        max_norm = int(input("max_norm: "))
        if max_norm <= min_norm:
            print("Число должно быть больше начального значения диапазона температур")
            continue
        else:
            break
    except ValueError:
        print("Введите целое число")
while True:
    try:
        max = int(input("max: "))
        if max <= max_norm:
            print("Число должно быть выше максимального значения диапазона температур")
            continue
        else:
            break
    except ValueError:
        print("Введите целое число")
temperatur_massiv = []
for r in range (25):
    temperatur_massiv.append(rn.randint(1, 50))
temperatur_massiv.sort()
for temp in temperatur_massiv:   
    obrabotka(temp)

