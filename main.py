#Import Modules
import pygame
import random
import os

#Screen
pygame.init()
screen = pygame.display.set_mode((700, 500))
pygame.display.set_caption("Space Invader Game")

#Difficulty Parameters
speed_of_spaceship = 30
bullet_speed = 5
num_of_enemies = 6
aiming_accuracy = 10
enemy_speed = 0.05

#Background
background = pygame.image.load(os.path.join("assets", "Space Background.jpeg"))
background = pygame.transform.scale(background, (700, 500))

#Spaceship
spaceship = pygame.image.load(os.path.join("assets", "Spaceship.png"))
spaceship = pygame.transform.scale(spaceship, (150, 150))
spaceship_x = 275

#Bullet
bullet = pygame.image.load(os.path.join("assets", "Bullet.png"))
bullet = pygame.transform.scale(bullet, (25, 50))
bullet_y = 350

#Score
score_value = 0

#Game Over
font = pygame.font.Font("freesansbold.ttf", 70)
game_over = font.render("Game Over", True, (255, 0, 0))

#Enemies
Enemy = pygame.image.load(os.path.join("assets", "Enemy.png"))
Enemy = pygame.transform.scale(Enemy, (100, 100))
Enemy_X_Values = []
Enemy_y = 25
for i in range(num_of_enemies):
    Enemy_X_Values.append(random.randint(100, 500))

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
        if event.type==pygame.KEYDOWN:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                spaceship_x = spaceship_x - speed_of_spaceship
            if keys[pygame.K_RIGHT]:
                spaceship_x = spaceship_x + speed_of_spaceship
    pygame.display.flip()

    #Background
    screen.blit(background, (0, 0))

    #Spaceship
    screen.blit(spaceship, (spaceship_x, 350))

    #Bullets
    bullet_x = spaceship_x + 60
    screen.blit(bullet, (bullet_x, bullet_y))
    if bullet_y>-50:
        bullet_y = bullet_y - bullet_speed
    else:
        bullet_y = 350

    #Enemies
    count=1
    if count<=num_of_enemies:
        for i in Enemy_X_Values:
            screen.blit(Enemy, (i, Enemy_y))
            count=count+1

    #Score
    font = pygame.font.Font("freesansbold.ttf", 32)
    score = font.render(f"Score: {score_value}", True, (255, 255, 255))
    screen.blit(score, (5, 5))

    #Collision
    for i in Enemy_X_Values:
        if (i+20<=bullet_x) and (bullet_x<=i+60):
            Enemy_X_Values.remove(i)
            score_value = score_value+1

    #Enemies
    Enemy_y = Enemy_y + enemy_speed

    #Game Over
    if Enemy_y>=350 or Enemy_X_Values==[]:
        screen.blit(background, (0, 0))
        screen.blit(game_over, (160, 190))
        screen.blit(score, (290, 260))