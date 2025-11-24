sumatot=0
contador = float(input("Introduce la cantidad de numeros a sumar: "))
while contador > 0:
    numero=int(input("ingrese numero a sumar: "))
    sumatot += numero
    contador -= 1  
print("la suma total es: ", sumatot)