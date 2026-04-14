import os
import random
from time import sleep

class Jugador:
    def __init__(self, nombre, equipo, x, y):
        self.nombre = nombre
        self.equipo = equipo  # 1 o 2
        self.x = x
        self.y = y
    
    def mover(self, dx, dy, campo_ancho, campo_alto):
        self.x = max(0, min(campo_ancho - 1, self.x + dx))
        self.y = max(0, min(campo_alto - 1, self.y + dy))
    
    def __repr__(self):
        return f"{'🔵' if self.equipo == 1 else '🔴'}"


class Pelota:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
    
    def mover(self):
        self.x += self.vx
        self.y += self.vy
        # Fricción
        self.vx *= 0.95
        self.vy *= 0.95
    
    def rebotar(self, campo_ancho, campo_alto):
        if self.x <= 1 or self.x >= campo_ancho - 2:
            self.vx *= -0.8
        if self.y <= 1 or self.y >= campo_alto - 2:
            self.vy *= -0.8
        
        self.x = max(1, min(campo_ancho - 2, self.x))
        self.y = max(1, min(campo_alto - 2, self.y))


class JuegoHaxball:
    def __init__(self):
        self.campo_ancho = 80
        self.campo_alto = 20
        self.goles_equipo1 = 0
        self.goles_equipo2 = 0
        
        # Crear jugadores
        self.jugadores_equipo1 = [
            Jugador("Azul1", 1, 10, 8),
            Jugador("Azul2", 1, 15, 10),
            Jugador("Azul3", 1, 12, 5)
        ]
        
        self.jugadores_equipo2 = [
            Jugador("Rojo1", 2, 70, 8),
            Jugador("Rojo2", 2, 65, 10),
            Jugador("Rojo3", 2, 68, 5)
        ]
        
        # Pelota
        self.pelota = Pelota(self.campo_ancho // 2, self.campo_alto // 2)
        
        # Controles
        self.teclas_equipo1 = {'w': (0, -1), 's': (0, 1), 'a': (-1, 0), 'd': (1, 0)}
        self.teclas_equipo2 = {'i': (0, -1), 'k': (0, 1), 'j': (-1, 0), 'l': (1, 0)}
        self.turno = 0
        self.jugador_con_pelota = None
    
    def limpiar_pantalla(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def detectar_gol(self):
        # Gol equipo 2 (lado izquierdo)
        if self.pelota.x <= 2 and 8 <= self.pelota.y <= 12:
            self.goles_equipo2 += 1
            print(f"⚽ ¡GOL DEL EQUIPO ROJO! {self.goles_equipo2} - {self.goles_equipo1}")
            sleep(1)
            self.reiniciar_pelota()
            return True
        
        # Gol equipo 1 (lado derecho)
        if self.pelota.x >= self.campo_ancho - 3 and 8 <= self.pelota.y <= 12:
            self.goles_equipo1 += 1
            print(f"⚽ ¡GOL DEL EQUIPO AZUL! {self.goles_equipo1} - {self.goles_equipo2}")
            sleep(1)
            self.reiniciar_pelota()
            return True
        
        return False
    
    def reiniciar_pelota(self):
        self.pelota.x = self.campo_ancho // 2
        self.pelota.y = self.campo_alto // 2
        self.pelota.vx = 0
        self.pelota.vy = 0
        self.jugador_con_pelota = None
    
    def detectar_colisiones(self):
        self.jugador_con_pelota = None
        
        for jugador in self.jugadores_equipo1 + self.jugadores_equipo2:
            distancia = abs(jugador.x - self.pelota.x) + abs(jugador.y - self.pelota.y)
            
            if distancia < 3:
                self.jugador_con_pelota = jugador
                # La pelota toma velocidad en dirección del jugador
                if self.pelota.x < jugador.x:
                    self.pelota.vx = 2
                else:
                    self.pelota.vx = -2
    
    def mover_jugadores_ia(self):
        # IA simple: equipo 2 intenta defender/atacar
        for jugador in self.jugadores_equipo2:
            if abs(self.pelota.x - jugador.x) < 15:
                if self.pelota.x < jugador.x:
                    jugador.mover(-1, 0, self.campo_ancho, self.campo_alto)
                else:
                    jugador.mover(1, 0, self.campo_ancho, self.campo_alto)
            
            if abs(self.pelota.y - jugador.y) > 1:
                if self.pelota.y < jugador.y:
                    jugador.mover(0, -1, self.campo_ancho, self.campo_alto)
                else:
                    jugador.mover(0, 1, self.campo_ancho, self.campo_alto)
    
    def dibujar_campo(self):
        self.limpiar_pantalla()
        campo = [[' ' for _ in range(self.campo_ancho)] for _ in range(self.campo_alto)]
        
        # Bordes
        for x in range(self.campo_ancho):
            campo[0][x] = '═'
            campo[self.campo_alto - 1][x] = '═'
        
        for y in range(self.campo_alto):
            campo[y][0] = '║'
            campo[y][self.campo_ancho - 1] = '║'
        
        # Portería equipo 1 (izquierda)
        for y in range(8, 13):
            campo[y][0] = '█'
        
        # Portería equipo 2 (derecha)
        for y in range(8, 13):
            campo[y][self.campo_ancho - 1] = '█'
        
        # Línea media
        for y in range(self.campo_alto):
            campo[y][self.campo_ancho // 2] = '·'
        
        # Dibujar jugadores equipo 1
        for jugador in self.jugadores_equipo1:
            if 0 <= jugador.y < self.campo_alto and 0 <= jugador.x < self.campo_ancho:
                campo[jugador.y][jugador.x] = '●'
        
        # Dibujar jugadores equipo 2
        for jugador in self.jugadores_equipo2:
            if 0 <= jugador.y < self.campo_alto and 0 <= jugador.x < self.campo_ancho:
                campo[jugador.y][jugador.x] = '◯'
        
        # Dibujar pelota
        if 0 <= self.pelota.y < self.campo_alto and 0 <= self.pelota.x < self.campo_ancho:
            campo[int(self.pelota.y)][int(self.pelota.x)] = '○'
        
        # Imprimir campo
        for fila in campo:
            print(''.join(fila))
        
        # Estadísticas
        print(f"\n{'EQUIPO AZUL':<20} {self.goles_equipo1} - {self.goles_equipo2} {'EQUIPO ROJO':>20}")
        print(f"\nControles AZUL: W/A/S/D")
        print(f"Controles ROJO: I/J/K/L")
        print(f"Escribe 'salir' para terminar el juego")
    
    def procesar_entrada(self):
        try:
            entrada = input("\nAcción Equipo AZUL (w/a/s/d o espacio): ").lower().strip()
            
            if entrada == 'salir':
                return False
            
            if entrada in self.teclas_equipo1:
                dx, dy = self.teclas_equipo1[entrada]
                self.jugadores_equipo1[0].mover(dx, dy, self.campo_ancho, self.campo_alto)
            
            return True
        except:
            return True
    
    def jugar(self):
        print("🎮 Bienvenido a HAXBALL 🎮")
        print("="*60)
        sleep(2)
        
        while True:
            self.dibujar_campo()
            
            # Procesar entrada del jugador
            if not self.procesar_entrada():
                print("Gracias por jugar. Hasta luego!")
                break
            
            # Mover jugadores IA
            self.mover_jugadores_ia()
            
            # Mover pelota
            self.pelota.mover()
            self.pelota.rebotar(self.campo_ancho, self.campo_alto)
            
            # Detectar colisiones
            self.detectar_colisiones()
            
            # Detectar goles
            if self.detectar_gol():
                sleep(1)
            
            self.turno += 1


def main():
    juego = JuegoHaxball()
    juego.jugar()


if __name__ == "__main__":
    main()
