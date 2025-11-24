contador = input("desea iniciar el programa Y/N: ")
while contador == "Y":
    salr = float(input("indique el salario del trabajador: "))
    if salr>10.000:
        aument=(salr*1.15)
    else:
        aument=(salr*1.12)
    print("el salario es" ,aument)
    contador = input("desea clacular otro salario Y/N: ")
print("muchas gracias por usarme")