# JESUS DAVID ESPITIA GAMARRA - CARLOS EDUARDO CORREDOR RESTREPO 
class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.velocidad_actual = 0

    def acelerar(self, cantidad):
        self.velocidad_actual += cantidad
        print(f"-> {self.marca} {self.modelo} Aceleró. Vel: {self.velocidad_actual} km/h")

    def frenar(self, cantidad):
        self.velocidad_actual -= cantidad
        if self.velocidad_actual < 0:
            self.velocidad_actual = 0
        print(f"-> {self.marca} {self.modelo} Frenó. Vel: {self.velocidad_actual} km/h")

    def mostrar_info(self):
        print(f"DATOS DEL VEHICULO: {self.marca} {self.modelo} ({self.año})")

class Carro(Vehiculo):
    def __init__(self, marca, modelo, año, num_puertas):
        super().__init__(marca, modelo, año)
        self.num_puertas = num_puertas

    def mostrar_info(self):
        print(f"[CARRO] {self.marca} {self.modelo} ({self.año}) | Puertas: {self.num_puertas} | Vel: {self.velocidad_actual} km/h")

class Moto(Vehiculo):
    def __init__(self, marca, modelo, año, cilindraje):
        super().__init__(marca, modelo, año)
        self.cilindraje = cilindraje

    def mostrar_info(self):
        print(f"[MOTO] {self.marca} {self.modelo} ({self.año}) | Cilindraje: {self.cilindraje} cc | Vel: {self.velocidad_actual} km/h")

class Bicicleta(Vehiculo):
    def __init__(self, marca, modelo, año, tipo):
        super().__init__(marca, modelo, año)
        self.tipo = tipo

    def mostrar_info(self):
        print(f"[BICICLETA] {self.marca} {self.modelo} ({self.año}) | Tipo: {self.tipo} | Vel: {self.velocidad_actual} km/h")

if __name__ == "__main__":
    print("--- INICIANDO SISTEMA DE CIUDAD INTELIGENTE ---\n")

    carro1 = Carro("TOYOTA", "COROLLA", 2022, 5)
    carro2 = Carro("FORD", "MUSTANG", 2023, 3)
    
    moto1 = Moto("YAMAHA", "MT-09", 2021, 890)
    moto2 = Moto("DUCATI", "MONSTER", 2024, 937)
    
    bici1 = Bicicleta("GW", "GT", 2023, "MONTAÑA")
    bici2 = Bicicleta("SHIMANO", "URBAN", 2024, "URBANA")
    
    vehiculo_ciudad = [carro1, carro2, moto1, moto2, bici1, bici2]

    print("--- Simulando Tráfico ---")
    carro1.acelerar(100)
    carro1.frenar(50)
    carro2.acelerar(150)
    carro2.frenar(75)
    moto1.acelerar(120)
    moto1.frenar(20)
    moto2.acelerar(180)
    moto2.frenar(80)
    bici1.acelerar(20)
    bici1.frenar(10)
    bici2.acelerar(10)
    bici2.frenar(5)

    print("\n")
    print("--- Reporte de Estado de la Flota ---")
    for vehiculo in vehiculo_ciudad:
        vehiculo.mostrar_info()