class perro:
    def __init__(self, nombre, color, genero):
      self.nombre = nombre
      self.color = color
      self.genero = genero

    def ladrar(self):
       print(f"{self.nombre} dice: woof! soy de color {self.color}.")

perro1 = perro("coco","negro","macho")
perro2 = perro("goku","cafe","macho")
perro3 = perro("candy","blanco","hembra")

print(f"el nombre del perro1 es: {perro1.nombre}")
print(f"el color del perro2 es: {perro2.color}")
print(f"el genero del perro3 es: {perro3.genero}")

perro1.ladrar()
perro2.ladrar()
perro3.ladrar()