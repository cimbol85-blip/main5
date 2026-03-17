import  random
command = input("введите команду ")
if command == "создай мне пароль":
    code = ""
    for i in range(6):
        code = code + str(random.randint(0,9))
    print("пароль:", code)
