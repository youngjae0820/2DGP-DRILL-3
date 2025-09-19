from pico2d import *


open_canvas()

boy = load_image('character.png')
grass = load_image('grass.png')

def move_top():
    print('Moving top')
    for x in range(780, 20, -10):
        grass.draw_now(400, 30)
        draw_boy(x, 560)
        delay(0.05)
    pass

def move_right():
    print('Moving right')
    for y in range(90, 550, 10):
        grass.draw_now(400, 30)
        draw_boy(780, y)
        delay(0.05)
    pass

def move_bottom(start, end):
    print('Moving bottom')
    for x in range(start, end, 10):
        grass.draw_now(400, 30)
        draw_boy(x, 90)
        delay(0.05)
    pass

def move_left():
    print('Moving left')
    for y in range(550, 90, -10):
        grass.draw_now(400, 30)
        draw_boy(20, y)
        delay(0.05)
    pass


def move_rectangle():
    print("Move Rectangle")
    move_top()
    move_left()
    move_bottom(20, 780)
    move_right()
    pass



def move_circle():
    print("Move Circle")
    r = 200
    for deg in range(0,-360,-5):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        grass.draw_now(400, 30)
        draw_boy(x, y)
        delay(0.05)
        pass

def move_triangle():
    grass.draw_now(400, 30)
    move_bottom(200, 600) #삼각형 밑변
    delay(0.05)
    # 삼각형 오른쪽변
    x, y = 600, 90
    for i in range(0, 200, 5):
        grass.draw_now(400, 30)
        draw_boy(x - i, y + 2 * i)
        delay(0.05)
    # 삼각형 왼쪽변
    x, y = 400, 490
    for i in range(0, 200, 5):
        grass.draw_now(400, 30)
        draw_boy(x - i, y - 2 * i)
        delay(0.05)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.05)


while True:
    move_rectangle()
    move_circle()
    move_triangle()
    pass


close_canvas()
