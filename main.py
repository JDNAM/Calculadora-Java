#4 pilares de la POO
"""Herencia 
Encapsulamiento 
Polimorfismo 
Abstracción """
#Encapsulamiento.- Proteger los datos y/o manipular privilegios 

#funciona a través de modificadores getters y setters

#Clase o molde 
class Alumno:
  #Atributos
    def _init_(self, nombre, codigo, promedioPrepa):
        self.__nombre = nombre #atributo privado
        self.__codigo = codigo 
        self.__promedioPrepa = promedioPrepa

#Metodos
    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre, isManager):
        if isManager == "2970865":
            self.__nombre = nombre
        else:
            return "No tienes permisos para cambiar el nombre"

#Objeto
"""Jocelyn = Alumno("Jocelyn Abarca", "217438824", 93.57)

print(Jocelyn.get_nombre())
Jocelyn.set_nombre("Rocío")
print(Jocelyn.get_nombre())"""

nombre = "Jose Nava"
codigo = "2970865"
promedioPrepa = 86.70

ProfeNava = Alumno(nombre, codigo, promedioPrepa)
print("objeto configurado: ", ProfeNava.get_nombre())

ProfeNava.set_nombre("Fidencio Gutierrez", "2170865")
print("Objeto modificado: ", ProfeNava.get_nombre())








#Class POKEMON
class Pokemon:
    def__init__(self, nombre, tipo, nivel, moviemiento):
        self.__nombre = nombre
        self.__tipo = tipo
        self.__nivel = nivel
        self.__movimiento = movimiento
    

    # Metodos 
    def saludar(self):7
        print(f"Soy pokemon tipo{self.__tipo} y me llamo {self.__nombre}")

    def atacar(self):
        print(f"{self.__nombre} ataca con {self.__movimiento}!")
