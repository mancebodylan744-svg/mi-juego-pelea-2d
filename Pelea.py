import pygame

# Inicialización
pygame.init()
ANCHO, ALTO = 800, 400
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mi Juego de Pelea 2D")

# Colores
BLANCO = (255, 255, 255)
AZUL = (0, 100, 255)
ROJO = (255, 50, 50)
SUELO = (50, 50, 50)

# Clase Luchador
class Luchador:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, 50, 80)
        self.color = color
        self.vel_y = 0
        self.saltando = False
        self.salud = 100
        self.atacando = False

    def mover(self, izquierda, derecha, saltar, limite_x):
        dx = 0
        # Movimiento horizontal
        if izquierda: dx = -5
        if derecha: dx = 5
        
        # Salto
        if saltar and not self.saltando:
            self.vel_y = -15
            self.saltando = True
        
        # Gravedad
        self.vel_y += 1
        dy = self.vel_y
        
        # Suelo
        if self.rect.bottom + dy > ALTO - 50:
            dy = (ALTO - 50) - self.rect.bottom
            self.saltando = False

        self.rect.x += dx
        self.rect.y += dy

    def dibujar(self):
        pygame.draw.rect(ventana, self.color, self.rect)
        # Barra de vida
        pygame.draw.rect(ventana, (255,0,0), (self.rect.x, self.rect.y - 20, 50, 10))
        pygame.draw.rect(ventana, (0,255,0), (self.rect.x, self.rect.y - 20, self.salud / 2, 10))

# Crear jugadores
p1 = Luchador(100, 270, AZUL)
p2 = Luchador(650, 270, ROJO)

# Bucle principal
reloj = pygame.time.Clock()
corriendo = True

while corriendo:
    reloj.tick(60)
    ventana.fill(BLANCO)
    
    # Suelo
    pygame.draw.rect(ventana, SUELO, (0, ALTO - 50, ANCHO, 50))

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # Controles
    teclas = pygame.key.get_pressed()
    
    # Jugador 1
    p1.mover(teclas[pygame.K_a], teclas[pygame.K_d], teclas[pygame.K_w], ANCHO)
    # Jugador 2
    p2.mover(teclas[pygame.K_LEFT], teclas[pygame.K_RIGHT], teclas[pygame.K_UP], ANCHO)

    # Ataque básico (Lógica simple)
    if teclas[pygame.K_SPACE] and p1.rect.colliderect(p2.rect):
        p2.salud -= 1
    if teclas[pygame.K_RETURN] and p2.rect.colliderect(p1.rect):
        p1.salud -= 1

    p1.dibujar()
    p2.dibujar()

    if p1.salud <= 0 or p2.salud <= 0:
        print("¡K.O!")
        corriendo = False

    pygame.display.flip()

pygame.quit()
  
