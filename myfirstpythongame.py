import pygame
pygame.init()
SCREENWIDTH=800
SCREENHEIGHT=600
screen=pygame.display.set_mode((SCREENWIDTH,SCREENHEIGHT))
Run=True
while Run==True:

  for event in pygame.event.get():
    if event.type==pygame.QUIT:
      Run =False
pygame.quit()
