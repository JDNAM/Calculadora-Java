# Polimorfismo
# Comportamiento de los métodos y su variedad

# Clase Padre
class Minecraft:
    def ejecutar_juego(self):
        print("Ejecutando Minecraft...")

    def terminar_juego(self):
        print("Terminando Minecraft...")


# Clase Hija
class Cubo:
    def __init__(self, tipo, inventario):
        self.tipo = tipo
        self.inventario = inventario

    def sumar_cubo(self):
        self.inventario += 1
        print(f"Sumaste un cubo de tipo: {self.tipo}. Inventario actual: {self.inventario}")

    def usar_cubo(self):
        if self.inventario > 0:
            self.inventario -= 1
            print(f"Usaste un cubo de {self.tipo}. Inventario restante: {self.inventario}")
        else:
            print(f"No tienes {self.tipo} en el inventario :c")


# Clase Usuario (hereda de Minecraft para la demostración)
class Usuario(Minecraft):
    def __init__(self, username):
        self.username = username
        self.inventario = []

    def who_am_I(self):
        print(f"Aquí {self.username}... el que se roba todos los cubos XD")

    def checar_inventario(self):
        if self.inventario:
            print("Mi inventario es:")
            for cubo in self.inventario:
                print(f"- {cubo.tipo}: {cubo.inventario}")
        else:
            print("Inventario vacío... hora de llorar T_T")


# Objetos instanciados (15 cubos mínimo dijo el profe)
cubo_tierra = Cubo("Tierra", 1)
cubo_piedra = Cubo("Piedra", 1)
cubo_madera = Cubo("Madera", 1)
cubo_diamante = Cubo("Diamante", 1)
cubo_carbon = Cubo("Carbón", 1)
cubo_lava = Cubo("Lava muahahahaha >:D", 1)
cubo_agua = Cubo("Agua para ahogarme en la existencia :'D", 1)
cubo_fuego = Cubo("Fuego (para chamuscar jajaja)", 1)
cubo_cristal = Cubo("Cristal", 1)
cubo_oro = Cubo("Oro cosa que no tengo soy pobre LOL", 1)
cubo_hierro = Cubo("Hierro", 1)
cubo_redstone = Cubo("Redstone", 1)
cubo_obsidiana = Cubo("Obsidiana", 1)
cubo_arena = Cubo("Arena", 1)
cubo_hierba = Cubo("Hierba", 1)

# Finjiendo que hago mi usuario aunque tengo años sin jugar tristeza de la vida
player = Usuario("Joce")
player.who_am_I()
player.ejecutar_juego()

# La cosita de parentesis para los cubos creo que era sumar y algo asi pero ahi esta
cubos = [cubo_tierra, cubo_piedra, cubo_madera, cubo_diamante, cubo_carbon,
         cubo_lava, cubo_agua, cubo_fuego, cubo_cristal, cubo_oro,
         cubo_hierro, cubo_redstone, cubo_obsidiana, cubo_arena, cubo_hierba]

for cubo in cubos:
    cubo.sumar_cubo()
    cubo.usar_cubo()
    print("-----")

player.checar_inventario()
player.terminar_juego()


# Objeto instanciado                Esto de aca que quedo de la clase
""" soil_cube = Cubo("Tierra", 1)
stone_cube = Cubo("Piedra", 1)
wood_cube = Cubo("Madera", 1)
diamond_cube = Cubo("Diamante", 1)
coal_cube = Cubo("Carbon", 1)

soil_cube.sumar_cubo()
soil_cube.sumar_cubo()
soil_cube.sumar_cubo()
soil_cube.sumar_cubo()

soil_cube.usar_cubo() """