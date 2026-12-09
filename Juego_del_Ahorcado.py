'''

1. Arquitectura General y Relaciones (¿Clases Padre o Hija?)
    No existe herencia (no hay clases padre ni clases hija): Ninguna clase hereda atributos o 
    métodos de otra (por ejemplo, Jugador no hereda de JuegoAhorcado). Las tres clases 
    (Jugador, DibujoAhorcado y JuegoAhorcado) son clases independientes (en Python, 
    técnicamente todas heredan de forma implícita de la clase base universal object).

    Relación por Composición y Asociación: En lugar de herencia, el código utiliza 
    composición. La clase principal JuegoAhorcado actúa como el controlador del sistema 
    y, dentro de ella, crea y administra objetos (instancias) de las otras dos clases 
    (Jugador y DibujoAhorcado) para que trabajen en conjunto.

    
2. Explicación Detallada Bloque por Bloque


'''

'''
import random: Importa el módulo estándar random de Python. Se utiliza más 
adelante para seleccionar de manera aleatoria una palabra secreta dentro 
de las listas de dificultad.
'''
import random

'''
Clase 1 (Jugador)
    Su única responsabilidad es modelar los datos de cada participante.

    class Jugador: Define la plantilla para crear objetos de tipo jugador.

    def __init__(self, nombre): Es el método constructor. 
    Se ejecuta automáticamente cada vez que se crea un nuevo jugador (Jugador(nombre)).
    El parámetro self hace referencia a la instancia actual del objeto.
'''

class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.puntaje = 0

'''
Clase 2 (Dibujo Ahorcado)
    Administra la representación visual de la horca y el muñeco mediante un 
    arreglo bidimensional (matriz).

    class DibujoAhorcado: Define la clase encargada de los gráficos en consola.

    def __init__(self): Constructor de la clase.

    self.matriz = [...]: Define un arreglo 2D (lista de listas) de 6 filas por 6
    columnas. Cada celda contiene un carácter (' ', '+', '-', '|', '=')
    que en conjunto dibujan la estructura vacía de la horca.
'''

class DibujoAhorcado:
    def __init__(self):
        # Matriz para ir dibujando al ahorcado, cumpliendo el requisito de arreglos 2D
        self.matriz = [
            [' ', ' ', '+', '-', '-', '+'],
            [' ', ' ', '|', ' ', ' ', '|'],
            [' ', ' ', ' ', ' ', ' ', '|'],
            [' ', ' ', ' ', ' ', ' ', '|'],
            [' ', ' ', ' ', ' ', ' ', '|'],
            ['=', '=', '=', '=', '=', '=']
        ]

    '''
    def actualizar_dibujo(self, errores):: Método que modifica la matriz según la
    cantidad de fallos acumulados (errores). Utiliza una estructura condicional
    if / elif para reemplazar espacios en blanco por partes del cuerpo
    usando coordenadas [fila][columna]:

        errores == 1: Coloca 'O' (cabeza) en la fila 2, columna 2.
        errores == 2: Coloca '|' (torso) en la fila 3, columna 2.
        errores == 3: Coloca '/' (brazo izquierdo) en la fila 3, columna 1.
        errores == 4: Coloca '\\' (brazo derecho) en la fila 3, columna 3. 
            (Se escriben dos barras invertidas porque en Python \ es un carácter de escape).
        errores == 5: Coloca '/' (pierna izquierda) en la fila 4, columna 1.
        errores == 6: Coloca '\\' (pierna derecha) en la fila 4, columna 3.
    '''

    def actualizar_dibujo(self, errores):
        # Dependiendo de cuántas veces me equivoque, voy cambiando los caracteres de la matriz
        if errores == 1:
            self.matriz[2][2] = 'O'  # Cabeza
        elif errores == 2:
            self.matriz[3][2] = '|'  # Cuerpo
        elif errores == 3:
            self.matriz[3][1] = '/'  # Brazo izq
        elif errores == 4:
            self.matriz[3][3] = '\\' # Brazo der
        elif errores == 5:
            self.matriz[4][1] = '/'  # Pierna izq
        elif errores == 6:
            self.matriz[4][3] = '\\' # Pierna der

    '''
    def mostrar(self):: Imprime la matriz en pantalla.
        Utiliza dos ciclos for anidados (for i in range(6) para recorrer las filas
        y for j in range(6) para recorrer las columnas).

        Va concatenando cada carácter de una fila en la variable temporal fila y,
        al terminar cada fila interna, la imprime con print(fila).
    '''

    def mostrar(self):
        print("\n")
        for i in range(6):
            fila = ""
            for j in range(6):
                fila += self.matriz[i][j]
            print(fila)
        print("\n")