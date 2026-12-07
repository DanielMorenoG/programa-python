DURACION_ALTA = 180
CLICS_ALTOS = 8
DURACION_BAJA = 60
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Medio' o 'Bajo' según duración y clics."""
   
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
   
    return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz e imprime ID y clasificación de cada sesión."""
    print("=" * 38)
    print("   INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 38)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 38)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<12}")

    print("=" * 38)


def main():
    sesiones = [
        [101, 200, 10],   #
        [102, 45, 12],    
        [103, 120, 5],    
        [104, 300, 2],    
        [105, 181, 9],    
        [106, 180, 8],    
        [107, 60, 3],     
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
