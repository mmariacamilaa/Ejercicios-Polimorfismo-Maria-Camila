class Deportes:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self):
        print("Deporte:", self.nombre)

class Futbol(Deportes):
    def jugar(self):
        print("Se juega con un balon y 11 jugadores por equipo.")

class Baloncesto(Deportes):
    def jugar(self):
        print("Se juega con un balon y 5 jugadores por equipo.")

class Volley_Ball(Deportes):
    def jugar(self):
        print("Se juega con un balon y 6 jugadores por equipo.")

futbol = Futbol("Futbol")
baloncesto = Baloncesto("Baloncesto")
volley = Volley_Ball("Volley Ball")

futbol.mostrar()
futbol.jugar()

print()

baloncesto.mostrar()
baloncesto.jugar()

print()

volley.mostrar()
volley.jugar()
