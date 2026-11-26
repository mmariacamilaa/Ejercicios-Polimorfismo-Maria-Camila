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

class CilindroHueco(Cilindro):
    def __init__(self, radio_externo, radio_interno, altura):
        super().__init__(radio_externo, altura)
        self.radio_interno = radio_interno

    def area(self):
        return (2 * math.pi * (self.radio ** 2 - self.radio_interno ** 2)
                + 2 * math.pi * self.radio * self.altura
                + 2 * math.pi * self.radio_interno * self.altura)

    def volumen(self):
        return math.pi * (
            self.radio ** 2 - self.radio_interno ** 2
        ) * self.altura

cilindro_hueco = CilindroHueco(5, 3, 10)

print("CILINDRO HUECO")
print("Area:", round(cilindro_hueco.area(), 2))
print("Volumen:", round(cilindro_hueco.volumen(), 2))