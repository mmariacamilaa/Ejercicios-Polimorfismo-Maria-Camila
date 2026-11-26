import math
class Figura:
    def Area(self):
        pass

    def Perimetro(self):
        pass

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def Area(self):
        return math.pi * self.radio ** 2

    def Perimetro(self):
        return 2 * math.pi * self.radio

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def Area(self):
        return self.lado ** 2

    def Perimetro(self):
        return 4 * self.lado

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def Area(self):
        return self.base * self.altura

    def Perimetro(self):
        return 2 * (self.base + self.altura)

circulo = Circulo(5)
cuadrado = Cuadrado(4)
rectangulo = Rectangulo(6, 3)

print("CIRCULO")
print("Area:", round(circulo.Area(), 2))
print("Perimetro:", round(circulo.Perimetro(), 2))

print("\nCUADRADO")
print("Area:", cuadrado.Area())
print("Perimetro:", cuadrado.Perimetro())

print("\nRECTANGULO")
print("Area:", rectangulo.Area())
print("Perimetro:", rectangulo.Perimetro())
