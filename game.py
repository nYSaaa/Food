import pygame

pygame.init()
pygame.display.set_caption('Food Fight')
screen_width = 700
screen_height = 463
screen = pygame.display.set_mode([screen_width,screen_height])

class Apple(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("apple.png").convert_alpha()
        self.rect = self.image.get_rect()
    
    def update(self,pressed_keys):
        if pressed_keys[pygame.K_UP]:
            self.rect.move_ip(0,-5)
        if pressed_keys[pygame.K_DOWN]:
            self.rect.move_ip(0,5)
        if pressed_keys[pygame.K_LEFT]:
            self.rect.move_ip(-5,0)
        if pressed_keys[pygame.K_RIGHT]:
            self.rect.move_ip(5,0)
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= screen_height:
            self.rect.bottom = screen_height

sprites = pygame.sprite.Group()

class Orange(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("orange.png").convert_alpha()
        self.rect = self.image.get_rect()
    
    def update(self,pressed_keys):
        if pressed_keys[pygame.K_w]:
            self.rect.move_ip(0,-5)
        if pressed_keys[pygame.K_s]:
            self.rect.move_ip(0,5)
        if pressed_keys[pygame.K_a]:
            self.rect.move_ip(-5,0)
        if pressed_keys[pygame.K_d]:
            self.rect.move_ip(5,0)
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= screen_height:
            self.rect.bottom = screen_height
        
sprites = pygame.sprite.Group()

def startgame():
    apple = Apple()
    sprites.add(apple)
    orange = Orange()
    sprites.add(orange)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)
        
        pressed_keys = pygame.key.get_pressed()
        apple.update(pressed_keys)
        orange.update(pressed_keys)

        screen.blit(pygame.image.load("background.jpg") , (0,0))
        sprites.draw(screen)
        
        pygame.display.update()

startgame()