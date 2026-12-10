number_1 = int(input())
number_2 = int(input())
c = (number_1 % 10 + number_2 % 10) % 10
b = (number_1 // 10 % 10 + number_2 // 10 % 10) % 10
a = (number_1 // 100 % 10 + number_2 // 100 % 10) % 10
number = a * 100 + b * 10 + c
print(number)
