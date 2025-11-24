usuarios_registrados = {
    "barcelona":"12345",
    "realmadrid":"12345" 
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

print("Por favor, inicie sesión.")   
usuario = input("Ingrese su usuario: ")
clave = input("Ingrese su contraseña: ")

if usuario in usuarios_registrados and usuarios_registrados[usuario]==clave:
   print ("¡Bienvenido!", usuario)
   print ("lista de equipos participantes de la temporada actual:") 
   equipo = equipos_champions_2025
   print(" - ", equipo)

   datos_historicos = ("Fundada desde 1955", "Formato de la competencia desde 2024")
   print("UEFA Champions League:", datos_historicos)

else:
   print("Error: Contraseña incorrecta., intente de nuevo.")
   print("Error: El nombre de usuario no se encuentra registrado.")

print("hasta pronto")