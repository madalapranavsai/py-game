import pygame
import random
import time
y = 5 #for visibility range of the maze
x=25
cell_length = 600 // x 
FIN_POS = [(x-2),(x-2)] 
ROWS,COLS = x , x 
def gridcreator():
    grid = [[1 for _ in range(COLS)] for _ in range(ROWS)]  # Initialize all cells as walls
    return grid
def recursive_backtracking(grid, row, col):
    grid[row][col] = 0  # intial cell as visited ( for visited 0 and non visited its 1)

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    random.shuffle(directions)

    for dr, dc in directions:
        new_row, new_col = row + dr * 2, col + dc * 2
        if 0 <= new_row < ROWS-1 and 0 <= new_col < COLS-1 and grid[new_row][new_col] == 1:
            grid[row + dr][col + dc] = 0  # to remove the wall 
            recursive_backtracking(grid, new_row, new_col)
def maze(screen,grid) :
        for row in range(player_pos[0]-y,min(player_pos[0]+y+1,ROWS)):
            for col in range(player_pos[1]-y,min(player_pos[1]+y+1,ROWS)):
                if grid[row][col] == 1:  # Draw walls
                    pygame.draw.rect(screen, "midnightblue", (row * cell_length, col * cell_length, cell_length, cell_length))           

pygame.init()
screen = pygame.display.set_mode((900,600)) #setting size of display
#different types of fonts
FONT = pygame.font.SysFont("Comic Sans MS",40)
FONT1 = pygame.font.SysFont("",100)
FONT2 = pygame.font.SysFont("Comic Sans MS",100)
FONT3 = pygame.font.SysFont("Comic Sans MS",60)
player_pos = [1,1] # this one is initial one
lives = 5 # initially player will have 5 lives if a collision happens then 1 live will be cut , when number of lives becomes 0 then game ends 
score = 0 # score initially
m=False #if the player move then this becomes true else this is false
color = "midnightblue"
selected_level = 1
MOVE_COOLDOWN = 200  # Cooldown time in milliseconds
last_move_time = 0  # Initialize last move time
#for background music
sound = pygame.mixer.Sound('sound.mp3')
channel = pygame.mixer.Channel(0)
channel.play(sound)
collision = pygame.mixer.Sound('coll.mp3')
tick = pygame.mixer.Sound('tick.mp3')
def home() :  #defining home screen
    screen.fill("ivory")
    t1= FONT.render("Press SPACE to Start",1,"midnightblue") # here 1 means true
    t2= FONT.render("Press ESC to Exit",1,"midnightblue")
    t3= FONT.render("Select Difficulty Level",1,"midnightblue")
    t4= FONT2.render("Maze Game",1,"midnightblue")
    t5= FONT.render("Press I for Instrutions Page",1,"midnightblue")
    screen.blit(t1,((screen.get_width()-t1.get_width())//2,450))
    screen.blit(t2,((screen.get_width()-t2.get_width())//2,550))
    screen.blit(t3,((screen.get_width()-t3.get_width())//2,200))
    screen.blit(t4,((screen.get_width()-t4.get_width())//2,50))
    screen.blit(t5,((screen.get_width()-t5.get_width())//2,350))
    for i in range(1, 4):
        color = "midnightblue" if i == selected_level else "gold"
        t5 = FONT.render(str(i),1,color)
        screen.blit(t5,((screen.get_width()*i // 2-t5.get_width())//2,275))

# instructions page
def instuctions() :
    instructions=pygame.transform.scale(pygame.image.load("Instructions.png"),(900,600))
    screen.blit(instructions,(0,0)) 
    
# game screen          
def game():
    screen.fill("ivory")
    recursive_backtracking(grid,1,1)
    maze(screen,grid)
    pygame.draw.rect(screen,"green",(FIN_POS[0]*cell_length ,FIN_POS[1]*cell_length , cell_length, cell_length))
    pygame.draw.circle(screen, "tomato", (player_pos[0]*cell_length + cell_length//2, player_pos[1]* cell_length + cell_length //2), cell_length//2)
    t1= FONT.render("Lives: "+ str(lives),1,"midnightblue")
    screen.blit(t1,((screen.get_width()+600-t1.get_width())//2,50))
    t2= FONT.render("Score: "+ str(score),1,"midnightblue")
    screen.blit(t2,((screen.get_width()+600-t2.get_width())//2,150))
    t3= FONT.render("Timer:"+str(r_time) ,1,color)
    screen.blit(t3,((screen.get_width()+600-t3.get_width())//2,250))

#screen when the game is completed 
def end():
    screen.fill("ivory")
    t1= FONT.render("Press SPACE to Play Again",1,"midnightblue")
    t2= FONT.render("Press ESC to Exit",1,"midnightblue")
    t3= FONT.render("Press M to Return to Main Menu",1,"midnightblue")
    t4= FONT1.render("Game Over",1,"midnightblue")
    t5= FONT.render("Score: "+ str(score),1,"midnightblue")
    t6= FONT3.render(str(loss_or_win),1,"midnightblue")
    screen.blit(t1,((screen.get_width()-t1.get_width())//2,325))
    screen.blit(t2,((screen.get_width()-t2.get_width())//2,525))
    screen.blit(t3,((screen.get_width()-t3.get_width())//2,425))
    screen.blit(t4,((screen.get_width()-t4.get_width())//2,25))
    screen.blit(t5,((screen.get_width()-t5.get_width())//2,225))
    screen.blit(t6,((screen.get_width()-t6.get_width())//2,125))
pygame.display.set_caption("Maze Game") #setting caption
currentscreen = home # initial screen
 
grid = gridcreator() #creating a grid
running = True
# Main game loop
while running:
    
    if not channel.get_busy():
        # Play the sound again
        channel.play(sound)

    
    for event in pygame.event.get() :
        if event.type == pygame.QUIT:
            running = False
    m= False
    keys = pygame.key.get_pressed() # to know which key is pressed
    if keys[pygame.K_ESCAPE] == True :
        running = False
    if currentscreen == home :
        if keys[pygame.K_SPACE] == True:
            currentscreen= game
            start_time = time.time()
        if keys[pygame.K_i] == True:
            currentscreen= instuctions    
        current_time = pygame.time.get_ticks()
        if current_time - last_move_time >= MOVE_COOLDOWN: #this is to make sure that the key doesn't take multiple number of clicks     
            if keys[pygame.K_LEFT] == True:
                selected_level = max(1, selected_level - 1)
                last_move_time = current_time
            elif keys[pygame.K_RIGHT] == True:
                selected_level = min(3, selected_level + 1)
                last_move_time = current_time
        if selected_level == 1 :
            t=90  
        if selected_level == 2 :
            t=60 
        if selected_level == 3 :
            t=45
    if currentscreen == instuctions :
        if keys[pygame.K_m] == True :
            currentscreen = home            
    if currentscreen == game :  
        elapsed_time = time.time() - start_time #time counted from when the game is started
        r_time = t-round(elapsed_time)  #remaining time
        current_time = pygame.time.get_ticks()
        if current_time - last_move_time >= MOVE_COOLDOWN:
            
            if keys[pygame.K_DOWN] == True   and player_pos[1] < ROWS  and grid[player_pos[0]][player_pos[1]+1] == 0 : 
                player_pos[1] = player_pos[1] + 1
                score = score +1
                m=True
                last_move_time = current_time
            elif keys[pygame.K_UP] == True and player_pos[1] > 1 and grid[player_pos[0]][player_pos[1]-1] == 0 :  
                player_pos[1] = player_pos[1] -1
                score = score +1
                m=True
                last_move_time = current_time
            elif keys[pygame.K_LEFT] ==True  and player_pos[0] > 1 and grid[player_pos[0]-1 ][player_pos[1] ] == 0 : 
                player_pos[0] = player_pos[0]-1
                score = score +1
                m=True
                last_move_time = current_time
            elif keys[pygame.K_RIGHT] == True  and player_pos[0] < COLS and grid[player_pos[0]+1][player_pos[1]] == 0 : 
                player_pos[0] = player_pos[0]+1
                score = score +1
                m=True
                last_move_time = current_time       
            if player_pos==FIN_POS :
                loss_or_win = "You Won"
                score = score + r_time + 3*lives #score
                currentscreen = end      
            #for collisions
            if keys[pygame.K_DOWN] == True and grid[player_pos[0]][player_pos[1]+1] == 1 and m==False : 
                lives = lives -1
                collision.play()
                last_move_time = current_time 
            if keys[pygame.K_UP] == True and grid[player_pos[0]][player_pos[1]-1] == 1 and m==False : 
                lives = lives -1
                collision.play()
                last_move_time = current_time 
            if keys[pygame.K_LEFT] == True and grid[player_pos[0]-1][player_pos[1]] == 1 and m==False : 
                lives = lives -1
                collision.play()
                last_move_time = current_time 
            if keys[pygame.K_RIGHT] == True and grid[player_pos[0]+1][player_pos[1]] == 1 and m==False : 
                lives = lives -1 
                collision.play()
                last_move_time = current_time   
            if lives == 0 :
                loss_or_win = "You Lost"
                currentscreen = end 
        if r_time <= 10 :
            color = "red" # for changing of colour timer for last 10 sec
            tick.play() #for music   
            if r_time == 0 :
                loss_or_win = "You Lost"
                currentscreen = end              
    if currentscreen == end :
        if keys[pygame.K_m] == True:
            currentscreen=home
        #here we too reset everything even grid also to make sure that we get different types of mazes every time
        if keys[pygame.K_SPACE] == True:
            start_time=time.time()
            currentscreen = game
            grid = [[1 for _ in range(COLS)] for _ in range(ROWS)]
            player_pos=[1,1]
            recursive_backtracking(grid,1,1)
            maze(screen,grid)
            score = 0
            lives = 5
    maze(screen,grid)
    currentscreen()
    pygame.display.update()    #updates the display
pygame.quit()
 