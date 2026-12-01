def indeks_minimum (spis):
    return spis.index (min (spis))


spis = list (map (int, input ("Введите числа через пробел: ").split ()))
print (indeks_minimum (spis))
