import pygame

def run_intro(window):
    penguin_image = pygame.image.load("assets/characters/penguin.png").convert_alpha()
    boat_image = pygame.image.load("assets/objects/boat.png").convert_alpha()

    penguin = pygame.transform.scale(penguin_image, (80, 80))
    boat = pygame.transform.scale(boat_image, (220, 140))

    penguin_x = 410
    penguin_y = 250
    boat_x = 340
    boat_y = 300

    running = True

    while running == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        window.fill((135, 206, 235))
        window.blit(boat, (boat_x, boat_y))
        window.blit(penguin, (penguin_x, penguin_y))
        pygame.display.flip()
        

