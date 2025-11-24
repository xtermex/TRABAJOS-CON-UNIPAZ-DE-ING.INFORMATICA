class avatar:
    def __init__(self, nombre, edad, genero, altura, peso, fecha_nacimiento, lugar_nacimiento, ocupacion, lugar_ocupacion):
      self.nombre = nombre
      self.edad = edad
      self.genero = genero
      self.altura = altura
      self.peso = peso
      self.fecha_nacimiento = fecha_nacimiento
      self.lugar_nacimiento = lugar_nacimiento
      self.ocupacion = ocupacion
      self.lugar_ocupacion = lugar_ocupacion

    def hablar(self):
       print(f"{self.nombre} dice: hola! estos son mis datos {self.nombre},{self.edad},{self.genero},{self.altura},{self.peso},{self.fecha_nacimiento},{self.lugar_nacimiento},{self.ocupacion},{self.lugar_ocupacion}")

avatar1 = avatar("JESUS DAVID ESPITIA GAMARRA","26","MASCULINO","1.65 CM","70 KG","29/09/1999","BARRANCABERMEJA","ESTUDIANTE","UNIPAZ")

print(f"mis datos de mi avatar1 son: {avatar1.nombre},{avatar1.edad},{avatar1.genero},{avatar1.altura},{avatar1.peso},{avatar1.fecha_nacimiento},{avatar1.lugar_nacimiento},{avatar1.ocupacion},{avatar1.lugar_ocupacion}")

avatar1.hablar()
