import pygame
pygame.init()
SCREENWIDTH=800
SCREENHEIGHT=600
screen=pygame.display.set_mode((SCREENWIDTH,SCREENHEIGHT))
player=pygame.Rect((300,250,50,50))
Run=True
while Run==True:
  pygame.draw.rect(screen, (255,0,0) ,player)
  for event in pygame.event.get():
    if event.type==pygame.QUIT:
      Run=False
  pygame.display.update()
pygame.quit()
