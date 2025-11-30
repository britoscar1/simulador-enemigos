from mapa.mapa import Mapa
from enemigos.enemigo import Enemigo
from simulacion.simulacion import Simulacion

def main():
    mapa = Mapa.mapa_demo()
    # Base en esquina opuesta (Fila 4, Col 7 = Nodo 39)
    sim = Simulacion(mapa, objetivo_base=39)

    # POSICIONES INICIALES: Columna 0 (Multiplos de 8)
    sim.agregar_enemigo(Enemigo("Golem", "tanque", 0, vida=300, prioridad=5, danio=20, velocidad=1))
    sim.agregar_enemigo(Enemigo("P.E.K.K.A", "atacante", 8, vida=120, prioridad=4, danio=80, velocidad=1))
    sim.agregar_enemigo(Enemigo("Mago", "atacante", 16, vida=80, prioridad=3, danio=60, velocidad=2))
    sim.agregar_enemigo(Enemigo("Arquera", "atacante", 24, vida=60, prioridad=2, danio=30, velocidad=2))
    sim.agregar_enemigo(Enemigo("Duende", "explorador", 32, vida=40, prioridad=1, danio=15, velocidad=3))

    sim.aplicar_estrategia_turno(riesgo_maximo=12)
    sim.mostrar_mapa_visual()
    sim.simular(20)

if __name__ == "__main__":
    main()