import pygame
import random
# os will be used for file handling
import os

# to handle music
from pygame import mixer
mixer.init()
pygame.init()

eat_sound = mixer.Sound("pop.mp3")
gameover_sound = mixer.Sound("gameOver1.mp3")

# colors
white = (255, 255, 255)
red = (250, 0, 0)
green = (0, 250, 0)
blue = (0, 0, 250)
black = (0, 0, 0)


# creating_window
screen_width = 500
screen_height = 600
gameWindow = pygame.display.set_mode((screen_width, screen_height))


# Game title
pygame.display.set_caption("WELCOME to SNAKE GAME")
pygame.display.update()

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 25)

def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    gameWindow.blit(screen_text, (x, y))

def plot_snake(gameWindow, color, snk_list, snake_size ):
    for x, y in snk_list:
        pygame.draw.rect(gameWindow, color, (x,y, snake_size, snake_size))    
# welcome screen   
def welcome():
    # welcome img
    welcome_img = pygame.image.load("endIMG.jpg")
    welcome_img = pygame.transform.scale(welcome_img, (screen_width, screen_height)).convert_alpha()
    exit_game = False
    while not exit_game:
        gameWindow.blit(welcome_img, (0, 0))
        text_screen("WELCOME TO SNAKE GAME", white, 130, 100)
        text_screen("Press Space Bar To Play", white, 152, 130)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    mixer.music.load("backgroundMusic.mp3")
                    mixer.music.play(-1) 
                    gameLoop()
        pygame.display.update()
        clock.tick(60)
# gameLoop
def gameLoop():
    back_img = pygame.image.load("back3IMG.jpg")
    back_img = pygame.transform.scale(back_img, (screen_width, screen_height)).convert_alpha()
    score_img = pygame.image.load("scoreIMG.jpg")
    score_img = pygame.transform.scale(score_img, (screen_width, screen_height)).convert_alpha()

    # game specific variables
    exit_game = False
    game_over = False
    snake_x = 45
    snake_y = 45
    fps = 20
    # snake_size will define height and width of the snake
    snake_size = 10 
    velocity_x = 0
    velocity_y = 0
    snk_list = []
    snk_length = 1

    # check if highscore file exists
    if(not os.path.exists("highscore.txt")):
        with open("highscore.txt", "w") as f:
            f.write("0")
    # file will be read in string mood 
    with open("highscore.txt", "r") as f:
        highscore = f.read()

    # random number will define x,y coordinate of food.starting with 20 and ending/1.2 will never let the food appear in the border areas 
    food_x = random.randint(20, int(screen_width-20))
    food_y = random.randint(20, int(screen_height-20))
    score = 0
    initial_velocity = 5

    while not exit_game:
        if game_over:
            gameWindow.blit(score_img, (0,0))
            text_screen("Game Over! ", (0,45,18), screen_width-290, screen_height-480)
            text_screen("Press enter to play again" , (0,45,18), screen_width-330, screen_height-450)
            text_screen("Your Score: " + str(score) , (0,45,6), screen_width-300, screen_height-295)
            text_screen("High Score: " + str(highscore) , (0,45,6), screen_width-300, screen_height-140)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()
    
        else:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = initial_velocity
                        velocity_y = 0
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        velocity_x = -initial_velocity
                        velocity_y = 0
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        velocity_y = -initial_velocity
                        velocity_x = 0
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        velocity_y = initial_velocity
                        velocity_x = 0


            snake_x = snake_x + velocity_x
            snake_y = snake_y + velocity_y

            if abs(snake_x - food_x) <4 and abs(snake_y - food_y) <4:
                # pygame.mixer.music.load("pop.mp3")
                # pygame.mixer.music.play()
                # mixer.music.load("backgroundMusic.mp3")
                # mixer.music.play(-1) 
                eat_sound.play()
                score += 10
                food_x = random.randint(20, screen_width)
                food_y = random.randint(20, screen_height)
                snk_length += 5
                if score > int(highscore):
                    highscore = score
                    with open("highscore.txt", "w") as f:
                        f.write(str(highscore))

            gameWindow.blit(back_img, (0,0))
            text_screen("Score: " +str(score) + "  High Score: " +str(highscore),(white),5,10)
            pygame.draw.rect(gameWindow, red, (food_x, food_y, snake_size, snake_size))

            head = []
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)

            if len(snk_list) > snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over = True 
                mixer.music.stop()
                gameover_sound.play()

            if (snake_x < 0 or snake_x > screen_width or snake_y < 0 or snake_y > screen_height):
                    game_over = True
                    mixer.music.stop()
                    gameover_sound.play()

            plot_snake(gameWindow, green, snk_list, snake_size )  
        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()  

welcome()     