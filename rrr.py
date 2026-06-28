while True:
    zavershenie_cikla = None
    try:
        rezhimi = int(input('1- узнать остаток числа, 2- узнать число.: '))
        diapozon = int(input("Диапазон числа 0-14, 0-104, 0-186, 0-10.402, 0-999.999\nВведите номер вашего выбора (если от 0 до 14 то 1 итд): "))
        if diapozon not in (1, 2, 3, 4, 5):
            print("Ошибка, вводите числа только от 1 до 5")
            continue
    except ValueError:
        print("Ошибка!")
        continue
    match rezhimi:
        case 1:
            try:
                users_num = int(input("Введите число"))
            except ValueError:
                print("Ошибка!")
                continue
            match diapozon:
                case 1:
                    print(f"Ваши остатки:\nпри делении на 3: {users_num % 3},\nпри делении на 5: {users_num % 5}")
                case 2:
                    print(f"Ваши остатки:\n при делении на 3: {users_num % 3},\nпри делении на 5:{users_num % 5},при делении на 7: \n{users_num % 7}")
                case 3:
                    print(f"Ваши остатки:\nпри делении на 11: {users_num % 11},\nпри делении на 17: {users_num % 17}")
                case 4:
                    print(f"Ваши остатки:\nпри делении на 101: {users_num % 101},\nпри делении на 103: {users_num % 103}")
                case 5:
                    print(f"Ваши остатки:\nпри делении на 997: {users_num % 997},\nпри делении на 1009: {users_num % 1009}")

        case 2:
            first_ost = None
            second_ost = None
            third_ost = None
            match diapozon:
                case 1:
                    try:
                        first_ost = int(input("Введите остаток при делении на 3: "))
                        second_ost = int(input("Введите остаток при делении на 5: "))
                    except ValueError:
                        print("Ошибка!")
                        continue
                    itog_num = (first_ost * 5 *2 + second_ost *3 *2) % 15
                    print(itog_num)
                case 2:
                    try:
                        first_ost = int(input("Введите остаток при делении на 3: "))
                        second_ost = int(input("Введите остаток при делении на 5: "))
                        third_ost = int(input("Введите остаток при делении на 7: "))
                    except ValueError:
                        print("Ошибка!")
                        continue
                    itog_num = (first_ost*35*2 + second_ost*21*1 + third_ost*15*1) % 105
                    print(itog_num)
                case 3:
                    try:
                        first_ost = int(input('Введите остаток при делении на 11: ' ))
                        second_ost = int(input("Введите остаток при делении на 17: "))
                    except ValueError:
                        print("Ошибка!")
                        continue
                    itog_num = (first_ost*17*2+second_ost*11*14) % 187
                    print(itog_num)
                case 4:
                    try:
                        first_ost = int(input("Введите остаток при делении на 101: "))
                        second_ost = int(input("Введите остаток при делении на 103: "))
                    except ValueError:
                        print("Ошибка!")
                        continue
                    itog_num = (first_ost*103*51+second_ost*101*51) % 10403
                    print(itog_num)
                case 5:
                    try:
                        first_ost = int(input("Введите остаток при делении на 997: "))
                        second_ost = int(input("Введите остаток при делении на 1009: "))
                    except ValueError:
                        print("Ошибка!")
                        continue
                    itog_num = (first_ost*1009*914+second_ost*997*84) % 1005973
                    print(itog_num)
    try:
        zavershenie_cikla = input("Продолжаем Д/н?: ")
    except KeyboardInterrupt:
        print("Ошибка")
        break
    if zavershenie_cikla in ("Yes" , "YES" , "yes", "Да", "ДА", "да", "1","д"):
        continue
    elif zavershenie_cikla in ("No","no","нет","Нет","NO","n","н","НЕТ","0"):
        break

