# ==========================================
# PROGRAMA: GESTION DE MASCOTAS
# ENFOQUE: PROGRAMACION ORIENTADA A OBJETOS
# Estudiante: TAYRON JAVIER PARRAGA ZAMBRANO
# Carrera: Tecnologia de la Informacion
# ==========================================

# Creacion de la clase Mascota
class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        # Atributos de la mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("\n========== DATOS DE LA MASCOTA ==========")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")
        print("=========================================")

    # Metodo para representar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "hace: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "hace: ¡Miau miau!")
        else:
            print(self.nombre, "emite un sonido.")
