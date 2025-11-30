class Torreta:
    def __init__(self, nombre: str, posicion: int, vida: int = 400, danio: int = 50):
        self.nombre = nombre
        self.posicion = posicion
        self.vida = vida
        self.danio = danio
        self.rango = 1 
        self.vida_maxima = vida

    def esta_viva(self):
        return self.vida > 0

    def recibir_danio(self, cantidad: int):
        if not self.esta_viva():
            return
            
        self.vida -= cantidad
        print(f"      {self.nombre} recibe {cantidad} de danio. (Vida restante: {self.vida})")
        
        if self.vida <= 0:
            self.vida = 0
            print(f"      [!] {self.nombre} DESTRUIDA. Camino libre.")

    def buscar_y_atacar(self, mapa, lista_enemigos):
        if not self.esta_viva():
            return

        # 1. Obtener nodos vecinos
        nodos_vecinos = mapa.vecinos(self.posicion)

        # 2. Detectar enemigos en esos nodos
        enemigos_en_rango = []
        for enemigo in lista_enemigos:
            if enemigo.vida > 0 and enemigo.posicion in nodos_vecinos:
                enemigos_en_rango.append(enemigo)

        if not enemigos_en_rango:
            return 

        # 3. Seleccion de Objetivo: PRIORIDAD ALTA PRIMERO
        enemigos_en_rango.sort(key=lambda e: e.prioridad, reverse=True)
        objetivo = enemigos_en_rango[0]

        # 4. Disparar
        print(f"   [!] {self.nombre} detecta amenaza y dispara a {objetivo.nombre} (-{self.danio} HP)")
        objetivo.vida -= self.danio
        
        if objetivo.vida <= 0:
            print(f"      [X] {objetivo.nombre} ha caido en combate.")

    def __str__(self):
        estado = "ACTIVA" if self.esta_viva() else "DESTRUIDA"
        return f"[{self.nombre}] Pos:{self.posicion} HP:{self.vida}/{self.vida_maxima} ({estado})"