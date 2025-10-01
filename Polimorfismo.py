# Polimorfismo

# Comportamiento de los metodos y su variedad

# Clase Padre
class Minecraft:
    def ejecutar_Juego():
        print("Ejecutando Minecraft...")

        def terminar_juego():
            print("Terminando Minecraft")

# Clase Hija
class Cubo():
    def __init__(self, tipo, inventario):
        self.tipo = tipo
        self.inventario = inventario

    def sumar_cubo(self):
        print(f"sumando un cubo de tipo:{self.tipo} y se desconto de tu inventario {self.inventario}")

    def usar__cubo(self):
        print(f"Usaste cubo {self.tipo} ")

# Objeto instanciado
soil_cube = Cubo("Tierra", 1)
stone_cube = Cubo("Piedra", 1)
wood_cube = Cubo("Madera", 1)
diamond_cube = Cubo("Diamante", 1)
coal_cube = Cubo("Carbon", 1)

soil_cube.sumar_cubo()
soil_cube.sumar_cubo()
soil_cube.sumar_cubo()
soil_cube.sumar_cubo()

soil_cube.usar_cubo()