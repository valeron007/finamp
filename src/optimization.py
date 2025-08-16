def sum_numbers():
    # проблема в том что файл может быть огромный и может не поместиться в оперативную память
    # лучше считывать по кускам
    
    file = open("numbers.txt", "r")
    data = file.readlines()
    sum = 0
    for num in data:
        try:
            sum += int(num.strip())
        except:
            print("Ошибка при преобразовании числа:", num)
    print("Сумма чисел: " + str(sum))
    file.close()
    
# оптимизированная функция для подсчёта суммы чисел из файла
# считываем файл построчно использую конструкцию for

def sum_numbers_optima():
    sum = 0
    with open("numbers.txt", "r") as f:
        for num in f:
            try:
                sum += int(num.strip())
            except:
                print("Ошибка при преобразовании числа:", num)        
    
    print("Сумма чисел: " + str(sum))
                
sum_numbers_optima()

