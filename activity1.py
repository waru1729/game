import pygame , random
pygame.init()
W,H,SPEED=500,400,5
screen=pygame.display.set_mode((W,H))
bg=pygame.transform.scale(pygame.image.load("YABADABADOOOOOOOOOOOOOOOO.jpg"),(W,H))
font=pygame.font.SysFont("Spire",72)
class Sprite(pygame.sprite.Sprite):
    def __init__(self,color):
        super().__init__()
        self.image=pygame.Surface((30,20))
        self.image.fill("dodgerblue")
        pygame.draw.rect(self.image.color,(0,0,30,20))
        self.rect=self.image.get_rect(center=(random.randint,(0,W),random.randint(0,H)))
    def move(self,x,y):
        self.rect.x=max(0,min(self.rect.x+x,W-self.rect.width))
        self.rect.y=max(0,min(self.rect.y+y,H-self.rect.height))
p1,p2=Sprite("black"),Sprite("red")
sprites=pygame.sprite.Group(p1,p2)
clock=pygame.time.Clock()
run,win=True,False
while run:
    for e in pygame.event.get():
        if e.type==pygame.QUIT or(e.type==pygame.KEYDOWN and pygame.K_x):
            run=False
    if not win:
        k=pygame.key.get_pressed()
        p1.move((k[pygame.K_RIGHT]-k[pygame.K_LEFT])*SPEED,
                (k[pygame.K_DOWN]-k[pygame.K_UP])*SPEED)
        if p1.rect.colliderect(p2.rect):
            sprites.remove(p2)
            win=True
    screen.blit(bg,(0,0))
    sprites.draw(screen)
    if win:
        t=font.render("YOU WIN!!!!!:)",1,"black")
        screen.blit(t,((W-t.get_width())//2(H-t.get_height())//2))
    pygame.display.flip()
    clock.tick(90)
pygame.quit()