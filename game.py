from pygame import *


class Game_sprite(sprite.Sprite):
    def __init__(self, player_image, x, y, speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(Game_sprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed


class Enemy(Game_sprite):
    def __init__(self, player_image, x, y, speed, x1, x2, y1, y2):
        super().__init__(player_image, x, y, speed)
        self.x1 = x1
        self.x2 = x2
        self.y1 = y1
        self.y2 = y2

    def ok(self):
        self.direction = 'left'
        self.direction2 = 'up'
    
    def update(self):
        if self.rect.x <= self.x1:
            self.direction = 'right'
        if self.rect.x > win_width - self.x2:
            self.direction = 'left'

        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
    
    def update2(self):
        if self.rect.y <= self.y1:
            self.direction2 = 'down'
        if self.rect.y > self.y2:
            self.direction2 = 'up'
        
        if self.direction2 == 'down':
            self.rect.y += self.speed
        else:
            self.rect.y -= self.speed


class Wall(sprite.Sprite):
    def __init__(self, color1, color2, color3, wallx, wally, wall_with, wall_height):
        super().__init__()
        self.color1 = color1
        self.color2 = color2
        self.color3 = color3
        self.wallx = wallx
        self.wally = wally
        self.wall_with = wall_with
        self.wall_height = wall_height
        self.image = Surface((wall_height, wall_with))
        self.image.fill((color1, color2, color3))
        self.rect = self.image.get_rect()
        self.rect.x = wallx
        self.rect.y = wally
    
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

        
                

win_width = 1100
win_height = 700

window = display.set_mode((win_width, win_height))
display.set_caption('лабиринт')
background = transform.scale(image.load('korabl.jpg'), (win_width, win_height))
clock = time.Clock()

player = Player('amongus.webp', 5, win_height - 80, 4)
monster = Enemy('imposter.png', win_width - 80, 380, 4, 770, 85, 0, 0)
monster2 = Enemy('imposter.png', 250, 330, 4, 250, 400, 0, 0)
monster3 = Enemy('imposter.png', 70, 30, 4, 120, 400, 0, 0)
monster4 = Enemy('imposter.png', 700, 80, 4, 0, 0, 80, 350)
final = Game_sprite('treasure.webp', win_width - 120, win_height - 80, 0)

w1 = Wall(205, 205, 202, 100, 20, 450, 10)
w2 = Wall(14, 20, 150, 200, 100, 550, 10)
w3 = Wall(54, 5, 52, 200, 10, 10, 450)
w4 = Wall(15, 20, 50, 300, 10, 300, 10)
w5 = Wall(204, 20, 5, 250, 400, 10, 500)
w6 = Wall(140, 105, 250, 400, 100, 450, 10)
w7 = Wall(115, 250, 150, 500, 10, 300, 10)
w8 = Wall(115, 250, 150, 600, 100, 300, 10)
w9 = Wall(30, 10, 50, 100, 100, 10, 100)

game = True
fps = 50
finish = False

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.set_volume(0.1)
mixer.music.play()

kick = mixer.Sound('kick.ogg')
money = mixer.Sound('money.ogg')

font.init()
font = font.Font(None, 70)
win = font.render('you win', True, (255, 215, 0))
lose = font.render('you lose', True, (180, 0, 0))


while game == True:
    for i in event.get():
        if i.type == QUIT:
            game = False
    if finish != True:
        window.blit(background, (0, 0))
        player.update()
        monster.update()
        monster2.update()
        monster3.update()
        monster4.update2()
        player.reset()
        monster.reset()
        monster2.reset()
        monster3.reset()
        monster4.reset()
        final.reset()
        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        w5.draw_wall()
        w6.draw_wall()
        w7.draw_wall()
        w8.draw_wall()
        w9.draw_wall()
        if sprite.collide_rect(player, w1) or sprite.collide_rect(player, monster) or sprite.collide_rect(player, w3) or sprite.collide_rect(player, w4) or sprite.collide_rect(player, w5) or sprite.collide_rect(player, w6) or sprite.collide_rect(player, w7) or sprite.collide_rect(player, w8) or sprite.collide_rect(player, monster2) or sprite.collide_rect(player, monster3) or sprite.collide_rect(player, monster4) or sprite.collide_rect(player, w1) or sprite.collide_rect(player, w9):
            finish = True
            kick.play()
            window.blit(lose, (450, 350))
        if sprite.collide_rect(player, final):
            finish = True
            money.play()
            window.blit(win, (450, 350))
            

    display.update()
    clock.tick(fps)