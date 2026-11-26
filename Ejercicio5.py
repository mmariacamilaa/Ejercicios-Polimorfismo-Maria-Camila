import math

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distancia(self, otro):
        distancia = math.sqrt(
            (otro.x - self.x) ** 2 +
            (otro.y - self.y) ** 2
        )
        return distancia

class Circulo(Punto):
    def __init__(self, x, y, radio):
        super().__init__(x, y)
        self.radio = radio

    def mostrar(self):
        print("Centro del circulo:", self.x, self.y)
        print("Radio:", self.radio)

    def calcular_area(self):
        return math.pi * self.radio ** 2

punto1 = Punto(2, 3)
punto2 = Punto(5, 7)

resultado = punto1.distancia(punto2)

print("DISTANCIA ENTRE DOS PUNTOS")
print("La distancia es:", resultado)

circulo = Circulo(4, 5, 3)

print("\n DATOS DEL CIRCULO")
circulo.mostrar()

print("Area del circulo:", round(circulo.calcular_area(), 2))
