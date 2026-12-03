# Clase

class SistemaBasadoEnReglas:
    def __init__(self):
        self.reglas = []
        self.hechos = {}

    def agregar_regla(self, condicion, accion):
        """Agrega una regla al sistema."""
        self.reglas.append((condicion, accion))

    def establecer_hecho(self, clave, valor):
        """Establece o actualiza un hecho en la base de conocimiento."""
        self.hechos[clave] = valor

    def ejecutar(self):
        """MOTOR DE INFERENCIA: Ejecuta las reglas del sistema."""
        for condicion, accion in self.reglas:
            if condicion(self.hechos):
                accion(self.hechos)

# Reglas

def regla_libro_terror(hechos):
    return(
        hechos.get("formato") == "libro"
        and hechos.get("genero") == "terror"
        and hechos.get("edad", 0) >= 16
    )

def regla_libro_ciencia_ficciojn(hechos):
    return(
        hechos.get("formato") == "libro"
        and hechos.get("genero") == "ciencia_ficcion"
        and hechos.get("duracion_preferida") == "largo"
    )

def regla_libro_drama(hechos):
    return(
        hechos.get("formato") == "libro"
        and hechos.get("genero") == "drama"
    )

# Acciones

def accion_libro_terror(hechos):
    print("Recomendación: El resplandor")

def accion_libro_ciencia_ficcion_larga(hechos):
    print("Recomendación: Dune")

def accion_libro_drama(hechos):
    print("Recomendación: Cien años de soledad")

# Sistema

sistema_libros = SistemaBasadoEnReglas()

# Agregar 3 reglas

sistema_libros.agregar_regla(regla_libro_terror,accion_libro_terror)
sistema_libros.agregar_regla(regla_libro_ciencia_ficciojn,accion_libro_ciencia_ficcion_larga)
sistema_libros.agregar_regla(regla_libro_drama,accion_libro_drama)

# Hechos de entrada

sistema_libros.establecer_hecho("formato","libro")
sistema_libros.establecer_hecho("genero","terror")
sistema_libros.establecer_hecho("edad",27)
sistema_libros.establecer_hecho("duracion_preferida","largo")
sistema_libros.ejecutar()
sistema_libros.establecer_hecho("genero","ciencia_ficcion")
sistema_libros.ejecutar()
