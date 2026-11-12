k=0
while k!=1:
    num = int(input("Введите число: "))

    if num >= 0 and (int(num ** 0.5)) ** 2 == num:
        print("Число является полным квадратом.")
        k=1
    else:
        print("Число не является полным квадратом.")
