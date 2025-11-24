class Vehiculo:
    def __init__(self, marca, modelo, color, tipo_combustible, año_fabricacion, num_puertas, kilometraje_actual, estado, propietario):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.tipo_combustible = tipo_combustible
        self.año_fabricacion = año_fabricacion
        self.num_puertas = num_puertas
        self.kilometraje_actual = kilometraje_actual
        self.estado = estado
        self.propietario = propietario

    def vehiculo(self):
        print(f"El vehículo dice: ¡Hola! Soy un {self.marca} {self.modelo}. Estos son mis datos: Marca: {self.marca}, Modelo: {self.modelo}, Color: {self.color}, Combustible: {self.tipo_combustible}, Año: {self.año_fabricacion}, Puertas: {self.num_puertas}, Kilometraje: {self.kilometraje_actual}, Estado: {self.estado}, Propietario: {self.propietario}.")

vehiculo1 = Vehiculo(
    "Chevrolet", 
    "Spark GT", 
    "Verde", 
    "Gasolina", 
    2025, 
    5, 
    1500, 
    "apagado", 
    "JESUS DAVID ESPITIA GAMARRA"
)

print(f"Los datos de mi vehiculo1 son: {vehiculo1.marca}, {vehiculo1.modelo}, {vehiculo1.color}, {vehiculo1.tipo_combustible}, {vehiculo1.año_fabricacion}, {vehiculo1.num_puertas}, {vehiculo1.kilometraje_actual}, {vehiculo1.estado}, {vehiculo1.propietario}")

vehiculo1.vehiculo()