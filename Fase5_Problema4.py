"""
Problema 4: Videoteca digital
Curso: Fundamentos de Programación - Código 213022
Fase 5 - Evaluación Final POA
"""

# ==========================================================
# DATOS INICIALES
# ==========================================================
# Matriz con 7 títulos
# Formato: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Interestelar", 2014, 8.6, "Ciencia Ficción"],
    ["Parásitos", 2019, 8.5, "Thriller"],
    ["El Caballero Oscuro", 2008, 9.0, "Acción"],
    ["Dune", 2021, 8.0, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.4, "Drama"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"]
]

# Valores umbral (pueden modificarse)
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2010


# ==========================================================
# FUNCIÓN
# ==========================================================
def contar_titulos(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos cumplen simultáneamente:
    - Calificación >= umbral_calificacion
    - Año de lanzamiento >= anio_limite
    """
    contador = 0
    for titulo in catalogo:
        calificacion = titulo[2]
        anio = titulo[1]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
    return contador


# ==========================================================
# PROGRAMA PRINCIPAL
# ==========================================================
def main():
    print("=" * 60)
    print("VIDEOTECA DIGITAL - ANÁLISIS DE POPULARIDAD Y ACTUALIDAD")
    print("=" * 60)
    print("\nCriterios de búsqueda:")
    print(f"  - Calificación mayor o igual a: {UMBRAL_CALIFICACION}")
    print(f"  - Año de lanzamiento mayor o igual a: {ANIO_LIMITE}")
    print("-" * 60)

    # Mostrar catálogo completo
    print("\nCATÁLOGO COMPLETO:")
    print(f"{'Título':<30} {'Año':<8} {'Calificación':<15} {'Género'}")
    print("-" * 60)
    for titulo in catalogo:
        print(f"{titulo[0]:<30} {titulo[1]:<8} {titulo[2]:<15} {titulo[3]}")

    # Contar títulos que cumplen los criterios
    total = contar_titulos(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

    print("\n" + "=" * 60)
    print(f"RESULTADO: {total} título(s) cumplen con ambos criterios.")
    print("=" * 60)


if __name__ == "__main__":
    main()