import random


def random_number(start, end):
    return random.randint(start, end)


def random_list(size, start=1, end=100):
    numbers = []
    for _ in range(size):
        numbers.append(random_number(start, end))
    return numbers


def shuffle_list(numbers):
    # Перемешиваем копию, чтобы сохранить исходный список.
    result = numbers.copy()
    random.shuffle(result)
    return result
