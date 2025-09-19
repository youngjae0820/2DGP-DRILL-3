from pico2d import *


open_canvas()

boy = load_image('character.png')

def move_top():
    print('Moving top')
    for x in range(780, 20, -10):
        draw_boy(x, 560)
    pass

def move_right():
    print('Moving right')
    for y in range(90, 550, 10):
        draw_boy(780, y)
    pass

def move_bottom():
    print('Moving bottom')
    for x in range(20, 780, 10):
        draw_boy(x, 90)
    pass

def move_left():
    print('Moving left')
    for y in range(550, 90, -10):
        draw_boy(20, y)
    pass


def move_rectangle():
    print("Move Rectangle")
    move_top()
    move_left()
    move_bottom()
    move_right()
    pass



def move_circle():
    print("Move Circle")
    r = 200
    for deg in range(0,360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
        pass

def move_triangle():
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)


while True:
    move_rectangle()
    move_circle()
    move_triangle()
    break
    pass


close_canvas()
