# ==========================================
# PROGRAMA: GESTION DE MASCOTAS
# ENFOQUE: PROGRAMACION TRADICIONAL
# Estudiante: TAYRON JAVIER PARRAGA ZAMBRANO
# Carrera: Tecnologia de la Informacion
# ==========================================

# Funcion para registrar los datos de la mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion registrada
def mostrar_informacion(nombre, especie, edad):
    print("\n========== DATOS DE LA MASCOTA ==========")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")
    print("=========================================")


# Funcion principal del programa
def main():
    print("SISTEMA DE GESTION DE MASCOTAS")
    print("--------------------------------")

    # Registrar los datos
    nombre, especie, edad = registrar_mascota()

    # Mostrar los datos
    mostrar_informacion(nombre, especie, edad)


# Ejecutar el programa
if __name__ == "__main__":
    main()
