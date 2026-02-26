import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))

rect = pygame.Rect(250, 250, 200, 75)
white = pygame.Color(255, 255, 255)

#draw rectangle
pygame.draw.rect(screen, white, rect)
pygame.display.update()

#draw ellipse
pygame.draw.ellipse(screen, white, (275, 210, 150, 75), 3)
pygame.display.update()

#draw circles
pygame.draw.circle(screen, white, (300, 345), 20)
pygame.display.update()
pygame.draw.circle(screen, white, (400, 345), 20)
pygame.display.update()

done = False
while not done:
    event = pygame.event.get()
    for event in event:
        if event.type == pygame.QUIT:
            done = True
            pygame.quit()