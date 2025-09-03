"""
nombre=input("ingrese su nombre: ")
edad=int(input("ingrese su edad: "))
profesion=input("ingrese su profesion: ")
print(f"{nombre} tiene {edad} años y su profesion es {profesion}") 
"""

#CALCULADORA BASICA
"""
num1=float(input("ingrese un numero: "))
num2=float(input("ingrese otro numero: "))
operador=input("ingrese un operador: +,-,*,/")

if operador =='+':
    resultado=num1+num2
elif operador == '-':
    resultado=num1 - num2
elif operador== '*':
    resultado=num1*num2
elif operador== '/':
    resultado=num1/num2
else:
    resultado= "operacion invalida"

print(f"el resultado es: {resultado}")  """


#CALCULADORA MEJORADA

def suma(num1,num2):
    return num1+num2

def resta(num1,num2):
    return num1-num2

def multiplicacion(num1, num2):
    return num1*num2

def division (num1,num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Error: No se puede dividir por cero"

def calculadora():
    try:
        num1=float(input("ingrese un numero: "))
        num2=float(input("ingrese otro numero: "))
        operador=input("ingrese un operador: +,-,*,/")

        if operador =='+':
            resultado=suma(num1,num2)
        elif operador == '-':
            resultado=resta(num1,num2)
        elif operador== '*':
            resultado=multiplicacion(num1,num2)
        elif operador== '/':
            resultado=division(num1,num2)
        else:
            print("Operación no válida")
            return

        print(f"El resultado es: {resultado}")

    except ValueError:
        print("Error: Debe ingresar números válidos")

if __name__ == "__main__":
    calculadora()