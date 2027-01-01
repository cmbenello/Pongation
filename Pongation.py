import random
from tkinter import HORIZONTAL
import pygame
import math
pygame.init()

#Create some common colors
WHITE = (255,255,255)
GREY = (20,20,20)
BLACK = (0,0,0)
PURPLE = (100,0,100)
RED = (255,0,0)
BLUE = (0,0,255)
Wall_Color = WHITE
Ball_Color = Wall_Color
Background_Color = BLACK


#Set up the Screen
size = (1512,982) #Mac screen size
#size = (1000, 800)
screen = pygame.display.set_mode(size)

pygame.display.set_caption("Pongation")

done = False
maze_completed = False 

clock = pygame.time.Clock()

width = 75
shift = 1 #The area of the side that is empty
cols = int(size[0] / width - shift)
rows = int(size[1] / width - shift)


girth = 5 #Thickness of the llines
length = width + girth / 2
walls_list = [[],[]] #Horizontal walls, vertial walls

stack = []


#Intialise some information about the balls

ball_size = width/4
ball_list = [] # A list of all the balls in the form, [ball, speed_x, speed_y, last_hit_x, last_hit_y,[angle, position], distance]
ball_speed = 15
number_of_balls = 360 #Number of balls at each spawn point
spawn_points = 3
escaped_counter = 0  # Number of balls that have escaped
first_escaped = 0
first_distance = 0

for i in range(number_of_balls): #A simple thing is just to shoot each ball at a degree
    for x in range(1, spawn_points + 1):
        for y in range(1, spawn_points + 1):
            ball_i = pygame.Rect(x * width / (2 * spawn_points),
                y * width / (2 * spawn_points), ball_size, ball_size)
            angle = 2 * i * math.pi / number_of_balls 
            if angle % 0.5 != 0.0:
                ball_list.append([ball_i, 
                    ball_speed * math.cos(angle), 
                    ball_speed * math.sin(angle),
                    False, False,
                    [x * width / (2 * spawn_points),
                    y * width / (2 * spawn_points), angle],
                     0])
    
def ball_movement():
    global ball_list, escaped_counter, first_escaped, first_distance
    walls = walls_list[0] + walls_list[1]
    for ball in ball_list:
        step_x, step_y = round(ball[1]), round(ball[2])
        moved = ball[0].move(step_x, step_y)
        if moved.collidelist(walls) != -1:
            # A wall is in the way: try each direction on its own and turn back in the
            # one it blocks. A ball is never inside a wall, so it can't get through one.
            moved = ball[0].move(step_x, 0)
            if moved.collidelist(walls) != -1:
                moved = ball[0]
                ball[1] *= -1
            if moved.move(0, step_y).collidelist(walls) == -1:
                moved = moved.move(0, step_y)
            else:
                ball[2] *= -1
        ball[6] += math.dist(ball[0].topleft, moved.topleft)
        ball[0].topleft = moved.topleft

        if ball[0].x > size[0] or ball[0].y > size[1]:
            escaped_counter += 1
            # The first ball out doesn't always have the shortest way
            if not first_escaped or ball[6] < first_distance:
                first_escaped = True
                first_distance = ball[6]
    ball_list = [b for b in ball_list if b[0].x <= size[0] and b[0].y <= size[1]]

def ball_movement2():
    global ball_list, grid, first_escaped
    ball = ball_list[first_escaped]
        
        



class Cell():
    def __init__(self,x,y):
        global width
        self.x =  x * width
        self.y =  y * width
        
        self.visited = False
        self.current = False
        
        self.walls = [True,True,True,True] # top , right , bottom , left
        
        # neighbors
        self.neighbors = []
        
        self.top = 0
        self.right = 0
        self.bottom = 0
        self.left = 0
        
        self.next_cell = 0
    
    def draw(self):
        '''if self.current:
            pygame.draw.rect(screen,RED,(self.x,self.y,width,width))'''
        if self.walls[0]:
            pygame.draw.line(screen,Wall_Color,(self.x,self.y),((self.x + width),self.y),girth) # top
        if self.walls[1]:
            pygame.draw.line(screen,Wall_Color,((self.x + width),self.y),((self.x + width),(self.y + width)),girth) # right
        if self.walls[2] and not (self.x == (cols- 1) * width and self.y == (rows - 1) * width):
            pygame.draw.line(screen,Wall_Color,((self.x + width),(self.y + width)),(self.x,(self.y + width)),girth) # bottom
        if self.walls[3]:
            pygame.draw.line(screen,Wall_Color,(self.x,(self.y + width)),(self.x,self.y),girth) # left
    
    def rect_list(self):
        global walls_list
        if self.walls[0]:
            walls_list[0].append(pygame.Rect(self.x, self.y,width,girth)) #top
        if self.walls[1]:
            walls_list[1].append(pygame.Rect(self.x + width, self.y, girth, width)) #right
        if self.walls[2] and not (self.x == (cols- 1) * width and self.y == (rows - 1) * width):
            walls_list[0].append(pygame.Rect(self.x, self.y +  width, width, girth)) #bottom
        if self.walls[3]:
            walls_list[1].append(pygame.Rect(self.x,self.y, girth, width)) #left
    
    def checkNeighbors(self):
        if int(self.y / width) - 1 >= 0:
            self.top = grid[int(self.y / width) - 1][int(self.x / width)]
        if int(self.x / width) + 1 <= cols - 1:
            self.right = grid[int(self.y / width)][int(self.x / width) + 1]
        if int(self.y / width) + 1 <= rows - 1:
            self.bottom = grid[int(self.y / width) + 1][int(self.x / width)]
        if int(self.x / width) - 1 >= 0:
            self.left = grid[int(self.y / width)][int(self.x / width) - 1]
        
        if self.top != 0:
            if self.top.visited == False:
                self.neighbors.append(self.top)
        if self.right != 0:
            if self.right.visited == False:
                self.neighbors.append(self.right)
        if self.bottom != 0:
            if self.bottom.visited == False:
                self.neighbors.append(self.bottom)
        if self.left != 0:
            if self.left.visited == False:
                self.neighbors.append(self.left)
        
        if len(self.neighbors) > 0:
            self.next_cell = self.neighbors[random.randrange(0,len(self.neighbors))]
            return self.next_cell
        else:
            return False

def removeWalls(current_cell,next_cell):
    x = int(current_cell.x / width) - int(next_cell.x / width)
    y = int(current_cell.y / width) - int(next_cell.y / width)
    if x == -1: # right of current
        current_cell.walls[1] = False
        next_cell.walls[3] = False
    elif x == 1: # left of current
        current_cell.walls[3] = False
        next_cell.walls[1] = False
    elif y == -1: # bottom of current
        current_cell.walls[2] = False
        next_cell.walls[0] = False
    elif y == 1: # top of current
        current_cell.walls[0] = False
        next_cell.walls[2] = False


grid = []

for y in range(rows):
    grid.append([])
    for x in range(cols):
        grid[y].append(Cell(x,y))

current_cell = grid[0][0]
next_cell = 0

# -------- Main Program Loop -----------
while not done:
    # --- Main event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill(Background_Color)
    for y in range(rows):
        for x in range(cols):
            grid[y][x].draw()

    if not maze_completed: # while for fast, if for animation
        current_cell.visited = True
        current_cell.current = True



        next_cell = current_cell.checkNeighbors()
        if next_cell != False:
            current_cell.neighbors = []
            
            stack.append(current_cell)
            
            removeWalls(current_cell,next_cell)
            
            current_cell.current = False
            
            current_cell = next_cell

        elif len(stack) > 0:
            current_cell.current = False
            current_cell = stack.pop()

        elif len(stack) == 0: #Finished creating the maze
            for y in range(rows):
                for x in range(cols):
                    grid[y][x].rect_list()
            maze_completed = True

    else:
        font = pygame.font.SysFont('gabriola', 50)
        escaped_text = font.render('Balls Escaped: ' + str(escaped_counter), False, Wall_Color)
        screen.blit(escaped_text,(width,(rows + 0.1) * width))
        if first_escaped:
            distance_text = font.render('Shortest distance travelled: ' + \
                str(int(first_distance)), False, Wall_Color)
            screen.blit(distance_text,(width,(rows + 0.55) * width))
        ball_movement()
        for ball in ball_list:
            pygame.draw.ellipse(screen, Ball_Color, ball[0])

    pygame.display.flip()
    
    clock.tick(1000)


pygame.quit()