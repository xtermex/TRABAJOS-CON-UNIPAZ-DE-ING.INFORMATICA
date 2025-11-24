zona = input("ingrese zona (A/B): ").upper()
peso = float(input("ingrese peso(Kg): "))
tarifa = 0

if peso > 10:
    if zona == "A":
        tarifa = 12
    elif zona == "B":
        tarifa = 15
    else:
        print("error de eleccion")
elif peso <= 10:
    if zona == "A":
        tarifa = 5
    elif zona == "B":
        tarifa = 7
    else:
        print("error de eleccion")
        
print(f"la tarifa es: {tarifa:.2f}")