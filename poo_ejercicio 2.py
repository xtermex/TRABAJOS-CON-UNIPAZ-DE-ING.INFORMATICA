class empleado:
    def __init__(self, id, rol, nombre):
      self.id = id
      self.rol = rol
      self.nombre = nombre

class gerente(empleado):
    def __init__(self, id, rol, nombre, salario):
      super().__init__(id,rol,nombre)
      self.salario = salario    
    def hablar_gerente(self):
       print(f"{self.nombre} mi rol es {self.rol} mi salario es {self.salario}.")

class empleado_ordinario(empleado):
    def __init__(self, id, rol, nombre, salario, Htrabajo):
      super().__init__(id,rol,nombre)
      self.salario = salario
      self.Htrabajo = Htrabajo

    def hablar_e_o(self):
       print(f"{self.nombre} mi rol es {self.rol} mi salario es {self.salario}, trabaje {self.Htrabajo}.")
   
gerente1 = gerente("001","GERENTE","JESUS","3 SMLV")
empleado1 = empleado_ordinario("002","EMPLEADO","SARAY","2 SMLV","40 HORAS SEMANALES")

print(f"info: {gerente1.nombre},{gerente1.rol},{gerente1.salario}")
print(f"info: {empleado1.nombre},{empleado1.rol},{empleado1.salario},{empleado1.Htrabajo}")

gerente1.hablar_gerente()
empleado1.hablar_e_o()
