from pico2d import *
import math

open_canvas()

gras = load_image('grass.png')
boy = load_image('character.png')

def move_top():
    for x in range(780, 20, -10):  # x값을 800->780, 0->20으로 수정
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(x, 550)
        delay(0.05)
    pass

def move_left():
    for y in range(550, 90, -10):
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(20, y)  # x값을 0 -> 20으로 수정
        delay(0.05)
    pass

def move_bottom():
    for x in range(20, 780, 10):  # x값을 0~800 -> 20~780으로 수정
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(x, 90)
        delay(0.05)
    pass

def move_right():
    for y in range(90, 550, 10):
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(780, y)  # x값을 760 -> 780으로 수정
        delay(0.05)
    pass

def move_rectangle():
    move_top()
    move_left()
    move_bottom()
    move_right()
    pass

def move_circle():
    r = 200
    for deg in range(360, 0, -5):  # 360~0도 감소 방향(시계방향)
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(x, y)
        delay(0.05)
    pass

def move_triangle():
    ax, ay = 200, 90
    bx, by = 600, 90
    cx, cy = 400, 90 + int((math.sqrt(3)/2)*400)
    steps = 80
    # 1. 밑변: A -> B
    for i in range(steps + 1):
        x = ax + (bx - ax) * i / steps
        y = ay + (by - ay) * i / steps
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(x, y)
        delay(0.05)
    # 2. 오른쪽 변: B -> C
    for i in range(steps + 1):
        x = bx + (cx - bx) * i / steps
        y = by + (cy - by) * i / steps
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(x, y)
        delay(0.05)
    # 3. 왼쪽 변: C -> A
    for i in range(steps + 1):
        x = cx + (ax - cx) * i / steps
        y = cy + (ay - cy) * i / steps
        clear_canvas_now()
        gras.draw_now(400, 30)
        boy.draw_now(x, y)
        delay(0.05)
    pass

while True:
    move_rectangle()
    move_circle()
    move_triangle()
    pass

close_canvas()
