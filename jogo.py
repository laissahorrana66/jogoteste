import pygame
import sys

# Configurações Iniciais
WIDTH, HEIGHT = 800, 600
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

class Fighter:
    def __init__(self, name, x, y, color):
        self.name = name
        self.rect = pygame.Rect(x, y, 50, 100)
        self.color = color
        self.hp = 100
        self.strength = 10
        self.speed = 5
        self.is_attacking = False
        self.attack_cooldown = 0

    def move(self, keys, left, right, up):
        if keys[left] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[right] and self.rect.right < WIDTH:
            self.rect.x += self.speed
        # Lógica simples de pulo poderia ser adicionada aqui

    def attack(self, target):
        if not self.is_attacking and self.rect.colliderect(target.rect):
            target.hp -= self.strength
            self.is_attacking = True
            self.attack_cooldown = 20

    def draw(self, surface):
        # Desenha o "corpo" (Substituir por Sprite de Pixel Art)
        pygame.draw.rect(surface, self.color, self.rect)
        # Nome em cima do personagem
        font = pygame.font.SysFont("Arial", 18, bold=True)
        name_tag = font.render(self.name, True, WHITE)
        surface.blit(name_tag, (self.rect.x, self.rect.y - 25))
        # Barra de vida local
        pygame.draw.rect(surface, RED, (self.rect.x, self.rect.y - 10, 50, 5))
        pygame.draw.rect(surface, (0, 255, 0), (self.rect.x, self.rect.y - 10, self.hp / 2, 5))

def show_tutorial(screen):
    screen.fill(BLACK)
    font = pygame.font.SysFont("Courier", 20)
    lines = [
        "--- COMANDOS DE LUTA ---",
        "P1 (Esquerda): A/D (Mover), W (Pulo), F (Soco)",
        "P2 (Direita): Setas (Mover), Up (Pulo), L (Soco)",
        "",
        "--- COMBOS ---",
        "Combo de Velocidade: Frente + Frente + Soco",
        "Super Golpe: Baixo + Frente + Soco",
        "",
        "PRESSIONE QUALQUER TECLA PARA LUTAR!"
    ]
    for i, line in enumerate(lines):
        text = font.render(line, True, YELLOW)
        screen.blit(text, (50, 100 + i * 30))
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                waiting = False
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Anime Kombat Pixel Edition")
    clock = pygame.time.Clock()

    # Menu de Comandos
    show_tutorial(screen)

    # Personagens Exemplo (Aqui entraria a lógica de Seleção/Upgrade)
    p1 = Fighter("Goku", 100, 400, BLUE)
    p2 = Fighter("Naruto", 600, 400, RED)

    running = True
    while running:
        screen.fill((30, 30, 30)) # Fundo escuro estilo arena

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        
        # Movimentação
        p1.move(keys, pygame.K_a, pygame.K_d, pygame.K_w)
        p2.move(keys, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP)

        # Combate
        if keys[pygame.K_f]: p1.attack(p2)
        if keys[pygame.K_l]: p2.attack(p1)

        # Reset de cooldowns
        if p1.attack_cooldown > 0: p1.attack_cooldown -= 1
        else: p1.is_attacking = False
        
        if p2.attack_cooldown > 0: p2.attack_cooldown -= 1
        else: p2.is_attacking = False

        # Desenho
        p1.draw(screen)
        p2.draw(screen)

        # HUD de Vida Global
        pygame.draw.rect(screen, RED, (50, 20, 300, 30))
        pygame.draw.rect(screen, (0, 255, 0), (50, 20, p1.hp * 3, 30))
        
        pygame.draw.rect(screen, RED, (450, 20, 300, 30))
        pygame.draw.rect(screen, (0, 255, 0), (450, 20, p2.hp * 3, 30))

        if p1.hp <= 0 or p2.hp <= 0:
            print("K.O!")
            running = False

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
