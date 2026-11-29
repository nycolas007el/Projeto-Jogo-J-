import pygame

# 1. Inicializa o Pygame e cria a janela
pygame.init()
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Primeiro Jogo 2D")
relogio = pygame.time.Clock()

# 2. Dados do jogador (posição x, y, tamanho e velocidade)
player = pygame.Rect(375, 275, 50, 50)
velocidade = 300  # pixels por segundo

rodando = True
while rodando:
    # Delta time (dt): garante que a velocidade seja igual em qualquer PC
    dt = relogio.tick(60) / 1000.0

    # --- EVENTOS ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # --- ATUALIZAÇÃO ---
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        player.x -= velocidade * dt
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        player.x += velocidade * dt
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        player.y -= velocidade * dt
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        player.y += velocidade * dt

    # Mantém o jogador dentro da tela
    player.clamp_ip(tela.get_rect())

    # --- DESENHO ---
    tela.fill((30, 30, 40))  # Cor de fundo (RGB)
    pygame.draw.rect(tela, (50, 150, 255), player)  # Desenha o jogador
    pygame.display.flip()  # Atualiza a tela

pygame.quit()