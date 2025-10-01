from clase_padre import figura 

class Rectangulo(Figura):
    def __init__(self):
        super().__init__(self.nombre, self.lado) #lado no se usa en rectangulo

    def area(self):
        return self.base
    


    #Ejemplo 1: 