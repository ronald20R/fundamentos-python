


class Animal:
    #constructor
    def __init__(self, nombre, edad, raza):
        self.nombre = nombre
        self.edad = edad
        self.raza= raza
    #metodos
    def MostrarAnimal (self):
        return  print(f"Nombre:{self.nombre}Edad:{self.edad}Raza:{self.raza}")

#instancia del objeto
Perro = Animal (nombre="guffy",edad="2",raza="Pastor Aleman")
Perro2 =Animal(nombre="coco",edad='5',raza="chihuahua")

print(Perro.MostrarAnimal())
print(Perro2.MostrarAnimal())







