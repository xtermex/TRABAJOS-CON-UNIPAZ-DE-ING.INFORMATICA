N = 10
suma_pares = 0
i = 2
#cambiar el valor en i y ponerlo en par; por que antes estaba sumando en impares
while i < N:
    if i % 2 == 0:
        suma_pares += i
        i+= 2
print(f"la suma es: {N+suma_pares}")
