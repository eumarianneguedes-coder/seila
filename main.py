import pygame
import sys
import random

# Inicializa o Pygame
pygame.init()

# Configurações da tela
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Mini Pong")

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)

# Raquetes
RAQUETE_LARGURA, RAQUETE_ALTURA = 15, 100
velocidade_raquete = 7

# Bola
BOLA_TAMANHO = 20
bola_vel_x = 5 * random.choice((1, -1))
bola_vel_y = 5 * random.choice((1, -1))

# Posições iniciais
raquete_esq = pygame.Rect(50, ALTURA // 2 - RAQUETE_ALTURA // 2, RAQUETE_LARGURA, RAQUETE_ALTURA)
raquete_dir = pygame.Rect(LARGURA - 50 - RAQUETE_LARGURA, ALTURA // 2 - RAQUETE_ALTURA // 2, RAQUETE_LARGURA, RAQUETE_ALTURA)
bola = pygame.Rect(LARGURA // 2 - BOLA_TAMANHO // 2, ALTURA // 2 - BOLA_TAMANHO // 2, BOLA_TAMANHO, BOLA_TAMANHO)

# Pontuação
pontuacao_esq = 0
pontuacao_dir = 0
fonte = pygame.font.SysFont("arial", 40)

# Controle de FPS
clock = pygame.time.Clock()

# Variável para IA
modo_2_jogadores = False  # Troque para True se quiser 2 jogadores

def desenhar():
    tela.fill(PRETO)
    pygame.draw.rect(tela, BRANCO, raquete_esq)
    pygame.draw.rect(tela, BRANCO, raquete_dir)
    pygame.draw.ellipse(tela, BRANCO, bola)
    pygame.draw.aaline(tela, BRANCO, (LARGURA//2, 0), (LARGURA//2, ALTURA))

    texto = fonte.render(f"{pontuacao_esq}    {pontuacao_dir}", True, BRANCO)
    tela.blit(texto, (LARGURA//2 - 50, 20))
    pygame.display.flip()

# Loop principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movimento das raquetes
    teclas = pygame.key.get_pressed()

    # Raquete esquerda (Jogador 1)
    if teclas[pygame.K_w] and raquete_esq.top > 0:
        raquete_esq.move_ip(0, -velocidade_raquete)
    if teclas[pygame.K_s] and raquete_esq.bottom < ALTURA:
        raquete_esq.move_ip(0, velocidade_raquete)

    # Raquete direita (IA ou Jogador 2)
    if modo_2_jogadores:
        if teclas[pygame.K_UP] and raquete_dir.top > 0:
            raquete_dir.move_ip(0, -velocidade_raquete)
        if teclas[pygame.K_DOWN] and raquete_dir.bottom < ALTURA:
            raquete_dir.move_ip(0, velocidade_raquete)
    else:
        # IA simples: segue a bola
        if raquete_dir.centery < bola.centery:
            raquete_dir.move_ip(0, velocidade_raquete - 3)
        elif raquete_dir.centery > bola.centery:
            raquete_dir.move_ip(0, -velocidade_raquete + 3)

    # Movimento da bola
    bola.x += bola_vel_x
    bola.y += bola_vel_y

    # Colisão com bordas superior e inferior
    if bola.top <= 0 or bola.bottom >= ALTURA:
        bola_vel_y *= -1

    # Colisão com raquetes
    if bola.colliderect(raquete_esq) or bola.colliderect(raquete_dir):
        bola_vel_x *= -1

    # Pontuação
    if bola.left <= 0:
        pontuacao_dir += 1
        bola.center = (LARGURA // 2, ALTURA // 2)
        bola_vel_x *= random.choice((1, -1))
    if bola.right >= LARGURA:
        pontuacao_esq += 1
        bola.center = (LARGURA // 2, ALTURA // 2)
        bola_vel_x *= random.choice((1, -1))

    desenhar()
    clock.tick(60)
