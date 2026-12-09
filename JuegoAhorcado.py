import random
from Juego_del_Ahorcado import Jugador
from Juego_del_Ahorcado import DibujoAhorcado

'''
Clase 3 (Juego Ahorcado)

Es la clase controladora que contiene las reglas, los algoritmos de búsqueda/ordenamiento
y el flujo principal del juego.

    Constructor (__init__)
    def __init__(self):: Inicializa el estado base del juego:
    
        self.jugadores = []: Arreglo unidimensional vacío donde se almacenarán los objetos de tipo Jugador.

    self.palabras_baja, self.palabras_media, self.palabras_alta: Tres
    arreglos unidimensionales (listas) que funcionan como banco de
    palabras clasificado por dificultad.

'''

class JuegoAhorcado:
    def __init__(self):
        self.jugadores = []
        # Puse algunas palabras dependiendo del nivel de dificultad
        self.palabras_baja = ["gato", "sol", "luna", "agua", "rojo"]
        self.palabras_media = ["python", "teclado", "computadora", "sistema", "arreglo"]
        self.palabras_alta = ["encapsulamiento", "polimorfismo", "algoritmo", "excepcion", "pseudocodigo"]

    '''
    Método de Ordenamiento (ordenar_puntajes)

    def ordenar_puntajes(self):: Ordena la lista self.jugadores de mayor a menor puntaje 
    implementando manualmente el algoritmo de Inserción Directa (Insertion Sort):
    
        n = len(self.jugadores): Obtiene el total de jugadores registrados.

        for i in range(1, n):: Recorre la lista desde el segundo elemento (índice 1) hasta el final.

        clave = self.jugadores[i]: Guarda temporalmente el objeto Jugador que se va a acomodar.

        j = i - 1: Establece el índice del elemento anterior para comparar hacia atrás.

        while j >= 0 and self.jugadores[j].puntaje menor que clave.puntaje:
        Mientras no se llegue al inicio de la lista y el puntaje anterior sea
        menor que el de clave, desplaza los elementos una posición a la derecha
        (self.jugadores[j + 1] = self.jugadores[j]) y retrocede j -= 1.

        self.jugadores[j + 1] = clave: Inserta al jugador en su posición ordenada definitiva.
    '''

    def ordenar_puntajes(self):
        # Para ordenar los puntajes me decidí por el método de inserción directa, hecho a mano
        n = len(self.jugadores)
        for i in range(1, n):
            clave = self.jugadores[i]
            j = i - 1
            # Recorro los elementos buscando la posición correcta para acomodarlo de mayor a menor
            while j >= 0 and self.jugadores[j].puntaje < clave.puntaje:
                self.jugadores[j + 1] = self.jugadores[j]
                j -= 1
            self.jugadores[j + 1] = clave

    '''
    Método de Búsqueda (buscar_letra)

    def buscar_letra(self, arreglo, letra):: Implementa una Búsqueda Lineal (Secuencial)
    para verificar si una letra ya existe dentro de un arreglo.

        for elemento in arreglo: Recorre uno por uno los elementos de la lista recibida.

        if elemento == letra: return True: Si encuentra coincidencia, detiene la función y devuelve True.

        return False: Si termina todo el recorrido sin encontrarla, devuelve False.
    '''

    def buscar_letra(self, arreglo, letra):
        # Mi búsqueda lineal rápida para revisar si la letra que metí ya la había intentado antes
        for elemento in arreglo:
            if elemento == letra:
                return True
        return False

    '''
    Motor Principal (iniciar)
    (Controla toda la interacción con el usuario de principio a fin)

    
        Usa un ciclo while True (simulando un ciclo do-while) para pedir el nombre con input().
        Si nombre != "", rompe el ciclo con break; de lo contrario, muestra un error y vuelve a pedirlo.

        Crea la instancia jugador_actual = Jugador(nombre) y la guarda en self.jugadores.append(jugador_actual).
    '''

    def iniciar(self):
        print("=== JUEGO DEL AHORCADO ===")
        
        while True:
            nombre = input("Ingresa tu nombre para jugar: ")
            if nombre != "":
                break
            print("El nombre no puede estar vacío.")
            
        jugador_actual = Jugador(nombre)
        self.jugadores.append(jugador_actual)

        jugando = True

        '''
        Ciclo general de partidas (while jugando)

            Permite jugar múltiples rondas seguidas mientras la bandera booleana jugando sea True.
        '''
        
        while jugando:
            # Uso este while True como do-while para forzar a que elijan un nivel válido del 1 al 3

            '''
            Otro ciclo while True muestra el menú (1, 2 o 3). Según la opción elegida ('1', '2' o '3'),
            utiliza random.choice(...) para extraer una palabra al azar de la lista correspondiente,
            la guarda en palabra_secreta y sale del ciclo con break.
            '''

            while True:
                print("\nNiveles de dificultad:")
                print("1. Baja")
                print("2. Media")
                print("3. Alta")
                opcion = input("Elige una opción (1, 2, 3): ")
                
                if opcion == '1':
                    palabra_secreta = random.choice(self.palabras_baja)
                    break
                elif opcion == '2':
                    palabra_secreta = random.choice(self.palabras_media)
                    break
                elif opcion == '3':
                    palabra_secreta = random.choice(self.palabras_alta)
                    break
                else:
                    print("Opción inválida.")

            # Creo mis arreglos 1D, uno para esconder la palabra y otro para guardar las letras usadas
            '''
            progreso = []: Arreglo 1D que se llena con tantos guiones bajos ('_') como letras tenga palabra_secreta mediante un ciclo for.

            letras_intentadas = []: Arreglo 1D vacío para registrar el historial de letras ingresadas.

            errores = 0 y max_errores = 6: Contadores de fallos.

            dibujo = DibujoAhorcado(): Crea una nueva instancia limpia de la horca para esta partida.

            ganaste = False: Bandera que indica si el jugador completó la palabra.
            '''
            progreso = []
            for i in range(len(palabra_secreta)):
                progreso.append('_')
                
            letras_intentadas = []
            errores = 0
            max_errores = 6
            dibujo = DibujoAhorcado()

            #Bandera
            ganaste = False

            '''
            while errores menor que max_errores and not ganaste

                Se mantiene activo mientras no se alcancen los 6 errores y aún no se haya ganado.

                Visualización: Llama a dibujo.mostrar() y utiliza dos ciclos for para construir cadenas de 
                texto legibles (estado_palabra y letras_str) e imprimir el tablero actual y las letras usadas.

                Validación de la letra ingresada: Un while True pide la letra y la convierte a minúscula con 
                .lower(). Verifica con len(letra) == 1 and letra.isalpha() que sea exactamente un carácter alfabético.
                Luego llama a self.buscar_letra(letras_intentadas, letra) para impedir que el usuario repita letras ya usadas.

                Registro y evaluación del intento: Agrega la letra válida a letras_intentadas. Luego recorre palabra_secreta por
                índice (for i in range(len(palabra_secreta)):); si coincide (palabra_secreta[i] == letra), revela la letra en
                progreso[i] y marca acierto = True.

                Consecuencia del fallo o acierto: Si not acierto, incrementa errores += 1 y llama a dibujo.actualizar_dibujo(errores)
                para dibujar la siguiente parte del cuerpo.

                Verificación de victoria: Asume ganaste = True y hace un recorrido lineal sobre progreso; si encuentra al menos un '_',
                vuelve a cambiar ganaste = False.
            '''

            while errores < max_errores and not ganaste:
                dibujo.mostrar()
                
                estado_palabra = ""
                for char in progreso:
                    estado_palabra += char + " "
                print("Palabra: " + estado_palabra)
                
                letras_str = ""
                for l in letras_intentadas:
                    letras_str += l + ", "
                print("Letras usadas: " + letras_str)

                # Aquí me aseguro que solo metan de a una letra a la vez
                while True:
                    letra = input("Ingresa una letra: ").lower()
                    if len(letra) == 1 and letra.isalpha():
                        # Uso mi función de búsqueda para que no repitan letras
                        if self.buscar_letra(letras_intentadas, letra):
                            print("Ya intentaste esa letra. Intenta otra.")
                        else:
                            break
                    else:
                        print("Por favor ingresa solo UNA letra válida.")

                letras_intentadas.append(letra)

                # Recorro la palabra secreta para ver si le atinaron a la letra
                acierto = False
                for i in range(len(palabra_secreta)):
                    if palabra_secreta[i] == letra:
                        progreso[i] = letra
                        acierto = True

                if not acierto:
                    errores += 1
                    dibujo.actualizar_dibujo(errores)
                    print("¡Letra incorrecta!")
                else:
                    print("¡Bien hecho!")

                # Checo si todavía hay guiones bajos con otra búsqueda lineal, si no, significa que ya gané
                ganaste = True
                for char in progreso:
                    if char == '_':
                        ganaste = False

            '''
            Muestra el dibujo final con dibujo.mostrar().

            Si ganaste es True, felicita al usuario y suma puntos proporcionales a la dificultad (int(opcion) * 10).
            Si perdió, revela palabra_secreta.

            Llama a self.ordenar_puntajes() y recorre self.jugadores para imprimir la tabla de posiciones.

            Finalmente, un ciclo while True valida que el usuario responda 's' o 'n' a ¿Jugar otra vez?.
            Si responde 'n', cambia jugando = False y finaliza el programa.
            '''

            # Resultado al final de la ronda
            dibujo.mostrar()
            if ganaste:
                print(f"¡Ganaste! La palabra era: {palabra_secreta}")
                # Le doy más puntos dependiendo de qué tan difícil era el nivel que escogió
                jugador_actual.puntaje += int(opcion) * 10
            else:
                print(f"Perdiste... La palabra era: {palabra_secreta}")

            # Muestro el top de puntajes
            print("\n--- MEJORES PUNTAJES ---")
            self.ordenar_puntajes()
            for jug in self.jugadores:
                print(f"{jug.nombre}: {jug.puntaje} puntos")

            while True:
                resp = input("¿Jugar otra vez? (s/n): ")
                if resp == 's' or resp == 'n':
                    break
            
            if resp == 'n':
                jugando = False
                print("¡Hasta luego!")