import pygame
import random 
pygame.init()


tela = pygame.display.set_mode((600,600))
pygame.display.set_caption("Primeira tela")
relogio = pygame.time.Clock()
player = pygame.Rect(10, 10, 50, 50)
player2 = pygame.Rect(535, 10, 50, 50)
moeda = pygame.Rect(100, 100, 20, 20)
velocidade = 7
pontos1 = 0
pontos2 = 0
rodando = True
fonte =  pygame.font.SysFont("ariel",30 , bold=True)
while rodando :
    #Isso crava no 60 fps
    relogio.tick(60)


    #Isso faz o jogo ficar aberto ate ser pressionado o X
    for evento in pygame.event.get() :
        if evento.type == pygame.QUIT :
            rodando = False


    #Esse é o player 1
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_a]:
            player.x -= velocidade
    if teclas[pygame.K_d] :
            player.x += velocidade
    if teclas[pygame.K_w] :
            player.y -= velocidade
    if teclas[pygame.K_s] :
            player.y += velocidade


    #Isso faz o player não sair da tela
    player.clamp_ip(tela.get_rect())


    #Esse é o player 2
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_UP] :
        player2.y -= velocidade
    if teclas[pygame.K_DOWN] :
        player2.y += velocidade
    if teclas[pygame.K_LEFT] :
        player2.x -= velocidade
    if teclas[pygame.K_RIGHT] :
        player2.x += velocidade


    #Isso faz o player 2 não sair da tela
    player2.clamp_ip(tela.get_rect())



    #Quando o player encosta na moeda ela reaparece aléatoriamente
    if player.colliderect (moeda) : 
        pontos1 += 1
        moeda.x = random.randint(0, 575)
        moeda.y = random.randint(0, 575)

     #Quando o player2 encosta na moeda ela reaparece aléatoriamente
    if player2.colliderect (moeda) :
        pontos2 += 1
        moeda.x = random.randint(0, 575)
        moeda.y = random.randint(0, 575)




    #Isso desenha a tela e os personagem 
    tela.fill((0,10,100))

    #Isso mostra o placar
    texto1 = fonte.render(f"Pontos do jogador 1 : {pontos1}",True,(255,255,255))
    tela.blit(texto1,(10,10))
    texto2 = fonte.render(f"Pontos do jogador 2 : {pontos2}",True,(255,255,255))
    tela.blit(texto2,(360, 10))



    pygame.draw.rect(tela, (255, 255, 0) , moeda)
    pygame.draw.rect(tela, (200, 225, 50) , player2)
    pygame.draw.rect(tela , (50, 150, 255) , player)
    pygame.display.flip()




pygame.quit()