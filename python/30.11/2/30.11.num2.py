def sort (stroka):
    chisla = stroka.split ()
    chisla.sort (key=float)
    return " ".join (chisla)


stroka = input ("Введите числа через пробел: ")
print (sort (stroka))
