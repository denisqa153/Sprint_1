def digit_root(num):
    summa=0 #переменная для подсчета суммы
    for i in str(num): #цикл который проходится по числу перебирая каждую цифру
        summa+=int(i) #суммируем цифры числа

    if summa>=10: #выясняем является ли число двузначным 
        return digit_root(summa) #выполняем рекурсию
    else:
        return summa #выводим цифровой корень
