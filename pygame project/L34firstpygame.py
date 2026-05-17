

import pygame
#import the gaming library pygame

pygame.init()
#initiazing all the required modules of pygame

screen = pygame.display.set_mode((500,500))
#set the size-width-and height of the screen

pygame.display.set_caption("my first pygame window")
#set the window title


image=pygame.image.load("pygame project/last_of_us.jpg")




#displaying the output screen
while True:
    #display the window untill the x button is pressed
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    screen.blit(image,(100,100))
    pygame.display.update()
    #updating the screen

















































































