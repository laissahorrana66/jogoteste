import pygame
import sys

# 1. Configurações Iniciais
pygame.init()
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Meu Primeiro Jogo")

# Cores (RGB)
BRANCO = (255, 255, 255)
AZUL = (0, 0, 255)

# Posição e velocidade do jogador
x = largura // 2
y = altura // 2
velocidade = 5

# 2. Loop Principal do Jogo
rodando = True
while rodando:
    pygame.time.delay(30) # Controla a velocidade do jogo (FPS)

    # Verifica eventos (teclado, fechar janela, etc)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # 3. Lógica de Movimentação
    teclas = pygame.key.get_pressed()
    
    if teclas[pygame.K_LEFT] and x > 0:
        x -= velocidade
    if teclas[pygame.K_RIGHT] and x < largura - 50:
        x += velocidade
    if teclas[pygame.K_UP] and y > 0:
        y -= velocidade
    if teclas[pygame.K_DOWN] and y < altura - 50:
        y += velocidade

    # 4. Desenho na Tela
    tela.fill(BRANCO) # Limpa a tela com branco
    
    # Desenha o jogador (um quadrado azul)
    pygame.draw.rect(tela, AZUL, (x, y, 50, 50))

    # Atualiza o que o usuário vê
    pygame.display.update()

# Finaliza o jogo
pygame.quit()
sys.exit()
