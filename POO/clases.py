# ejemplo de clase


class Persona():
    #datos (atributos)
    nombre = ""
    apellido = ""
    correo = ""
    contrasenia = ""
    telefono = ""
    #funcionalidad (metodos)


    def encriptarContrasenia (self):
        return "encriptando......"

    def verificarContrasenia (self):
        return "Desencriptando......"

    def guardarUsuario (self):
        pass

#instancia es la copia de la clase
persona1 = Persona()
persona1.nombre = "Ronald"
persona1.apellido = 'condori'

print(persona1.nombre + " " + persona1.apellido)
print(persona1.encriptarContrasenia())
persona2 = Persona ()
persona2.nombre = "Juan"
persona2.apellido = "Perez"


print(f"Nombre: {persona2.nombre} {persona2.apellido}")
#funcion suma
print("--------------------------------")
def suma(a,b):
    return a + b


print(suma(10,20))



#clase con constructor

class Usuario:
    def __init__(self,nombre, apellido, correo,contrasenia,telefono):
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.contrasenia = contrasenia
        self.telefono = telefono

    def mostrarUsuario(self):
        print(f"Nombre: {self.nombre} {self.apellido}")
        print(f"Correo: {self.correo}")
        print(f"Telefono: {self.telefono}")


print("---------------------------Instancias--------------------------------")

print("Usuario #1")
usuario1 = Usuario(nombre ="ronald",
                   apellido ="condori",
                   correo ="ronaldcondori@gmail.com",
                   contrasenia ="123456",
                   telefono ="1234567890")
#print(usuario1.nombre)
#print(usuario1.apellido)
print("Usuario #2")
Usuario2 =Usuario(nombre="david")
print(usuario1.mostrarUsuario())