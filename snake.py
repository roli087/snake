import tkinter
import random

rows = 20
cols = 20
tile_size = 25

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
speedX = 0
speedY = 0

def change_direction(e):
    #print(e)
    global speedX, speedY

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
    global snake

    snake.x = snake.x + speedX*tile_size
    snake.y = snake.y + speedY*tile_size

def draw():
    global snake, food
    move()

    canvas.delete("all")

    #draw food
    canvas.create_rectangle(food.x, food.y, food.x + tile_size, food.y + tile_size, fill="red")

    #draw snake
    canvas.create_rectangle(snake.x, snake.y, snake.x + tile_size, snake.y + tile_size, fill="white")

    window.after(300, draw)

draw()

window.bind("<KeyPress>", change_direction)
window.mainloop()