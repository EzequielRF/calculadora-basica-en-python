while True:

    print("=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        operacion = "+"
    elif opcion == "2":
        operacion = "-"
    elif opcion == "3":
        operacion = "*"
    elif opcion == "4":
        operacion = "/"
    elif opcion == "5":
        break
    else:
        print("Opción no válida")
        continue

    a = float(input("Ingrese un valor: "))
    b = float(input("Ingrese otro valor: "))

    if operacion == "+":
        print("El resultado de la suma es:", a + b)
    elif operacion == "-":
        print("El resultado de la resta es:", a - b)
    elif operacion == "*":
        print("El resultado de la multiplicación es:", a * b)
    elif operacion == "/":
        if b != 0:
            print("El resultado de la división es:", a / b)
        else:
            print("No se puede dividir por cero")
    else:
        print("Operación no válida")
