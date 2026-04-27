import pygame
import random
import time
pygame.init()
screen=pygame.display.set_mode((700,700))
pygame.display.set_caption("Space_Invaders")

def game(msg,x,y,color):
    fontobj=pygame.font.SysFont('freesans',35)
    msgobj=fontobj.render(msg,False,color)
    screen.blit(msgobj,(x,y))

class Character:
    def __init__(self,x,y,width,height):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
    def draw(self):
        self.image=pygame.transform.scale(self.image,(self.width,self.height))
        screen.blit(self.image,(self.x,self.y))
class Alien(Character):
    def __init__(self,x,y,width,height,bounce):
        super().__init__(x,y,width,height)
        self.speed=2
        self.bounce=bounce
        self.image=pygame.image.load('/Users/zainsamad/Downloads/smallalien.png')
    def move(self):
        self.x+=self.speed
        if self.x>self.bounce+250:
            self.speed=-2
            self.y+=30
        if self.x<self.bounce:
            self.speed=2
            self.y+=30
class Ship(Character):
    def __init__(self,x,y,width,height):
        super().__init__(x,y,width,height)
        self.image=pygame.image.load('/Users/zainsamad/Downloads/spaceship.png')
    

class Bullet(Character):
    def __init__(self,x,y,width,height):
        super().__init__(x,y,width,height)
        self.image=pygame.image.load('/Users/zainsamad/Downloads/bullet.png')
        self.image=pygame.transform.rotate(self.image,90)
        self.touchwall=0
    def move(self):
        self.y-=3
        if self.y<0:
            self.touchwall=1
class SuperAlien(Character):
    def __init__(self,x,y,width,height):
        super().__init__(x,y,width,height)
        self.image=pygame.image.load('/Users/zainsamad/Downloads/SUPER_ALIEN.png')
        self.speed=3
        self.bulletdmg=0
    def move(self):
        self.x+=self.speed
        if self.x+self.width>700:
            self.speed-=3
            self.y+=55
        if self.x<0:
            self.speed=3
            self.y+=55
class ShooterAlien(Character):
    def __init__(self,x,y,width,height):
        super().__init__(x,y,width,height)
        self.image=pygame.image.load('/Users/zainsamad/Downloads/Shooteralien.png')
        self.speed=3
        
    def move(self):
        self.x+=self.speed
        if self.x+self.width>700:
            self.speed-=3
            self.y+=55
        if self.x<0:
            self.speed=3
            self.y+=55
class ShooterAlienBullet(Character):
    def __init__(self,x,y,width,height):
        super().__init__(x,y,width,height)
        self.image=pygame.image.load('/Users/zainsamad/Downloads/AlienBullet.png')
    def move(self):
        self.y+=3



        
right=0
left=0
aliens=[]
superaliens=[]
shooteraliens=[]
for q in range(5):
    for t in range(10):
        a=Alien(t*45,q*35,40,40,t*45)
        aliens.append(a)
ship=Ship(300,615,90,90)
bullets=[]
Game=True
stage=2
start=time.time()
super_aliens_spawned=0
superaliensded=0
shooteralienbullets=[]
while Game:
    screen.fill('black')
    for k in bullets:
        k.draw()
        k.move()
        if k.touchwall==1:
            bullets.remove(k)
    ship.draw()
    if stage==1:
        game('STAGE 1',275,15,'blue')
        for g in aliens:
            g.draw()
            g.move()
            if g.y>700:
                game('GAME OVER',250,300,'red')
                Game=False
                break
            
        for a in aliens:
            for l in bullets:
                if l.x in range(a.x,a.x+a.width) and l.y in range(a.y,a.y+a.height):
                    bullets.remove(l)
                    aliens.remove(a)
        if len(aliens)==0:
            stage=2
                    
    if stage==2:
        game('STAGE 2',275,15,'blue')
        while time.time()-start>1 and super_aliens_spawned<30:
            start=time.time()
            superalien=SuperAlien(0,0,100,100)
            superaliens.append(superalien)
            super_aliens_spawned+=1
        for w in superaliens:
            w.draw()
            w.move()
            if w.y>700:
                game('GAME OVER',250,300,'red')
                Game=False
                break
        for a in superaliens:
            for l in bullets:
                if l.x in range(a.x,a.x+a.width) and l.y in range(a.y,a.y+a.height):
                    bullets.remove(l)
                    if a.bulletdmg<4:
                        a.bulletdmg+=1
                    elif a.bulletdmg==4:
                        superaliens.remove(a)
                        superaliensded+=1
        if superaliensded==30:
            stage=3
    if stage==3:
        game('STAGE 3',275,15,'blue')
        while time.time()-start>2:
            side=random.randint(1,2)
            start=time.time()
            if side==1:
                shooteralien=ShooterAlien(0,0,50,41)
            else:
                shooteralien=ShooterAlien(649,-65,50,41)
            shooteraliens.append(shooteralien)
        for y in shooteralienbullets:
            y.draw()
            y.move()
            if y.y>670:
                shooteralienbullets.remove(y)
        for e in shooteraliens:
            e.draw()
            e.move()
            if e.y>690:
                game('GAME OVER',250,300,'red')
                Game=False
                break
            if random.randint(1,75)==1:
                shooteralienbullet=ShooterAlienBullet(e.x,e.y-10,25,25)
                shooteralienbullets.append(shooteralienbullet)
        for h in shooteraliens:
            for v in bullets:
                if v.x in range(h.x,h.x+h.width) and v.y in range(h.y,h.y+h.height):
                    bullets.remove(v)
                    shooteraliens.remove(h)
        for k in shooteralienbullets:
            if k.x in range(ship.x,ship.x+ship.width) and k.y in range(ship.y,ship.y+ship.height):
                game('GAME OVER',250,300,'red')
                Game=False
                break
        


    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE:
                bullet=Bullet(ship.x+31,ship.y-25,30,30)
                bullets.append(bullet)
            if event.key==pygame.K_RIGHT:
                right=1
            elif event.key==pygame.K_d:
                right=1
            elif event.key==pygame.K_LEFT:
                left=1
            elif event.key==pygame.K_a:
                left=1
            
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_RIGHT:
                right=0
            if event.key==pygame.K_d:
                right=0
            if event.key==pygame.K_LEFT:
                left=0
            if event.key==pygame.K_a:
                left=0
        if event.type==pygame.QUIT:
                pygame.quit()
                exit()
    if right==1:
        ship.x+=2
    if left==1:
        ship.x-=2















