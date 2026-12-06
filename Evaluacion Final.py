#==============================================
# Nombre del estudiante: [Maria Vannesa Sanchez Cardona]
# Grupo:	[213022_195]
# Programa: [Ingenieria multimedia]
# Codigo fuente: autoria propia
# 
# Control y clasificacon de horas semanales por recurso
#==============================================


# Definimos constantes con datos que no cambian durante la ejecucion del programa.
# DIAS_SEMANA define las columnas del registro semanal.
DIAS_SEMANA = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]
# CANT_RECURSOS indica cuantos empleados o recursos se deben registrar.
CANT_RECURSOS = 4 
# LIM_HORAS establece el limite para considerar si un recurso hizo sobretiempo.
LIM_HORAS = 40

def pedir_nombre(numero_recurso):
    """Solicita y valida que el usuario ingrese un nombre no vacio."""
    # Se repite la solicitud hasta que el usuario ingrese un nombre no vacio.
    while True:
        nombre = input("Ingrese nombre de recurso - " + str(numero_recurso) + ": ")
        if nombre != "":
            return nombre
        print("ERROR!!: El nombre que no es valido")

def pedir_horas_dia(nombre, dia):
    """Solicita las horas trabajadas de un recurso en un dia y valida su rango."""
    # Solicita las horas de un dia y valida que sean numericas y validas.
    while True:
        try: 
            horas = float(input("Horas trabajadas por " + nombre + " el dia " + dia))
            # Una jornada laboral no puede tener un valor negativo ni superar 24 horas.
            if 0 <= horas <= 24:
                return horas
            else:
                print("ERRORRRRR!!! Ingrese un valor valido entre 0 y 24 horas")
        except ValueError: 
            print("ERROR!!!!: Debe Ingresar un valor numerico ej 8, 8.1")

def crear_matriz_recursos():
    """Solicita los datos de todos los recursos y los organiza en una matriz."""
    # Crea una matriz para almacenar los datos de cada recurso y sus horas trabajadas.
    matriz = []
    print("=" * 65) 
    print(" REGISTRO SEMANAL DE HORAS TRABAJADAS")
    print("=" * 65) 

# Recorre cada recurso y solicita su nombre
    for e in range(1, CANT_RECURSOS + 1):
        nombre = pedir_nombre(str(e))
        fila_recursos = [nombre]

        # Recorre cada dia de la semana y solicita las horas trabajadas por el recurso.
        for dia in DIAS_SEMANA:
            horas = pedir_horas_dia(nombre, dia)
            fila_recursos.append(horas)

        # Cada fila completa se almacena como un nuevo elemento de la matriz.
        matriz.append(fila_recursos)

    return matriz

def evaluar_jornada(fila_recurso): 
    """Suma las horas de una fila y determina si corresponde a sobretiempo."""
    # El acumulador inicia en cero y guarda la suma de todas las horas trabajadas.
    total_horas = 0

    # Se recorren los datos desde la posicion 1, ya que la posicion 0 es el nombre.
    for e in range(1, len(fila_recurso)):
        total_horas += fila_recurso[e]
    
    # Si el total supera el limite semanal, se clasifica como sobretiempo.
    if total_horas > LIM_HORAS:
        return "Sobretiempo"
    else:
        return "Horario Estandar"

def mostrar_matriz(matriz):
    """Muestra los recursos, sus horas diarias y su clasificacion en formato tabla."""
    # Se define el ancho de cada columna para mantener una tabla alineada.
    encabezados = ["Recurso"] + DIAS_SEMANA + ["Total", "Clasificacion"]
    anchos = [18] + ([12] * 5) + [10, 18]

    # La fila de encabezados muestra el nombre y las horas de cada dia.
    print("".join(encabezado.ljust(ancho) for encabezado, ancho in zip(encabezados, anchos)))
    print("-" * sum(anchos))

    # Cada fila representa un recurso y contiene sus horas semanales.
    for fila in matriz:
        # El primer elemento contiene el nombre; los elementos restantes son las horas.
        nombre = str(fila[0])
        horas = fila[1:]
        total_horas = sum(horas)
        clasificacion = evaluar_jornada(fila)

        # Se convierten las horas a texto para que todas las columnas esten alineadas.
        valores = [nombre] + [str(hora) for hora in horas] + [str(total_horas), clasificacion]
        print("".join(str(valor).ljust(ancho) for valor, ancho in zip(valores, anchos)))

matriz_recursos = crear_matriz_recursos()
mostrar_matriz(matriz_recursos) 