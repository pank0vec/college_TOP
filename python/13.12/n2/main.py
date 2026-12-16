import string_utils
import random_utils
import constants

print("1. Работа со строками")
for word in ["шалаш", "питон"]:
    print("Слово:", string_utils.to_upper(word))
    print("Количество символов:", string_utils.count_chars(word))
    if string_utils.is_palindrome(word):
        print("Палиндром")
    else:
        print("Не палиндром")

print("\n2. Случайные числа")
print("Число от 1 до 10:", random_utils.random_number(1, 10))
numbers = random_utils.random_list(5, 1, 20)
print("Исходный список:", numbers)
print("После перемешивания:", random_utils.shuffle_list(numbers))

print("\n3. Расчёты с константами")
radius = 5  # м
area = constants.PI * radius ** 2
print("Площадь круга радиусом 5 м:", round(area, 2), "м²")

mass1 = 10  # кг
mass2 = 20  # кг
distance = 2  # м
force = constants.G * mass1 * mass2 / distance ** 2
print("Сила притяжения двух тел:", force, "Н")

seconds = 2
path = constants.C * seconds
print("Путь света за 2 секунды:", path, "м")

#кирпичом по eggs 
