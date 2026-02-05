# 1
user = {"name": "Ali", "age": 18}

match user:
    case {"name": name, "age": age}:
        print(name, age)
    case _:
        print("Noma'lum format")


# 2
kun = int(input("kun kirit: "))

match  kun:
    case 1|5:
        print("ish kuni")
    case 6|7:
        print("dam olish")
    case _:
        print("bunday kun yoq")

