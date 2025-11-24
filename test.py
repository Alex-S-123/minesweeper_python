#---Импортируем библиотеку pygame---
import pygame
from random import randint


def generate_field(w, h, m, x0, y0):
    field = []
    for i in range(w):
        field.append([0]*h)
    while(m > 0):
        x = randint(0, w-1)
        y = randint(0, h-1)
        if(field[x][y] == 0 and ((abs(x-x0) + abs(y - y0)) >3)):
            m -= 1
            field[x][y] = -1
    for i in range(w):
        for j in range(h):
            if field[i][j] != -1:
                if i > 0 and j > 0 and field[i-1][j-1] == -1: field[i][j]+=1
                if i > 0 and field[i-1][j] == -1: field[i][j]+=1
                if i > 0 and j < h-1 and field[i-1][j+1] == -1: field[i][j]+=1
                if j > 0 and field[i][j-1] == -1: field[i][j]+=1
                if j < h-1 and field[i][j+1] == -1: field[i][j]+=1
                if i < w-1 and j > 0 and field[i+1][j-1] == -1: field[i][j]+=1
                if i < w-1  and field[i+1][j] == -1: field[i][j]+=1
                if i < w-1 and j < h-1 and field[i+1][j+1] == -1: field[i][j]+=1
    return field

def open_cell(x, y, field, mask):
    if mask[x][y] != 0:
        return 1
    mask[x][y] = 1
    if field[x][y] == -1:
        return 0 #end of game
    w = len(field)
    h = len(field[0])
    if field[x][y] == 0:
        if x > 0 and y > 0 and mask[x-1][y-1] == 0: open_cell(x-1, y-1, field, mask)
        if x > 0 and mask[x-1][y] == 0: open_cell(x-1, y, field, mask)
        if x > 0 and y < h-1 and mask[x-1][y+1] == 0: open_cell(x-1, y+1, field, mask)
        if y > 0 and mask[x][y-1] == 0: open_cell(x, y-1, field, mask)
        if y < h-1 and mask[x][y+1] == 0: open_cell(x, y+1, field, mask)
        if x < w-1 and y > 0 and mask[x+1][y-1] == 0: open_cell(x+1, y-1, field, mask)
        if x < w-1 and mask[x+1][y] == 0: open_cell(x+1, y, field, mask)
        if x < w-1 and y < h-1 and mask[x+1][y+1] == 0: open_cell(x+1, y+1, field, mask)
    return 1


pygame.init()
WIDTH = 20
HIGHT = 20
MINES = 50
font = pygame.font.Font(None, 36)

win = False
first_move = True
is_in_game = True
counter = 0
seconds = 0
flags = MINES
mask = []
field = generate_field(WIDTH, HIGHT, MINES, WIDTH//2, HIGHT//2)
for i in range(WIDTH):
    mask.append([0]*HIGHT)

screen = pygame.display.set_mode((20+WIDTH*40, 70+HIGHT*40))
clock = pygame.time.Clock()
#---Главный игровой цикл---
run = True
screen.fill((200, 200, 200))
num_image = pygame.image.load("Numbers_new.bmp")
cell_image = pygame.image.load("ButtonTypes.bmp")
while run:
    clock.tick(30)
    if(is_in_game): counter += 1
    if(counter == 30):
        counter = 0
        seconds += 1
        seconds = seconds%1000
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        """if e.type == pygame.KEYDOWN:
            my_key = e.key
            my_mod = e.mod
            print(f"Нажата клавиша: {pygame.key.name(my_key)}")
            print(f"Модификатор: {my_mod}")"""
        if e.type == pygame.MOUSEBUTTONDOWN and is_in_game:
            pos = e.pos
            button = e.button #1-left    3-right
            y = (pos[0]-10)//40
            x = (pos[1]-40)//40
            if x >= 0 and x < WIDTH and y >= 0 and y < HIGHT:
                if button == 1 and mask[x][y] == 0:
                    if first_move:
                        first_move = False
                        field = generate_field(WIDTH, HIGHT, MINES, x, y)
                    if open_cell(x, y, field, mask) == 0:
                        is_in_game = False #game over

                elif button == 3:
                    if mask[x][y] == 0 and flags > 0:
                        mask[x][y] = -1
                        flags -= 1
                    elif mask[x][y] == -1:
                        mask[x][y] = 0
                        flags += 1
        elif e.type == pygame.MOUSEBUTTONDOWN and not is_in_game:
            first_move = True
            is_in_game = True
            counter = 0
            seconds = 0
            flags = MINES
            mask = []
            win = False
            field = []
            for i in range(WIDTH):
                mask.append([0]*HIGHT)

    su = 0
    for i in mask:
        su += i.count(1)
    if su == WIDTH*HIGHT - MINES:
        is_in_game = False #winner
        win = True

    for i in range(HIGHT):
        for j in range(WIDTH):
            if(is_in_game):
                if mask[i][j] == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 40, 40, 40))
                elif mask[i][j] == 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 0, 40, 40))
                elif mask[i][j] == 1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 15*40-field[i][j]*40, 40, 40))
            else:
                if mask[i][j] == 0:
                    if field[i][j] == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200, 40, 40))
                    if field[i][j] >= 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 15*40-field[i][j]*40, 40, 40))
                elif mask[i][j] == -1:
                    if field[i][j] == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200, 40, 40))
                    if field[i][j] >= 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200-40, 40, 40))
                elif mask[i][j] == 1:
                    if field[i][j] == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200-80, 40, 40))
                    if field[i][j] >= 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 15*40-field[i][j]*40, 40, 40))
    #drawing timer
    screen.blit(num_image, (WIDTH*40 - 80, 10), (0, 40*11-40*(seconds//100), 25, 40))
    screen.blit(num_image, (WIDTH*40 - 80+25, 10), (0, 40*11-40*((seconds//10)%10), 25, 40))
    screen.blit(num_image, (WIDTH*40 - 80+50, 10), (0, 40*11-40*(seconds%10), 25, 40))
    #drawing available flags
    screen.blit(num_image, (20, 10), (0, 40*11-40*(flags//100), 25, 40))
    screen.blit(num_image, (20+25, 10), (0, 40*11-40*((flags//10)%10), 25, 40))
    screen.blit(num_image, (20+50, 10), (0, 40*11-40*(flags%10), 25, 40))

    if not is_in_game:
        if win:
            tx = font.render("Win", True, (0, 0, 0))
            screen.blit(tx, (WIDTH*20, 20))
        else:
            tx = font.render("Loose", True, (0, 0, 0))
            screen.blit(tx, (WIDTH*20-20, 20))
    else:
        pygame.draw.rect(screen, (200, 200, 200), (WIDTH*20-20, 20, 40*3, 40))

    pygame.display.flip()

pygame.quit()