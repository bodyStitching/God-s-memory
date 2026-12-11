n = int(input()) # текущие часы
m = int(input()) # текущие минуты
t = int(input()) # время доставки в минутах
n = (n + (t + m) // 60) % 24 
m = (m + t) % 60
print(str(n // 10) + str(n % 10) + ":" + str(m // 10) + str(m % 10))