# Realizar 1 ejemplo de Polimorfismo en Python con figuras geometricas

# Cirsculo, Cuadro, Triangulo

#Clase Padre
class FiguraGeometrica:
    def area(self):
        raise NotImplementedError("Este metodo debe ser implementado por las subclasses")
    
    def perimetro(self):
        raise NotImplementedError("Este metodo debe ser implementado por las subclases")

# Clase Hija
class CIrculo(FiguraGeometrica):
        def __init__(self, radio):
            self.radio = radio

        def area(self): 
            return 3.1416 * (self.radio ** 2)
        
        def perimetro(self):
            return 2 * 3.1416 * self.radio
            
class Cuadrado(FiguraGeometrica):
    def __init__(self,lado):
          self.lado = lado

    def area(self):
          return self.lado ** 2
    
    def perimetro(self):
            return 4 * self.lado
    
     
class Rectangulo(FiguraGeometrica):
    def __init__(self, base, altura):
          self.base = base
          self.altrua = altura

    def area(self):
        return (self.base * self.altura) / 2 
    
    def perimetro(self):
            return 4 * self.lado

