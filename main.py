import pygame
import random
import os

from pygame.constants import K_SPACE

colour_array = ["blue", "green", "red"]

choice_num = 0

game_over = True

lives = 1

game_over_image = pygame.image.load("game_over.png")
game_over_image = pygame.transform.scale(game_over_image, (500, 500))

road_image_background = pygame.image.load("road.png")
road_image_background = pygame.transform.rotate(road_image_background, 90)

enemy_car_image = pygame.image.load("enemy_car.png")
enemy_car_image = pygame.transform.scale(enemy_car_image, (80, 150))

screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Game")

life_image = pygame.image.load("life.png")
life_image = pygame.transform.scale(life_image, (40, 40))

FPS = 60
clock = pygame.time.Clock()

pygame.font.init()
font = pygame.font.SysFont('Comic Sans MS', 30)

x = 250
y = 350

character_speed = 10
character_speed = 10

enemy_x = 60
enemy_y = -150

cursor_x = 0
cursor_y = 0

speed = 1
score = 0

old_score = 0

high_score_file = open("high_score.txt", "r")
high_score = high_score_file.read()

colour_file = open("colour.txt", "r")
colour = colour_file.read()

if colour == "blue":
  choice_num = 0
if colour == "green":
  choice_num = 1
if colour == "red":
  choice_num = 2


def main():
  global x, y, enemy_x, enemy_y, speed, character_image, enemy_car_image, screen, FPS, road_image_background, game_over, score, old_score, colour, lives, character_rect
  pygame.init()

  character_rect = pygame.Rect(x + 45, y + 10, 60, 130)
  enemy_rect = pygame.Rect(enemy_x + 7, enemy_y, 65, 150)

  character_image = pygame.image.load(car + ".png")
  character_image = pygame.transform.scale(character_image, (150, 150))

  score_render = font.render("Score: " + str(score), False, (0, 0, 0))
  enemy_y += speed

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      quit()

  keys = pygame.key.get_pressed()
  if keys[pygame.K_a] or keys[pygame.K_LEFT]:
    if character_rect.x > 0:
      x -= character_speed
  if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
    if character_rect.x < 440:
      x += character_speed

  if enemy_y > 500:
    enemy_y = -150
    enemy_x = random.randint(0, 440)
    speed += 1
    score += 1

  if enemy_rect.colliderect(character_rect):
    if lives - 1 == 0:
      enemy_y = -150
      enemy_x = random.randint(0, 440)
      speed = 1
      if score > int(high_score):
        high_score_file = open("high_score.txt", "w")
        high_score_file.write(str(score))
      old_score = score
      score = 0
      game_over = True
    else:
      lives -= 1
      enemy_y = -150
      enemy_x = random.randint(0, 440)

  road_image_background = pygame.transform.scale(road_image_background,
                                                 (800, 500))

  #background color (R,G,B)
  screen.fill((255, 255, 255))
  screen.blit(road_image_background, (-150, 0))

  screen.blit(character_image, (x, y))
  screen.blit(enemy_car_image, (enemy_x, enemy_y))
  screen.blit(score_render, (350, 0))
  for i in range(lives):
    screen.blit(life_image, (i * 40, 20))

  #pygame.draw.rect(screen, (0, 255, 0), character_rect, 1)
  #pygame.draw.rect(screen, (255, 0, 0), enemy_rect, 1)
  pygame.display.update()
  clock.tick(FPS)


def main_menu():
  global game_over, old_score, score, high_score, choice_num, character_image, car, game_over_image, cursor_x, cursor_y, colour, lives
  text_colour = (0, 0, 255)
  if choice_num == 0:
    text_colour = (0, 0, 255)
    colour_file = open("colour.txt", "w")
    colour = colour_file.write("blue")
  if choice_num == 1:
    text_colour = (0, 255, 0)
    colour_file = open("colour.txt", "w")
    colour = colour_file.write("green")
  if choice_num == 2:
    text_colour = (255, 0, 0)
    colour_file = open("colour.txt", "w")
    colour = colour_file.write("red")
  car = colour_array[choice_num] + "_character"
  change_text = font.render("[E] Colour", False, text_colour)
  change_mode_text = font.render("[F] Lives: " + str(lives), False,
                                 (255, 255, 255))
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      quit()
    if event.type == pygame.MOUSEBUTTONUP:
      old_score = 0
      game_over = False
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_e:
        if choice_num + 1 == 3:
          choice_num = 0
        else:
          choice_num += 1

      if event.key == pygame.K_f:
        if lives + 1 == 4:
          lives = 1
        else:
          lives += 1
    if event.type == pygame.MOUSEMOTION:
      cursor_x = (event.pos[0])
      cursor_y = (event.pos[1])

  screen.fill((0, 0, 0))
  screen.blit(game_over_image, (0, 0))
  high_score_file = open("high_score.txt", "r")
  high_score = high_score_file.read()
  high_score_text = font.render("High Score: " + str(high_score), False,
                                (255, 255, 255))
  score_text = font.render("Score: " + str(old_score), False, (255, 255, 255))
  restart_text = font.render("CLICK TO START", False, (255, 255, 255))

  screen.blit(score_text, (280, 50))
  screen.blit(high_score_text, (280, 100))
  screen.blit(change_text, (280, 150))
  screen.blit(change_mode_text, (280, 200))
  screen.blit(restart_text, (180, 400))

  pygame.display.update()
  clock.tick(FPS)


while True:
  if game_over:
    main_menu()
  else:
    main()
