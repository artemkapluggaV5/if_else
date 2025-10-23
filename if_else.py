#Попроси пользователя ввести число.
#Если оно больше нуля — выведи “Число положительное”,
#если меньше — “Число отрицательное”,
#если равно нулю — “Это ноль”.
number = int(input("Enter a number: "))
if number > 0:
    print("Число положительное")
elif number == 0:
    print("Это ноль")
else:
    print("Число отрицательное")

#Попроси пользователя ввести возраст.
#Если возраст меньше 18 — выведи “Доступ запрещён”.
#Иначе — “Доступ разрешён”.
age = int(input("Enter your age: "))
if age >= 18:
    print("Доступ разрешен")
else:
    print("Доступ запрещен")

#Попроси ввести два числа.
#Определи и выведи, какое из них меньше.
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
min_number = 0
if a < b:
    min_number = a
else:
    min_number = b

print(f"Меньшее число: {min_number}")

#Попроси пользователя ввести число.
#Определи:
#чётное ли оно,
#делится ли на 5.
#Выведи результаты в виде двух отдельных сообщений.

enterNumber = int(input("Enter a number: "))
if enterNumber % 2 == 0:
    print("Четное")
else:
    print("Не четное")
if enterNumber % 5 == 0:
    print("Делится на 5")
else:
    print("Не делится на 5")

#Попроси ввести номер месяца (от 1 до 12).
#Выведи, к какому времени года он относится:
#зима — 12, 1, 2
#весна — 3, 4, 5
#лето — 6, 7, 8
#осень — 9, 10, 11
month = int(input("Номер месяца от 1 до 12: "))
if month == 12 or month == 1 or month == 2:
    print("Зима")
elif month == 3 or month == 4 or month == 5:
    print("Весна")
elif month == 6 or month == 7 or month == 8:
    print("Лето")
elif month == 9 or month == 10 or month == 11:
    print("Осень")
else:
    print("Ошибка: введите число от 1 до 12")

#Создай в коде логин и пароль:
#Попроси пользователя ввести логин и пароль.
#Если всё совпадает — выведи “Добро пожаловать!”,
#иначе — “Ошибка доступа”.

login = "admin"
password = "qwerty"
enterLogin = input("Enter your login: ")
enterPassword = input("Enter your password: ")
if enterLogin == login and enterPassword == password:
    print("Добро пожаловать")
else:
    print("Ошибка доступа")

#Попроси пользователя ввести два числа и знак операции (+, -, *, /).
#Используй if / elif / else, чтобы выполнить соответствующую операцию.
#Если введён неизвестный знак — выведи “Ошибка: неверная операция”.

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = str(input("Введи знак операции: "))
if c == "+":
    print(a + b)
elif c == "-":
    print(a - b)
elif c == "*":
    print(a * b)
elif c == "/":
    print(a / b)
else:
    print("Ошибка: неверная операция")

#Попроси пользователя ввести количество баллов (от 0 до 100).
#Выведи оценку:
#90–100 → “Отлично”
#75–89 → “Хорошо”
#50–74 → “Удовлетворительно”
#ниже 50 → “Неудовлетворительно”

grade = int(input("Enter a grade: "))
if grade >= 90 and grade <= 100:
    print("Отлично")
elif grade >= 75 and grade <= 89:
    print("Хорошо")
elif grade >= 50 and grade <= 74:
    print("Удовлетворительно")
elif grade < 50:
    print("Неудовлетворительно")
else:
    print("Неизвестное число")

#Попроси пользователя ввести год.
#Определи, является ли он високосным:
#Год високосный, если он делится на 4, но не делится на 100,
#или делится на 400.
#Выведи результат.
year = int(input("Enter a year: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("Высококосный год")
else:
    print("Не высококосный")

#Попроси пользователя ввести три стороны треугольника.
#Проверь:
#если все стороны равны — “Равносторонний”;
#если две равны — “Равнобедренный”;
#если все разные — “Разносторонний”.
a = int(input("Enter a number: "))
b = int(input("Enter a second number: "))
с = int(input("Enter a third number"))
if a == b and a == c:
    print("Равносторонний")
elif a == b or a == c or b == c:
    print("Равнобедренный")
else:
    print("Разносторонний")