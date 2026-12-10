name = input() 
code = int(input())  
group = code // 100 
bed = code // 10 % 10
number = code % 10 
print("Группа №" + str(group) + ".")
print(str(number) + ". " + name + ".")
print("Шкафчик: " + str(code) + ".")
print("Кроватка: " + str(bed) + ".")
