class Enemigo:
    COMPORTAMIENTOS = {
        "atacante": "agresivo",
        "tanque": "defensivo",
        "soporte": "apoyo",
        "explorador": "rápido"
    }

    def __init__(self, nombre: str, rol: str, posicion: int, vida: int = 100, prioridad: int = 1, danio: int = 10, velocidad: int = 1):
        self.nombre = nombre
        self.rol = rol.lower()
        self.posicion = posicion
        self.vida = vida
        self.prioridad = prioridad
        self.danio = danio
        self.velocidad = velocidad
        self.comportamiento = self.COMPORTAMIENTOS.get(self.rol, "desconocido")

    def obtener_datos_estrategia(self):
        # Datos para Programación Dinámica (Knapsack)
        if "P.E.K.K.A" in self.nombre: return 4, 80
        elif "Golem" in self.nombre: return 5, 20
        elif "Mago" in self.nombre: return 3, 60
        elif "Duende" in self.nombre: return 1, 10
        elif "Arquera" in self.nombre: return 2, 30
        else: return 2, 15

    def asignar_rol_dinamico(self, modo_ataque: bool):
        if modo_ataque:
            self.rol = "atacante"
            self.comportamiento = "FURIA"
            self.danio += 5 # Bono de daño
        else:
            self.rol = "defensor"
            self.comportamiento = "RESERVA"

    def mover_hacia(self, destino: int, mapa, ocupados):
        # Si ya estoy en el destino, no hago nada
        if self.posicion == destino:
            return

        ruta = mapa.ruta_mas_corta(self.posicion, destino)
        if ruta is None:
            return
        
        # Calcular pasos
        pasos = min(self.velocidad, len(ruta) - 1)
        nodo_objetivo = ruta[pasos]

        # --- LÓGICA DE COLISIÓN ---
        # Si el nodo adonde voy está ocupado por otro enemigo (y no es la base)
        if nodo_objetivo in ocupados and nodo_objetivo != destino:
            print(f"   [!] {self.nombre} intenta moverse al nodo {nodo_objetivo} pero está BLOQUEADO.")
            return # Se queda quieto este turno

        self.posicion = nodo_objetivo

    def atacar_base(self):
        print(f"   [⚔️] ¡{self.nombre} ATACA LA BASE! (-{self.danio} HP)")
        return self.danio

    def decidir_accion(self, mapa, destino_base):
        # Si estoy en modo reserva (defensa), no me muevo
        if self.rol == "defensor":
            return "esperar"
        return "mover_atacar"

    def __str__(self):
        return f"{self.nombre} ({self.rol}) Pos:{self.posicion} HP:{self.vida}"