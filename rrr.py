while True:
    try:
        a = int(input("Выберите режим: получить код(0), получить число(1), конвертировать(2): "))
    except ValueError:
        print("Ошибка")
        continue
    
    if a == 0:
        try:
            l = int(input("Введите число: "))
            k = int(input("В двоичный(0), восьмеричный(1), шестнадцатеричный(2): "))
        except ValueError:
            print("Ошибка")
            continue
        try:
            if k == 0:
                print(bin(l)[2:])
            elif k == 1:
                print(oct(l)[2:])
            elif k == 2:
                print(hex(l)[2:]) 
        except NameError:
            print("Ошибка")
    
    elif a == 1:
        try:
            jj = int(input("Двоичный(0), восьмеричный(1), шестнадцатеричный(2): "))
        except ValueError:
            print("Ошибка")
            continue
        jjj = input("Введите код: ")
        try:
            if jj == 0:
                print(int(jjj, 2))
            elif jj == 1:
                print(int(jjj, 8))
            elif jj == 2:
                print(int(jjj, 16))
        except ValueError:
            print("Ошибка")
    elif a == 2:
        try:
            sss = int(input("Из какой системы: двоичная(2), восьмеричная(8), шестнадцатеричная(16): "))
            ttt = int(input("В какую систему: двоичная(2), восьмеричная(8), шестнадцатеричная(16): "))
        except ValueError:
            print("Ошибка")
            continue
        
        code = input("Введите код: ")
        
        try:
            # в десятич
            dd = int(code, sss)
            
            # из десятич в целевую систему
            if ttt == 2:
                print(bin(dd)[2:])
            elif ttt == 8:
                print(oct(dd)[2:])
            elif ttt == 16:
                print(hex(dd)[2:])
            else:
                print("Ошибка: неверная целевая система")
        except ValueError:
            print("Ошибка: некорректный код для выбранной системы")
    
    cikl = input("Продолжаем?: ")
    if cikl in ("no", "n", "NO", "N", "НЕТ", "нет", "0", "No"):
        break
