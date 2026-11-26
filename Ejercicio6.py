import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def circunferencia(self):
        return 2 * math.pi * self.radio

class Cilindro(Circulo):
    def __init__(self, radio, altura):
        super().__init__(radio)
        self.altura = altura

    def area(self):
        return 2 * math.pi * self.radio * self.altura + \
               2 * math.pi * self.radio ** 2

    def volumen(self):
        return math.pi * self.radio ** 2 * self.altura

circulo = Circulo(5)
cilindro = Cilindro(5, 10)

print("CIRCULO")
print("Circunferencia:", round(circulo.circunferencia(), 2))
print("Area:", round(circulo.area(), 2))

print("\n CILINDRO")
print("Area:", round(cilindro.area(), 2))
print("Volumen:", round(cilindro.volumen(), 2))
