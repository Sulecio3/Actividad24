def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

def SumaNaturales(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n + SumaNaturales(n-1)

def fibo(n):
    if n == 0 or n == 1:
        return 1
    else:
        return fibo(n-1)+fibo(n-2)




while True:
    print("-----------MENU----------")
    print("1.Factorial de un numero")
    print("2.Suma de los primeros N números naturales")
    print("3.Calcular el n-ésimo número de Fibonacci")
    print("4.Contar cuántas veces aparece una letra en una palabra")
    print("5.Invertir una cadena de texto")
    print("6.Calcular la potencia de un número (base^exponente)")
    print("7.Salir")
    option = int(input("Ingrese la opcion a la que quiera ingresar: "))
    match option:
        case 1:
            numero = int(input("Ingrese el numero que desea descubrir el factorial: "))
            print(f"El factorial de {numero} es: {factorial(numero)}")
            input()
        case 2:
            numero = int(input("Ingrese el numero que desea sumar: "))
            print(f"La suma de sus numero es: {SumaNaturales(numero)}")
            input()
        case 3:
            numero = int(input("Ingrese que numero de la secuencia fibonacci quiere ingresar: "))
            print(f"El numero {numero} de la secuencia fibonacci es: {fibo(numero)}")
            input()