import tkinter
import random

rows = 20
cols = 20
tile_size = 25
over = False
score = 0
snake_body = []
speedX = 0
speedY = 0

window_heigth = tile_size * cols
window_width = tile_size * rows

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

#game window generation
window = tkinter.Tk()
window.title("Game")
window.resizable(False, False)

canvas = tkinter.Canvas(window, bg="black", height=window_heigth, width=window_width, borderwidth=0, highlightthickness=0)
canvas.pack()
window.update()

#center
WINDOW_HEIGTH = window.winfo_height()
WINDOW_WIDTH = window.winfo_width()
SCREEN_HEIGTH = window.winfo_screenheight()
SCREEN_WIDTH = window.winfo_screenwidth()

window_x = int((SCREEN_WIDTH/2)-(WINDOW_WIDTH/2))
window_y = int((SCREEN_HEIGTH/2)-(WINDOW_HEIGTH/2))

window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGTH}+{window_x}+{window_y}")

#start game
snake = Tile(9*tile_size, 9*tile_size)
food = Tile(9*tile_size, 14*tile_size)

def change_direction(e):
    #print(e)
    global speedX, speedY, over

    #stop
    if(over == True):
        return

    if(e.keysym == "Up" and speedY != 1):
        speedY = -1
        speedX = 0
    elif(e.keysym == "Right" and speedX != -1):
        speedY = 0
        speedX = 1
    elif(e.keysym == "Down" and speedY != -1):
        speedY = 1
        speedX = 0
    elif(e.keysym == "Left" and speedX != 1):
        speedY = 0
        speedX = -1

def move():
    global snake, food, snake_body, score, over
    #stop
    if(over == True):
       return
    
    #check if over
    if(snake.x < 0 or snake.x >= window_width or snake.y < 0 or snake.y >= window_heigth):
        over = True
        return

    for tile in snake_body:
        if(snake.x == tile.x and snake.y == tile.y):
            over = True
            return 0;
          
            
    
    #touch food
    if(snake.x == food.x and snake.y == food.y):
        snake_body.append(Tile(food.x, food.y))
        food.x = random.randint(0, cols-1)*tile_size
        food.y = random.randint(0, rows-1)*tile_size
        score+=1

    #update body
    for i in range(len(snake_body)-1, -1, -1):
        tile = snake_body[i]
        if(i == 0):
            tile.x = snake.x
            tile.y = snake.y
        else:
            prev_tile = snake_body[i-1]
            tile.x = prev_tile.x
            tile.y = prev_tile.y

    snake.x = snake.x + speedX*tile_size
    snake.y = snake.y + speedY*tile_size

def draw():
    global snake, food, score, over
    move()
    canvas.delete("all")

    #draw food
    canvas.create_rectangle(food.x, food.y, food.x + tile_size, food.y + tile_size, fill="red")

    #draw snake
    canvas.create_rectangle(snake.x, snake.y, snake.x + tile_size, snake.y + tile_size, fill="green")

    for tile in snake_body:
        canvas.create_rectangle(tile.x, tile.y, tile.x + tile_size, tile.y + tile_size, fill="lime green")

    #score
    canvas.create_text(25, 10, text=f"Score: {score}", fill="white", font="p 10")

    #death screen
    if(over):
        canvas.create_text(window_width/2, window_heigth/2, text=f"Bena vagy, score: {score}", fill="white", font="meow 25")

    window.after(200, draw)
draw()

window.bind("<KeyPress>", change_direction)
window.mainloop()
