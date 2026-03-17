"""6. Escribe un programa que utilice operadores
de asignación para realizar operaciones como 
incrementar o decrementar el valor de una variable.
"""

Numero1 = int(input("El Numero es : "))
print("CUIDADO, AL LLEGAR A 0 SE TERMINA TODO")
while Numero1 != 0 :
    
    Op = input("Sumarle : ")

    Numero1 += int(Op)

    print(Numero1)
    
    