#1 ім'я та вік
name = input("Введіть своє ім'я: ")
age = input("Введіть свій вік: ")
print(f"Привіт {name}, тобі {age}!")

#2 більше 18-ти років
age = int(input("Введіть свій вік: "))
if age >= 18:
    print("Вхід дозволено!")
else:
    print("Вхід заборонено!")

#3 гру Вгадай число
import random

secret = random.randint(1, 10)
attempts = 3

print("Я загадав число від 1 до 10. У тебе 3 спроби!")

for i in range(attempts):
    guess = int(input("Введи своє число: "))
    if guess == secret:
        print("Вітаю, ти вгадав!")
        break
    elif guess > secret:
        print("Менше!")
    else:
        print("Більше!")
else:
    print(f"Спроби закінчились. Загадане число було {secret}.")

#4 з і по
start = int(input("Введіть число з: "))
end = int(input("Введіть число по: "))

for i in range(start, end + 1):
    print(i)

#5 тільки парні числа від 1 до n
n = int(input("Введіть n: "))

for i in range(n, 0, -1):
    if i % 2 == 0:
        print(i, end=" ")

#6 знаходити факторіал числа
n = int(input("Введіть число n: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(f"Факторіал числа {n} = {factorial}")

#7 визначати оцінку
score = int(input("Введіть кількість балів: "))

if 0 <= score <= 49:
    print("Незадовільно")
elif 50 <= score <= 69:
    print("Задовільно")
elif 70 <= score <= 89:
    print("Добре")
elif 90 <= score <= 100:
    print("Відмінно")
else:
    print("Некоректна кількість балів!")

#8 калькулятор
a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
operation = input("Введіть дію (+, -, *, /): ")

if operation == "+":
    print(f"Результат: {a + b}")
elif operation == "-":
    print(f"Результат: {a - b}")
elif operation == "*":
    print(f"Результат: {a * b}")
elif operation == "/":
    if b == 0:
        print("Ділення на нуль!")
    else:
        print(f"Результат: {a / b}")
else:
    print("Невідома операція!")
