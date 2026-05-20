import random


secret_number = random.randint(1, 100)

print("Я загадал число от 1 до 100.")

while True:
    guess = int(input("Введите ваше число: "))

    if guess > secret_number:
        print("Слишком много, попробуйте еще раз")
    elif guess < secret_number:
        print("Слишком мало, попробуйте еще раз")
    else:
        print("Вы угадали, поздравляем!")
        break
