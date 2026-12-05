import random
while True:
         difficulty = input("Выбери сложность: легко или сложно: ").lower()
         if difficulty == "сложно":
                 number = random.randint(1, 20)
         else:
                 number = random.randint(1, 10)
         attempts = 0
         while attempts < 5:
                 user_number = int(input("Введите число: "))
                 attempts +=1
                 if user_number < number:
                         print("Загаданное число больше")
                 elif user_number > number:
                         print("Загаданное число меньше")
                 if user_number == number:
                         print("Ты угадал!")
                         break
         if user_number != number:
                 print(f"Попытки закончились! Загаданное число: {number}")
         answer = input("Хочешь сыграть ещё раз? ").lower()
         if answer == "нет":
                 print("Привет! Это обновлённая версия с GitHub")
                 break

