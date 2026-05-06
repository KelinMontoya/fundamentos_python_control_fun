fruta = input("Ingrese fruta: ")

match fruta:
    case "manzana":
        print("Roja")
    case "banana":
        print("Amarilla")
    case _:
        print("No reconocida")
        