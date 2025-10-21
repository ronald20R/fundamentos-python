class Vehiculo:
    #constructor
    def __init__(self,marca,modelo,velocidad,anio):
        self.marca =marca
        self.modelo = modelo 
        self.velocidad = velocidad
        self.anio = anio

    #metodos o funcionalidades
    def darVelocidad(self,velocidad):
        self.velocidad += velocidad
    def reducirVelocidad(self,velocidad):
        self.velocidad -= velocidad

class Motocicleta(Vehiculo):
    def __init__(self,marca,modelo,velocidad,anio,motor):
        #actualizar todo los atributos de la clase base
        super().__init__(marca,modelo,velocidad,anio)
        #nuevo atributo
        self.motor = motor
    # hacer caballito
    def Wheelie(self):
        return "Haciendo el caballito..."
    
class AutoBus(Vehiculo):
    def __init__(self, marca, modelo, velocidad, anio,  asientos):
        super().__init__(marca, modelo, velocidad, anio, )
        self.asientos = asientos
    
    def cargarPasajeros(self, pasajeros):
        return f"pasajeros a bordo {pasajeros}"


motocicleta = Motocicleta("honda", 2025, 100, 2024, 200)
#print(motocicleta.marca)
#print(motocicleta.Wheelie())



autobus = AutoBus(marca="mitsubishi", modelo=2010, velocidad=100, anio=2011,asientos=6)
print(autobus.marca)
print(autobus.cargarPasajeros(60))

