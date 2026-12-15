a = set(input("Введите элементы множества через пробел: ").split())
b = set(input("Введите элементы второго множества через пробел: ").split())

c = sorted(list(a.union(b)))
print(c)