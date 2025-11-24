# REALIZADO POR JESUS DAVID ESPITIA GAMARRA Y CARLOS EDUARDO CORREDOR RESTREPO
def celciusConvert (temp, convert):
  if convert == 1:
    print(f'La conversion de Celcius a Celcius es: {temp}°C')
  elif convert == 2:
    temp = (temp * (9/5)+ 32)
    print(f'La conversion de Celcius a Fahrenheit es: {temp}°F')
  elif convert == 3:
    temp += 273.15
    print(f'La conversion de Celcius a Kelvin es: {temp}K')

def fahreinheitConvert(temp, convert):
  if convert ==1:
    temp = ((temp - 32) * (5/9))
    print(f'La conversion de Fahreinheit a Celcius es: {temp}°C')
  elif convert == 2:
    print(f'La conversión de Fahreinheit a Fahreinhet es: {temp}°F')
  elif convert == 3:
    temp = ((temp - 32) * (5/9)) + 273.15
    print(f'La conversión de Fahreinheit a Kelvin es: {temp}K')

def kelvinConvert(temp, convert):
  if convert == 1:
    temp = temp - 273.15
    print(f'La conversión de Kelvin a Celcius es: {temp}°C')
  elif convert == 2:
    temp = (( temp - 273.15) *(9/5) + 32)
    print(f'La conversión de Kelvin a Fahreinheit es: {temp}°F')
  elif convert == 3:
    print(f'La conversión de Kelvin a Kelvin es: {temp}K')

def back():
  backmenu =input('¿Desea realizar otra conversión? (S/N)')
  backmenu = backmenu.upper()  
  if backmenu == 'S':
    return True
  else:
    print('\nGracias por usar este conversor de temperatura.\n')
    return False

menu = True
while menu ==True:
  print("Ingrese que tipo de temperatura vas a ingresar:\n1) Celcius\n2) Fahreinheit\n3) Kelvin\n Si no deseas ninguna conversion oprime (4)")
  choose = int(input('Opción a elegir: '))

  if choose == 1:
    temp = float(input('Ingrese el valor de la temperatura: '))
    convert = int(input('Ingrese a que tipo de temperatura desea convertir:\n1) Celcius\n2) Fahreinheit\n3) Kelvin\n) '))
    celciusConvert(temp, convert)
    menu = back()

  elif choose == 2:
    temp = float(input('Ingrese el valor de la temperatura: '))
    convert = int(input('Ingrese a que tipo de temperatura desea convertir:\n1) Celcius\n2) Fahreinheit\n3) Kelvin\n) '))
    fahreinheitConvert(temp, convert)
    menu = back()
  
  elif choose == 3:
    temp = float(input('Ingrese el valor de la temperatura: '))
    convert = int(input('Ingrese a que tipo de temperatura desea convertir:\n1) Celcius\n2) Fahreinheit\n3) Kelvin\n) '))
    kelvinConvert(temp, convert)
    menu = back()
  
  elif choose == 4:
    print('Gracias por usar este conversor de temperatura.')
    menu == False
    break
  
  else: 
    print('Opción invalida, intenta nuevamente.')




