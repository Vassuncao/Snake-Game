# =========================
# Snake Game
# =========================

import pygame
import random

pygame.init()

# Configurações da tela
pygame.display.set_caption("jogo snake")
largura, altura = 600, 400
tela = pygame.display.set_mode((largura, altura))
relogio = pygame.time.Clock()

# Cores e parametros - RGB
preta = (0, 0, 0)
branca = (255, 255, 255)
vermelha = (255, 0, 0)
verde = (0, 255, 0)

quadrado = 10
velocidade_game = 15

# Estrutura do jogo

def gerar_comida():
    comida_x = round(random.randrange(0, largura - quadrado) / 10.0) * 10.0
    comida_y = round(random.randrange(0, altura - quadrado) / 10.0) * 10.0
    return int(comida_x), int(comida_y)

def desenhar_comida(quadrado, comida_x, comida_y):
    pygame.draw.rect(tela, verde, [comida_x, comida_y, quadrado, quadrado])

def desenhar_cobra(quadrado, pixels):
    for pixel in pixels:
        pygame.draw.rect(tela, branca, [pixel[0], pixel[1], quadrado, quadrado])

def desenhar_pontuacao(pontuacao):
    fonte = pygame.font.SysFont("Helvetica", 20)
    texto = fonte.render(f"Pontos: {pontuacao}", True, vermelha)
    tela.blit(texto, [5, 5])

def selecionar_velocidade(tecla, velocidade_x, velocidade_y):
    if tecla in (pygame.K_DOWN, pygame.K_s) and velocidade_y == 0:
        velocidade_x = 0
        velocidade_y = quadrado
    elif tecla in (pygame.K_UP, pygame.K_w) and velocidade_y == 0:
        velocidade_x = 0
        velocidade_y = -quadrado
    elif tecla in (pygame.K_RIGHT, pygame.K_d) and velocidade_x == 0:
        velocidade_x = quadrado
        velocidade_y = 0
    elif tecla in (pygame.K_LEFT, pygame.K_a) and velocidade_x == 0:
        velocidade_x = -quadrado
        velocidade_y = 0

    return velocidade_x, velocidade_y
    

def start_game():
    game_over = False
    
    x = largura // 2
    y = altura // 2
    
    velocidade_x = 0
    velocidade_y = 0
    
    tamanho_cobra = 1
    pixels = []
    
    comida_x, comida_y = gerar_comida()
    
    while not game_over:
       tela.fill(preta) 
       
       for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                game_over = True
            elif evento.type == pygame.KEYDOWN:
              velocidade_x, velocidade_y = selecionar_velocidade(evento.key, velocidade_x, velocidade_y)  
           
       # Desenhar comida
       desenhar_comida(quadrado, comida_x, comida_y)
       
       # Atualizar a cobra
       if x < 0 or x >= largura or y < 0 or y >= altura:
           game_over = True

       x += velocidade_x
       y += velocidade_y

       # desenhar cobra e pontuacao
       pixels.append([x, y])
       if len(pixels) > tamanho_cobra:
           del pixels[0]

       for pixel in pixels[:-1]:
        if pixel == [x, y]:
            game_over = True
        
       desenhar_cobra(quadrado, pixels)
       desenhar_pontuacao(tamanho_cobra -1)
       

       # atualizacao de tela / comida
       pygame.display.update()

       if x == comida_x and y == comida_y:
           tamanho_cobra += 1
           comida_x, comida_y = gerar_comida()

       relogio.tick(velocidade_game)


start_game()