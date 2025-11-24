class ejercito:
    def __init__(self, rango, id, nombre, peloton):
      self.rango = rango
      self.id = id
      self.nombre = nombre
      self.peloton = peloton

class soldado(ejercito):
    def __init__(self, rango, id, nombre, peloton, alias, tiempo_servicio_requerido):
       super().__init__(id,rango,nombre,peloton)
       self.alias = alias
       self.tiempo_servicio_requerido = tiempo_servicio_requerido

class cabo(ejercito):
    def __init__(self, rango, id, nombre, peloton, tiempo_servicio_prestado):
       super().__init__(id,rango,nombre,peloton)
       self.tiempo_servicio_prestado = tiempo_servicio_prestado

class sargento(ejercito):
    def __init__(self, rango, id, nombre, peloton, peloton_a_cargo):
       super().__init__(id,rango,nombre,peloton)
       self.peloton_a_cargo = peloton_a_cargo

class teniente(ejercito):
    def __init__(self, rango, id, nombre, peloton, num_oficiales_a_cargo):
       super().__init__(id,rango,nombre,peloton)
       self.num_oficiales_a_cargo = num_oficiales_a_cargo

class general(ejercito):
    def __init__(self, rango, id, nombre, peloton, num_batallon_a_cargo):
       super().__init__(id,rango,nombre,peloton)
       self.num_batallon_a_cargo = num_batallon_a_cargo

soldado1 = soldado("SOLDADO RAZO","001","JESUS","2","CHUCHO","1 AÑO")
cabo1 = cabo("CABO","002","DAVID","2","3 AÑOS")
sargento1 = sargento("SARGENTO","003","OSCAR","2","5")
teniente1 = teniente("TENIENTE","004","MATEO","2","150")
general1 = general("GENERAL","005","LUIS","2","BARRANCABERMEJA")

print(f"info: {soldado1.rango}, {soldado1.id}, {soldado1.nombre}, {soldado1.peloton}, {soldado1.alias}, {soldado1.tiempo_servicio_requerido}")
print(f"info: {cabo1.rango}, {cabo1.id}, {cabo1.nombre}, {cabo1.peloton}, {cabo1.tiempo_servicio_prestado}")
print(f"info: {sargento1.rango}, {sargento1.id}, {sargento1.nombre}, {sargento1.peloton}, {sargento1.peloton_a_cargo}")
print(f"info: {teniente1.rango}, {teniente1.id}, {teniente1.nombre}, {teniente1.peloton}, {teniente1.num_oficiales_a_cargo}")
print(f"info: {general1.rango}, {general1.id}, {general1.nombre}, {general1.peloton}, {general1.num_batallon_a_cargo}")
