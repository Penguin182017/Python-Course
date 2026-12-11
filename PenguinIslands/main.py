from scenes.intro import run_intro
import pygame
pygame.init()

width_and_height = (900, 600)

window = pygame.display.set_mode(width_and_height)
pygame.display.set_caption("Penguin Islands")
run_intro(window)

# penguin_image = pygame.image.load("assets/characters/penguin.png")
# penguin = pygame.transform.scale(penguin_image, (80, 80))

running = True

while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    window.fill((135, 206, 235))
    # window.blit(penguin, (400, 250))
    pygame.display.flip()