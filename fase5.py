# ==========================================
# Solución al Problema 1: Evaluación del nivel de compromiso de clientes
# Fase 5 - Evaluación Final POA
# Nombre: Luis Fernando Ramirez Isaza
# Codigo: 1088023411
# Grupo: 213022_223
# ==========================================


# Módulo (función) para calcular la clasificación de compromiso 
def clasificar_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso basándose en la duración y los clics.
    Retorna "Alto", "Bajo" o "Medio" según las reglas de negocio.
    """
    # Clasificar como "Alto" (si Duración > 180s y Clics > 8) 
    if duracion > 180 and clics > 8:
        return "Alto"
    
    # Clasificar como "Bajo" (si Duración < 60s o Clics < 3) 
    elif duracion < 60 or clics < 3:
        return "Bajo"
    
    # Clasificar como "Medio" en todos los demás casos 
    else:
        return "Medio"

def main():
    # Datos Iniciales: Matriz con 5 filas de datos [cite: 109]
    # Formato: [ID Cliente, Duración (segundos), Eventos Clics] [cite: 106]
    matriz_sesiones = [
        [1001, 200, 10],  # Cumple >180s y >8 clics -> Alto
        [1002, 45, 5],    # Cumple <60s -> Bajo
        [1003, 150, 6],   # No cumple ni Alto ni Bajo -> Medio
        [1004, 190, 2],   # Cumple <3 clics -> Bajo
        [1005, 240, 15]   # Cumple >180s y >8 clics -> Alto
    ]

    print("-" * 50)
    print("   INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
    print("-" * 50)

    # Recorrer la matriz para generar el informe 
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado a la función para obtener la clasificación
        nivel_compromiso = clasificar_compromiso(duracion, clics)
        
        # Salida: Generar informe listando ID y clasificación 
        print(f"ID Cliente: {id_cliente} | Clasificación: {nivel_compromiso}")
        
    print("-" * 50)

# Ejecución del programa
if __name__ == "__main__":
    main()
