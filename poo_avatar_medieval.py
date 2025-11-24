class avatar_medieval:

    def __init__(self, nombre, genero, raza, oficio, estatura, peso, habilidades, edad, vidas, resistencia, color_pelo, color_ojos, equipo_especial, poder_de_equipo, tipo_de_arma, daño, nivel_del_arma):
        self.nombre = nombre
        self.genero = genero
        self.raza = raza
        self.oficio = oficio
        self.estatura = estatura
        self.peso = peso
        self.habilidades = habilidades
        self.edad = edad
        self.vidas = vidas
        self.resistencia= resistencia
        self.color_pelo = color_pelo
        self.color_ojos = color_ojos
        self.equipo_especial = equipo_especial
        self.poder_de_equipo = poder_de_equipo
        self.tipo_de_arma = tipo_de_arma
        self.daño = daño
        self.nivel_del_arma= nivel_del_arma
     
    def hablar(self):
       print(f"{self.nombre}: ¡hola! soy un {self.raza} del mundo de zelda; y soy un {self.oficio} y mi rango es HEROE DEL TIEMPO")
    
    def usar_arma(self):
        print(f"{self.nombre} saca su {self.tipo_de_arma} y se prepara para luchar contra Ganon.")

avatar1 = avatar_medieval("XTERMEX", "MASCULINO", "ELFO HYLIANO", "GUERRERO", "1.70 CM", "70 KG", "100.000 PODER", "18", "3 VIDAS", "100.000 RESISTENCIA", "RUBIO", "AZULES", "TUNICA,GORRO VERDES Y ESCUDO MAGICO", "100.000 PUNTOS", "ESPADA MAESTRA Z", "100.000 PUNTOS", "DIVINO")

print(f"Nombre del avatar1 es: {avatar1.nombre}")
print(f"Soy de genero: {avatar1.genero}")
print(f"Mi raza es: {avatar1.raza}")
print(f"Mi oficio es: {avatar1.oficio}")
print(f"La estatura de {avatar1.nombre} es: {avatar1.estatura}")
print(f"El peso de {avatar1.nombre} es: {avatar1.peso}")
print(f"Mis habilidades son: {avatar1.habilidades}")
print(f"La edad de {avatar1.nombre} es: {avatar1.edad}")
print(f"Las vidas {avatar1.nombre} son: {avatar1.vidas}")
print(f"Mi resistencia es de: {avatar1.resistencia}")
print(f"El color de pelo de {avatar1.nombre} es: {avatar1.color_pelo}")
print(f"El color de ojos de {avatar1.nombre} es: {avatar1.color_ojos}")
print(f"Mi equipo de combate es: {avatar1.equipo_especial}")
print(f"El poder de mi equipo de combate es: {avatar1.poder_de_equipo}")
print(f"El tipo de arma que llevo conmigo es: {avatar1.tipo_de_arma}")
print(f"El daño de mi arma es: {avatar1.daño}")
print(f"El nivel de mi arma es: {avatar1.nivel_del_arma}")

avatar1.hablar()
avatar1.usar_arma()