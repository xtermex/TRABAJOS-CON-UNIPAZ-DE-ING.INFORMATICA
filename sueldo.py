sueldo = float(input("ingrese el sueldo del empleado"))
if(sueldo<1000):
    aum = (sueldo*0.15)
    sueldoaum = (sueldo+aum)
    print("el sueldo aumentado es",sueldoaum)
print("el sueldo no tiene aumento",sueldo)