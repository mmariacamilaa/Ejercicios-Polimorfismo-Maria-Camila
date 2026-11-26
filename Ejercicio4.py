class Cuadrilatero:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def CalculaArea(self):
        return self.base * self.altura

class Cuadrado(Cuadrilatero):
    def __init__(self, lado):
        super().__init__(lado, lado)

    def CalculaArea(self):
        return self.base * self.altura

class Rectangulo(Cuadrilatero):
    def CalculaArea(self):
        return self.base * self.altura

class Trapecio(Cuadrilatero):
    def __init__(self, base, base_menor, altura):
        super().__init__(base, altura)
        self.base_menor = base_menor

    def CalculaArea(self):
        return ((self.base + self.base_menor) * self.altura) / 2

cuadrado = Cuadrado(5)
rectangulo = Rectangulo(8, 4)
trapecio = Trapecio(10, 6, 5)

figuras = [cuadrado, rectangulo, trapecio]

for figura in figuras:
    print("Area:", figura.CalculaArea())
