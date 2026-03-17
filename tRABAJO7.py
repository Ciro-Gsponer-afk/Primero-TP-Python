"""crear un programa que le pida al usuario
nombre, edad y ciudad de residencia, realizar
cálculos basados en la edad, y luego mostrará
la información en pantalla 
(# Pedir al usuario que ingrese su nombre
# Pedir al usuario que ingrese su edad
# Pedir al usuario que ingrese su ciudad de residencia
# Calcular el año de nacimiento
# Saludar al usuario y mostrar la información
# Comprobar si la edad es mayor de 18 años
# Comprobar si la edad es un múltiplo de 5)"""

Nombre = input("Nombre : ")
Edad = int(input("Edad : "))
Ciudad = input("Ciudad :" )

Año = 2026 - int(Edad)


print("Hola", Nombre,"Nacido en ",Ciudad)
print("Naciste en el año", Año)

if Edad >= 18 :
    print("Eres mayor")
else :
    print("Eres menor")
    
if Edad % 5 == 0 :
    print("Tu edad es multiplo de 5")