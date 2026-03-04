
while True:
    t = input('Выбери действие или хватит чтобы закончить: +, -, /, *, **, хватит ')
    if t == 'хватит':
        break
    try:
        x = float(input('Первое число:   '))
    except ValueError:
        print('ТОЛЬКО ЧИСЛА!!!!!')
        continue

    try:
        z = float(input("Второе число:   "))
    except ValueError:
        print('ТОЛЬКО ЧИСЛА!!!!!')
        continue
    
    num1 = x
    num2 = z


    


    if t == '+':
        print (num1 + num2)
    if t == "-":
        print(num1 - num2)
    





    try:
        if t == '/':
            print(num1 / num2)
    except ZeroDivisionError:
        print('НЕЛЬЗЯ НА НУЛЬ ДЕЛИТЬ!!!')
        continue
    
    
    




    if t == '*':
        print(num1 * num2)
    if t == '**':
        print(num1 ** num2) 


        break
