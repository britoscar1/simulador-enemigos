from simulacion.estrategia import Estrategia

class Simulacion:
    def __init__(self, mapa, objetivo_base=0):
        self.mapa = mapa
        self.enemigos = []
        self.turno = 1
        self.objetivo_base = objetivo_base
        self.vida_base = 200 # Aumentamos vida para que aguante unos golpes

    def agregar_enemigo(self, enemigo):
        self.enemigos.append(enemigo)

    def ordenar_enemigos(self):
        # Ordenamos por prioridad
        self.enemigos.sort(key=lambda e: e.prioridad, reverse=True)

    def aplicar_estrategia_turno(self, riesgo_maximo=10):
        print(f"\n--- CALCULANDO ESTRATEGIA (Riesgo Max: {riesgo_maximo}) ---")
        indices_atacantes = Estrategia.optimizar_ataque(self.enemigos, riesgo_maximo)

        for i, enemigo in enumerate(self.enemigos):
            if i in indices_atacantes:
                enemigo.asignar_rol_dinamico(modo_ataque=True)
                print(f" -> {enemigo.nombre}: ¡SE UNE AL ATAQUE! (Furia activada)")
            else:
                enemigo.asignar_rol_dinamico(modo_ataque=False)
                print(f" -> {enemigo.nombre}: Se queda en defensa")

    def ejecutar_turno(self):
        print(f"\n--- TURNO {self.turno} (Vida Base: {self.vida_base}) ---")
        self.ordenar_enemigos()

        # Rastrear posiciones ocupadas para evitar choques
        posiciones_ocupadas = set()
        for e in self.enemigos:
            if e.posicion != self.objetivo_base: # La base no cuenta como obstáculo
                posiciones_ocupadas.add(e.posicion)

        for enemigo in self.enemigos:
            # CASO A: Ya llegó a la base
            if enemigo.posicion == self.objetivo_base:
                daño = enemigo.atacar_base()
                self.vida_base -= daño
                if self.vida_base <= 0:
                    print("\n!!! LA BASE HA SIDO DESTRUIDA !!!")
                    return 

            # CASO B: Aún no llega
            else:
                accion = enemigo.decidir_accion(self.mapa, self.objetivo_base)
                
                if accion.startswith("mover"):
                    pos_antes = enemigo.posicion
                    # Le pasamos 'posiciones_ocupadas' para que verifique colisiones
                    enemigo.mover_hacia(self.objetivo_base, self.mapa, posiciones_ocupadas)
                    
                    # Actualizar ocupados si se movió
                    if enemigo.posicion != pos_antes:
                        posiciones_ocupadas.discard(pos_antes)
                        posiciones_ocupadas.add(enemigo.posicion)
                        print(f"{enemigo.nombre} avanzó al nodo {enemigo.posicion}")
                else:
                    print(f"{enemigo.nombre} espera instrucciones.")

    def mostrar_mapa_visual(self):
        filas = 4
        columnas = 5
        tablero = [[" . " for _ in range(columnas)] for _ in range(filas)]

        # Dibujar Base
        if 0 <= self.objetivo_base < 20:
            f_base = self.objetivo_base // columnas
            c_base = self.objetivo_base % columnas
            tablero[f_base][c_base] = "[B]"  

        # Dibujar Enemigos
        for enemigo in self.enemigos:
            if 0 <= enemigo.posicion < 20:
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
            self.ejecutar_turno()
            self.mostrar_mapa_visual()
            self.turno += 1