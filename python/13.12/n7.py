def happy_number(number):
    number = str(number)

    if len(number) != 6:
        return False

    first = int(number[0]) + int(number[1]) + int(number[2])
    second = int(number[3]) + int(number[4]) + int(number[5])

    return first == second


print(happy_number(123420))  # True
print(happy_number(723422))  # False