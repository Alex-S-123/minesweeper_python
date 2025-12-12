import pygame
from random import randint


class cell_unit():
    def __init__(self, x, y):
        self.x = x
        self.y = y #for drawing and identifying clicks
        self.n = 0
        self.mask = 0
        self.neighbors = []
    
    def add_neighbor(self, ne):
        self.neighbors.append(ne)

    def get_n(self):
        return self.n
    
    def get_mask(self):
        return self.mask
    
    def set_n(self, n):
        self.n = n

    def update_n(self):
        if self.n == -1:
            return
        self.n = 0
        for x in self.neighbors:
            if x.get_n() == -1:
                self.n += 1
    
    def get_coords(self):
        return [self.x, self.y]
    
    def toggle_flag(self):
        global flags
        if self.mask == 0 and flags > 0:
            self.mask = -1
            flags -= 1
        elif self.mask == -1:
            self.mask = 0
            flags += 1
    
    def open_cell(self):
        global to_win
        if self.mask != 0:
            return 1
        self.mask = 1
        if self.n == -1:
            return 0
        
        to_win -= 1
        if self.n == 0:
            for x in self.neighbors:
                x.open_cell()
        return 1
    
    def reset(self):
        self.mask = 0
        self.n = 0


def generate_field(m, x0, y0, field): 
    
    while(m > 0):
        x = randint(0, WIDTH-1)
        y = randint(0, HIGHT-1)
        curr = 0
        for xc in field:
            if xc.get_coords() == [x, y]:
                curr = xc
                break
        if(curr.get_n() == 0 and ((abs(x-x0) + abs(y - y0)) >3)):
            m -= 1
            curr.set_n(-1)
    for xc in field:
        xc.update_n()
    return field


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
to_win = WIDTH*HIGHT-MINES
field = []

for i in range(HIGHT):
    for j in range(WIDTH):
        field.append(cell_unit(j, i))

#making connections between neighbors
for i in range(HIGHT):
    for j in range(WIDTH):
        if i > 0 and j > 0: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i-1)-1+j])
        if i > 0: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i-1)+j])
        if i > 0 and j < WIDTH-1: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i-1)+1+j])
        if j > 0: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i)-1+j])
        if j < WIDTH-1: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i)+1+j])
        if i < HIGHT-1 and j > 0: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i+1)-1+j])
        if i < HIGHT-1: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i+1)+j])
        if i < HIGHT-1 and j < WIDTH-1: field[WIDTH*i+j].add_neighbor(field[WIDTH*(i+1)+1+j])


screen = pygame.display.set_mode((20+WIDTH*40, 70+HIGHT*40))
clock = pygame.time.Clock()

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
        if e.type == pygame.MOUSEBUTTONDOWN and is_in_game:
            pos = e.pos
            button = e.button #1-left    3-right
            y = (pos[0]-10)//40
            x = (pos[1]-40)//40
            if x >= 0 and x < WIDTH and y >= 0 and y < HIGHT:
                curr = 0
                for xc in field:
                    if xc.get_coords() == [x, y]:
                        curr = xc
                        break
                if button == 1:
                    if first_move:
                        first_move = False
                        generate_field(MINES, x, y, field)
                    if curr.open_cell() == 0:
                        is_in_game = False #game over

                elif button == 3:
                    curr.toggle_flag()

        elif e.type == pygame.MOUSEBUTTONDOWN and not is_in_game:
            first_move = True
            is_in_game = True
            counter = 0
            seconds = 0
            flags = MINES
            to_win = WIDTH*HIGHT-MINES

            win = False 
            for xc in field:
                xc.reset()

    if to_win <= 0:
        is_in_game = False #winner
        win = True

    for cu in field:
        i, j = cu.get_coords()
        if(is_in_game):
            if cu.get_mask() == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 40, 40, 40))
            elif cu.get_mask() == 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 0, 40, 40))
            elif cu.get_mask() == 1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 15*40-cu.get_n()*40, 40, 40))
        else:
            if cu.get_mask() == 0:
                if cu.get_n() == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200, 40, 40))
                if cu.get_n() >= 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 15*40-cu.get_n()*40, 40, 40))
            elif cu.get_mask() == -1:
                if cu.get_n() == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200, 40, 40))
                if cu.get_n() >= 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200-40, 40, 40))
            elif cu.get_mask() == 1:
                if cu.get_n() == -1: screen.blit(cell_image, (j*40+10, i*40+60), (0, 200-80, 40, 40))
                if cu.get_n() >= 0: screen.blit(cell_image, (j*40+10, i*40+60), (0, 15*40-cu.get_n()*40, 40, 40))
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