# ==========================================
# PROGRAMA: GESTION DE MASCOTAS
# ARCHIVO PRINCIPAL
# Estudiante: TAYRON JAVIER PARRAGA ZAMBRANO
# Carrera: Tecnologia de la Informacion
# ==========================================

# Importar la clase Mascota
from mascota import Mascota


# Funcion principal
def main():

    print("SISTEMA DE GESTION DE MASCOTAS")
    print("--------------------------------")

    # Solicitar datos de la primera mascota
    print("\nREGISTRO DE LA PRIMERA MASCOTA")
    nombre1 = input("Ingrese el nombre: ")
    especie1 = input("Ingrese la especie: ")
    edad1 = int(input("Ingrese la edad: "))

    # Crear el primer objeto
    mascota1 = Mascota(nombre1, especie1, edad1)

    # Solicitar datos de la segunda mascota
    print("\nREGISTRO DE LA SEGUNDA MASCOTA")
    nombre2 = input("Ingrese el nombre: ")
    especie2 = input("Ingrese la especie: ")
    edad2 = int(input("Ingrese la edad: "))

    # Crear el segundo objeto
    mascota2 = Mascota(nombre2, especie2, edad2)

    # Mostrar informacion de los objetos
    print("\n===== INFORMACION REGISTRADA =====")

    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Ejecutar el programa
if __name__ == "__main__":
    main()
