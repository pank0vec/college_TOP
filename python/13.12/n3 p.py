def draw_line(length, direction, symbol):
    if direction == "горизонтальная":
        print(symbol * length)

    elif direction == "вертикальная":
        for i in range(length):
            print(symbol)

a = int(input("Введите длину линии u: "))
b = int(input("Введите длину линии в: "))

draw_line(a, "горизонтальная", "*")
draw_line(b, "вертикальная", "#")
