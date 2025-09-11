def sumar(num1,num2):
    return num1+num2

def restar(num1,num2):
    return num1-num2

def multiplicar(num1, num2):
    return num1*num2

def dividir(a, b):
    if b == 0:
        raise ValueError("no se puede dividir por cero")
    return a / b

def calculadora():
    try:
        num1=float(input("ingrese un numero: "))
        num2=float(input("ingrese otro numero: "))
        operador=input("ingrese un operador: +,-,*,/")

        if operador =='+':
            resultado=sumar(num1,num2)
        elif operador == '-':
            resultado=restar(num1,num2)
        elif operador== '*':
            resultado=multiplicar(num1,num2)
        elif operador== '/':
            resultado=dividir(num1,num2)
        else:
            print("Operación no válida")
            return

        print(f"El resultado es: {resultado}")

    except ValueError:
        print("Error: Debe ingresar números válidos")

if __name__ == "__main__":
    calculadora()