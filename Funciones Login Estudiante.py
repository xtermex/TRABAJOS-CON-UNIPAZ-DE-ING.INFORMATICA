usuarios_registrados = {
    "barcelona": "12345",
    "realmadrid": "12345"
}

equipos_champions_2025 = [
    "Real Madrid",
    "FC Barcelona",
    "Bayern Múnich",
    "Paris Saint-Germain",
    "Manchester City",
    "Liverpool",
    "Atlético Madrid",
    "Borussia Dortmund",
    "Villareal",
    "Frankfurt",
    "Club Brujas",
    "Sporting Lisboa",
    "Arsenal",
    "Inter",
    "Tottenham",
    "Juventus",
    "Leverkusen",
    "Benfica",
    "Marsella",
    "Newcastle",
    "Chelsea",
    "PSV",
    "Ajax",
    "Napoli",
    "Mónaco",
    "Galatasaray",
    "Atalanta"
]

def mostrar_equipos():
    print("Equipos Participantes De La Temporada Actual")
    for equipo in equipos_champions_2025:
        print(f" - {equipo}")

def mostrar_datos_historicos():
    datos_historicos = ("Fundada Desde 1955", "Formato De La Competencia Desde 2024")
    print("UEFA Champions League")
    print(datos_historicos)

def iniciar_sesion():
    print("Iniciar Sesión")
    usuario = input("Ingrese Su Usuario: ")
    clave = input("Ingrese Su Contraseña: ")
    if usuario in usuarios_registrados and usuarios_registrados[usuario] == clave:
        print(f"¡Bienvenido,{usuario}!")
        return True
    else:
        print("Error, Usuario o Contraseña Incorrectos.")
        return False

def registrar_usuario():
    print("Registro De Nuevo Usuario")
    nuevo_usuario = input("Ingrese Un Usuario Nuevo: ")
    if nuevo_usuario in usuarios_registrados:
        print("Error, El Nombre De Usuario Ya Existe.")
    else:
        nueva_clave = input("Ingrese Una Contraseña: ")
        usuarios_registrados[nuevo_usuario] = nueva_clave
        print("¡Registro Exitoso!")
    return

def mostrar_menu_principal():
    while True:
        print("Menú Principal")
        print("1. Iniciar Sesión")
        print("2. Registrarse")
        print("3. Salir")
        opcion = input("Seleccione Una Opción: ")
        if opcion == "1":
            if iniciar_sesion():
                mostrar_menu_sesion_iniciada()
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            print("Hasta Pronto.")
            break
        else:
            print("Opción No Válida. Intente De Nuevo.")
    
def mostrar_menu_sesion_iniciada():
    while True:
        print("Menú De Usuario")
        print("1. Ver Equipos De La Champions")
        print("2. Ver Datos Históricos")
        print("3. Cerrar Sesión")
        opcion = input("Seleccione Una Opción: ")
        if opcion == "1":
            mostrar_equipos()
        elif opcion == "2":
            mostrar_datos_historicos()
        elif opcion == "3":
            print("Se Ha Cerrado Sesión.")
            break
        else:
            print("Opción No Válida. Intente De Nuevo.")
mostrar_menu_principal()            