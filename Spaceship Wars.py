import pygame
pygame.font.init()
pygame.mixer.init()

YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2


WIDTH, HEIGTH = 900, 700
SPACESHIP_WIDTH, SPACESHIP_HEIGTH = 50, 40
VELOCITY = 5
BULLET_VEL = 7
MAX_BULLETS=3

BULLET_FIRE_SOUND = pygame.mixer.Sound("Bullet Shoot.mp3")
BULLET_HIT_SOUND = pygame.mixer.Sound("Bullet Hit.mp3")
WIN_SOUND = pygame.mixer.Sound("Mario Win.mp3")
pygame.mixer.music.load("contra_base.mp3")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
FPS=60
FONT_HEALTH = pygame.font.SysFont("comicsans", 30)
FONT_WINNER = pygame.font.SysFont("comicsans", 100)

WIN = pygame.display.set_mode((WIDTH, HEIGTH))
pygame.display.set_caption("SpaceShip Wars")

SPACE = pygame.transform.scale(pygame.image.load("space.png"), (WIDTH, HEIGTH))

SPACESHIP_YELLOW = pygame.image.load("spaceship_yellow.png")
SPACESHIP_RED = pygame.image.load("spaceship_red.png")

SPACESHIP_YELLOW = pygame.transform.scale(SPACESHIP_YELLOW, (SPACESHIP_WIDTH, SPACESHIP_HEIGTH))
SPACESHIP_YELLOW = pygame.transform.rotate(SPACESHIP_YELLOW ,90)
SPACESHIP_RED = pygame.transform.scale(SPACESHIP_RED, (SPACESHIP_WIDTH, SPACESHIP_HEIGTH))
SPACESHIP_RED = pygame.transform.rotate(SPACESHIP_RED, 270)

BORDER = pygame.Rect(WIDTH/2 - 5, 0, 10, HEIGTH)


def draw(yellow, red, yellow_bullets, red_bullets, yellow_health, red_health):
    WIN.blit(SPACE, (0, 0))
    pygame.draw.rect(WIN, BLACK, BORDER)

    yellow_text = FONT_HEALTH.render("Health: " + str(yellow_health), 1, WHITE)
    red_text = FONT_HEALTH.render("Health: " + str(red_health), 1, WHITE)
    WIN.blit(yellow_text, (10, 10))
    WIN.blit(red_text, (WIDTH-red_text.get_width()-10, 10))

    WIN.blit(SPACESHIP_YELLOW, (yellow.x, yellow.y))
    WIN.blit(SPACESHIP_RED, (red.x, red.y))

    for yellowb in yellow_bullets:
        pygame.draw.rect(WIN, YELLOW, yellowb)
    for redb in red_bullets:
        pygame.draw.rect(WIN, RED, redb)

    pygame.display.update()



def handle_bullets(yellow_bullets, red_bullets, yellow, red):
    for bullet in yellow_bullets:
        bullet.x+=BULLET_VEL

        if red.colliderect(bullet):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(bullet)

        elif bullet.x > WIDTH:
            yellow_bullets.remove(bullet)
    
    for bullet in red_bullets:
        bullet.x-=BULLET_VEL

        if yellow.colliderect(bullet):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(bullet)

        elif bullet.x+bullet.width < 0:
            red_bullets.remove(bullet)


def draw_winner(winner_text):
    draw_text = FONT_WINNER.render(winner_text, 1, WHITE)
    WIN.blit(draw_text, (WIDTH/2-draw_text.get_width()/2, HEIGTH/2-draw_text.get_height()/2))
    pygame.display.update()
    pygame.time.delay(6000)


def main():
    pygame.mixer.music.play(-1)

    yellow = pygame.Rect(200, HEIGTH/2, 50, 40)
    red = pygame.Rect(700, HEIGTH/2, 50, 40)
    yellow_bullets=[]
    red_bullets=[]
    red_health=10
    yellow_health=10


    run = True
    clock = pygame.time.Clock()
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run = False
                pygame.quit()

            
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_f and len(yellow_bullets)<MAX_BULLETS:
                    BULLET_FIRE_SOUND.play()
                    bullet=pygame.Rect(yellow.x+yellow.width, yellow.y+yellow.height//2-2, 10, 5)
                    yellow_bullets.append(bullet)
                if event.key==pygame.K_KP0 and len(red_bullets)<MAX_BULLETS:
                    BULLET_FIRE_SOUND.play()
                    bullet=pygame.Rect(red.x, red.y+red.height//2-2, 10, 5)
                    red_bullets.append(bullet)
            
            if event.type==RED_HIT:
                BULLET_HIT_SOUND.play()
                red_health-=1
                
            if event.type==YELLOW_HIT:
                BULLET_HIT_SOUND.play()
                yellow_health-=1


        winner_text=""    
        if red_health<=0:
            winner_text="YELLOW WINS !!!"
        if yellow_health<=0:
            winner_text="RED WINS !!!"

        if winner_text != "":
            pygame.mixer.music.stop()
            WIN_SOUND.play()
            draw_winner(winner_text)
            break


        keys=pygame.key.get_pressed()
        
        # YELLOW
        if keys[pygame.K_a] and yellow.x-VELOCITY >=0:
            yellow.x-=VELOCITY
        if keys[pygame.K_d] and yellow.x+VELOCITY+yellow.width <= BORDER.x:
            yellow.x+=VELOCITY
        if keys[pygame.K_w] and yellow.y-VELOCITY >= 0:
            yellow.y-=VELOCITY
        if keys[pygame.K_s] and yellow.y+VELOCITY+yellow.height+15 <= HEIGTH:
            yellow.y+=VELOCITY

        # RED
        if keys[pygame.K_LEFT] and red.x -VELOCITY-10 >= BORDER.x + BORDER.width:
            red.x-=VELOCITY
        if keys[pygame.K_RIGHT] and red.x+VELOCITY+red.width <= WIDTH:
            red.x+=VELOCITY
        if keys[pygame.K_UP] and red.y -VELOCITY >= 0:
            red.y-=VELOCITY
        if keys[pygame.K_DOWN] and red.y+VELOCITY+red.height+15 <= HEIGTH:
            red.y+=VELOCITY
        
        handle_bullets(yellow_bullets, red_bullets, yellow, red)
        draw(yellow, red, yellow_bullets, red_bullets, yellow_health, red_health)
        

    main()

if __name__=="__main__":
    main()