from mapa.mapa import Mapa
from enemigos.enemigo import Enemigo
from simulacion.simulacion import Simulacion

def main():
    mapa = Mapa.mapa_demo()
    
    # CAMBIO 1: Ponemos la base en el nodo 19 (esquina opuesta) para verlos caminar
    sim = Simulacion(mapa, objetivo_base=19)

    # CAMBIO 2: Posiciones iniciales lejos de la base (zona superior izquierda)
    # P.E.K.K.A (Tanque lento)
    sim.agregar_enemigo(Enemigo("P.E.K.K.A", "tanque", 0, prioridad=1, velocidad=1)) 
    
    # Mago (Atacante medio)
    sim.agregar_enemigo(Enemigo("Mago de Fuego", "atacante", 1, prioridad=3, velocidad=2))
    
    # Mago Hielo (Soporte)
    sim.agregar_enemigo(Enemigo("Mago de Hielo", "soporte", 5, prioridad=3, velocidad=2))
    
    # Golem (Tanque lento)
    sim.agregar_enemigo(Enemigo("Golem", "tanque", 6, prioridad=2, velocidad=1))
    
    # Duende (Explorador rápido)
    sim.agregar_enemigo(Enemigo("Duende", "explorador", 2, prioridad=1, velocidad=3))

    # CAMBIO 3: Usar el nombre correcto del método que creaste en simulacion.py
    # Riesgo 7 permite meter al P.E.K.K.A (4) + Mago (3) = 7 exactos.
    sim.aplicar_estrategia_turno(riesgo_maximo=7)
    
    # Mostramos el mapa inicial
    sim.mostrar_mapa_visual()

    # Ejecutamos 5 turnos para darles tiempo de llegar
    sim.simular(5)

if __name__ == "__main__":
    main()