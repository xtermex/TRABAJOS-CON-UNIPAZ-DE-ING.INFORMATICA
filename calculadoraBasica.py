# REALIZADO POR JESUS DAVID ESPITIA GAMARRA Y CARLOS EDUARDO CORREDOR RESTREPO
def sumar ():
  numA = float(input('\nIngrese el valor del número 1: '))
  numB = float(input('\nIngrese el valor del número 2: '))
  operacion = numA + numB
  print(f'\nEl resultado de la suma de {numA} + {numB} es : {operacion}\n')

def restar ():
  numA = float(input('\nIngrese el valor del número 1: '))
  numB = float(input('\nIngrese el valor del número 2: '))
  operacion = numA - numB
  print(f'\nEl resultado de la resta de {numA} - {numB} es : {operacion}\n')

def multiplicar ():
  numA = float(input('\nIngrese el valor del número 1: '))
  numB = float(input('\nIngrese el valor del número 2: '))
  operacion = numA * numB
  print(f'\nEl resultado de la multiplicación de {numA} - {numB} es : {operacion}\n')
        
def dividir ():
  numA = float(input('\nIngrese el valor del número 1: '))
  numB = float(input('\nIngrese el valor del número 2: '))
  operacion = numA / numB
  print(f'\nEl resultado de la division de {numA} - {numB} es : {operacion}\n')

def back():
  backmenu =input('¿Desea realizar otra operación? (S/N)')
  backmenu = backmenu.upper()  
  if backmenu == 'S':
    return True
  else:
    print('\nGracias por usar esta calculadora.\n')
    return False

menu = True
while menu == True: 
  print('1) Sumar  \n2)Restar  \n3) Dividir  \n4) Multiplicar  \n5) Salir')
  choose = int(input('Ingrese una opción (1-5): '))

  if choose == 1:
    sumar()
    menu = back()

  elif choose == 2:
    restar()
    menu = back()

  elif choose == 3:
    dividir()
    menu = back()

  elif choose == 4:
    multiplicar()
    menu = back() 

  elif choose == 5:
    print('Gracias por usar esta calculadora.')
    break

  else: print('\n Opción invalida, intentalo nuevamente. \n')


  
