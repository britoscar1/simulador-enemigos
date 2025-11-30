import random
from simulacion.estrategia import Estrategia
from mapa.elementos import Torreta

class Simulacion:
    def __init__(self, mapa, objetivo_base=0):
        self.mapa = mapa
        self.enemigos = []
        self.turno = 1
        self.objetivo_base = objetivo_base
        self.vida_base = 200
        
        # Generacion Aleatoria de Torretas
        # Regla: Solo pueden aparecer de la columna 3 a la 7 (Mapa 5x8)
        columnas_validas = [3, 4, 5, 6, 7]
        filas = 5
        ancho_mapa = 8
        
        nodos_posibles = []
        for f in range(filas):
            for c in columnas_validas:
                nodo_id = f * ancho_mapa + c
                # Evitamos poner torreta encima de la base si cayera en rango
                if nodo_id != objetivo_base:
                    nodos_posibles.append(nodo_id)

        # Elegimos 2 posiciones unicas al azar
        posiciones = random.sample(nodos_posibles, 2)
        
        self.torretas = [
            Torreta("Torre A", posiciones[0]),
            Torreta("Torre B", posiciones[1])
        ]

        print(f" [!] Torretas generadas en nodos: {posiciones[0]} y {posiciones[1]}")

    def agregar_enemigo(self, enemigo):
        self.enemigos.append(enemigo)

    def ordenar_enemigos(self):
        # ALGORITMO DE ORDENAMIENTO: BURBUJA (Bubble Sort)
        # Requisito academico: Ordenar manualmente por prioridad (Mayor a menor)
        n = len(self.enemigos)
        
        for i in range(n):
            for j in range(0, n - i - 1):
                # Comparamos la prioridad del actual con el siguiente
                # Si el actual tiene MENOS prioridad que el siguiente, los intercambiamos
                # (Porque queremos orden descendente: 5, 4, 3...)
                if self.enemigos[j].prioridad < self.enemigos[j+1].prioridad:
                    # Intercambio (Swap)
                    self.enemigos[j], self.enemigos[j+1] = self.enemigos[j+1], self.enemigos[j]

    def aplicar_estrategia_turno(self, riesgo_maximo=10):
        print(f"\n--- FASE DE SELECCION (Presupuesto: {riesgo_maximo}) ---")
        indices_atacantes = Estrategia.optimizar_ataque(self.enemigos, riesgo_maximo)

        equipo_seleccionado = []

        for i, enemigo in enumerate(self.enemigos):
            if i in indices_atacantes:
                enemigo.asignar_rol_dinamico(modo_ataque=True)
                equipo_seleccionado.append(enemigo)
                print(f" [V] {enemigo.nombre}: SELECCIONADO para el ataque.")
            else:
                print(f" [X] {enemigo.nombre}: Se queda en reserva (Fuera de juego).")

        self.enemigos = equipo_seleccionado

    def ejecutar_turno(self):
        print(f"\n--- TURNO {self.turno} (Vida Base: {self.vida_base}) ---")
        self.ordenar_enemigos()

        obstaculos_fijos = set()
        ocupados_total = set()

        for t in self.torretas:
            if t.vida > 0:
                obstaculos_fijos.add(t.posicion)
                ocupados_total.add(t.posicion)

        for e in self.enemigos:
            if e.vida > 0 and e.posicion != self.objetivo_base:
                ocupados_total.add(e.posicion)

        for enemigo in self.enemigos:
            if enemigo.vida <= 0: continue

            if enemigo.posicion == self.objetivo_base:
                daño = enemigo.atacar_base()
                self.vida_base -= daño
                if self.vida_base <= 0:
                    print("\n!!! LA BASE HA SIDO DESTRUIDA !!!")
                    return
            
            else:
                vecinos = self.mapa.vecinos(enemigo.posicion)
                torreta_objetivo = None
                
                for t in self.torretas:
                    if t.vida > 0 and t.posicion in vecinos:
                        torreta_objetivo = t
                        break
                
                if torreta_objetivo:
                    print(f" {enemigo.nombre} ataca a {torreta_objetivo.nombre}")
                    torreta_objetivo.recibir_danio(enemigo.danio)
                else:
                    accion = enemigo.decidir_accion(self.mapa, self.objetivo_base)
                    
                    if accion.startswith("mover"):
                        pos_antes = enemigo.posicion
                        enemigo.mover_hacia(self.objetivo_base, self.mapa, ocupados_total, obstaculos_fijos)
                        
                        if enemigo.posicion != pos_antes:
                            ocupados_total.discard(pos_antes)
                            ocupados_total.add(enemigo.posicion)
                            print(f"{enemigo.nombre} avanzo al nodo {enemigo.posicion}")
                    else:
                        print(f"{enemigo.nombre} espera.")

        print("\n--- TURNO DEFENSA ---")
        for t in self.torretas:
            t.buscar_y_atacar(self.mapa, self.enemigos)

    def mostrar_mapa_visual(self):
        filas = 5
        columnas = 8
        tablero = [[" . " for _ in range(columnas)] for _ in range(filas)]

        if 0 <= self.objetivo_base < 40:
            f = self.objetivo_base // columnas
            c = self.objetivo_base % columnas
            tablero[f][c] = "[B]"

        for t in self.torretas:
            if t.vida > 0:
                f = t.posicion // columnas
                c = t.posicion % columnas
                tablero[f][c] = "[T]"

        for enemigo in self.enemigos:
            if 0 <= enemigo.posicion < 40 and enemigo.vida > 0:
                f = enemigo.posicion // columnas
                c = enemigo.posicion % columnas
                inicial = enemigo.nombre[0].upper()
                tablero[f][c] = f"[{inicial}]"

        print(f"\n--- VISUAL (Turno {self.turno}) ---")
        for fila in tablero:
            print("".join(fila))
            
    def simular(self, n_turnos):
        for _ in range(n_turnos):
            if self.vida_base <= 0:
                print("\n--- JUEGO TERMINADO: VICTORIA DE LOS ENEMIGOS ---")
                break
                
            vivos = [e for e in self.enemigos if e.vida > 0]
            if not vivos:
                print("\n--- DERROTA: Todos los enemigos han muerto ---")
                break
                
            self.ejecutar_turno()
            self.mostrar_mapa_visual()
            self.turno += 1