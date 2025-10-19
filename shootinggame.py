import pgzrun,random
WIDTH,HEIGHT=500,500
TITLE="Shooting game"
creeper=Actor("creeper2.png")
creeper.pos=random.randint(50,450),random.randint(50,450)

def draw():
    screen.clear()
    creeper.draw()

def on_mouse_down(pos):
    print (pos)
    if creeper.collidepoint(pos):

       creeper.pos=random.randint(50,450),random.randint(50,450)





pgzrun.go()
