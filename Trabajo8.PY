"""8.  crearemos un programa que verifica si
un número ingresado por el usuario es positivo,
negativo o cero, y también si es un número par o impar."""


Num = int(input("ingrese un numero : "))

if Num > 0 :
    print("Es mayor")
if Num == 0 :
    print("Es cero")
if Num < 0 :
    print("Es menor")

if Num % 2 == 0 : 
    print("El numero es par")
else :
    print("El numero es impar")