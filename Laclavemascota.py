import random


class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50  # entero entre 0 y 100
        self.hambre = 50   # entero entre 0 y 100

    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau guau!")

    def maullar(self):
        print(f"{self.nombre} dice: ¡Miau miau!")

    def dormir(self):
        print(f"{self.nombre} está durmiendo... Zzz Zzz")

    def comer(self):
        cantidad = random.randint(10, 25)
        self.hambre -= cantidad
        if self.hambre < 0:
            self.hambre = 0
        print(f"{self.nombre} ha comido y su hambre ha bajado {cantidad} puntos.")
        self.ladrar()

    def jugar(self):
        if self.energia >= 20:
            self.energia -= 20
            self.hambre += 15
            if self.hambre > 100:
                self.hambre = 100
            print(f"{self.nombre} ha jugado: -20 de energía y +15 de hambre.")
            self.maullar()
        else:
            print(f"{self.nombre} está muy cansada para jugar.")
            self.dormir()

    def estado(self):
        print(f"Nombre: {self.nombre}")
        print(f"Energía: {self.energia}")
        print(f"Hambre: {self.hambre}")


# Programa principal
nombre = input("¿Cómo se llama tu mascota? ")
mi_mascota = Mascota(nombre)

while True:
    print("\n--- MENÚ ---")
    print("1. Comer")
    print("2. Jugar")
    print("3. Ver estado")
    print("4. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        mi_mascota.comer()
    elif opcion == "2":
        mi_mascota.jugar()
    elif opcion == "3":
        mi_mascota.estado()
    elif opcion == "4":
        print("¡Hasta pronto!")
        break
    else:
        print("Opción no válida, inténtalo de nuevo.")