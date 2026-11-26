class Animal:
    def respirar(self):
        print("El animal respira.")

class Vertebrado(Animal):
    def tener_huesos(self):
        print("Tiene columna vertebral y huesos.")

class Mamifero(Vertebrado):
    def amamantar(self):
        print("Alimenta a sus crias con leche.")

class Canino(Mamifero):
    def ladrar(self):
        print("Pertenece a la familia de los caninos.")

class Perro(Canino):
    def nombre(self):
        print("Es un perro llamado Luna.")

mi_perro = Perro()

mi_perro.respirar()
mi_perro.tener_huesos()
mi_perro.amamantar()
mi_perro.ladrar()
mi_perro.nombre()
