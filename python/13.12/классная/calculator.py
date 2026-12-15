for i in range(1,6):
    s = input("Знак (+,-,*,/): ")
    if s == 'q':
        break
    if s in ('+','-','*','/'):
        X = float(input("введите первое число: "))
        Y = float(input("введите второе число: "))
        if s == '+':
            print(X+Y)
        elif s == '-':
            print(X-Y)
        elif s == '*':
            print(X*Y)
        elif s == '/':
            if Y != 0:
                print(X%Y)
            else:
                print("деление на ноль запрещено!")
        else:
            print("Неверный знак операции!")
         