import pgzrun
import random

WIDTH=500
HEIGHT=500

message=""

#creating Actor
alien=Actor("alien")
alien.pos=(250,250)

def jump():
    alien.x=random.randint(20,420)
    alien.y=random.randint(20,420)

def on_mouse_down(pos):
    global message
    if alien.collidepoint(pos):
        message="You hit the target"
        jump()
    else:
        message=""



def draw():
    global message
    screen.clear()
    screen.fill("blue")
    alien.draw()
    screen.draw.text(message,center=(300,50),fontsize=35)



pgzrun.go()
