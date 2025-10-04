import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

from opMat import OpMat
from carro import Carro


opera = OpMat()
c1 = Carro(opera, 8, [0,0], (1,0), False)
c2 = Carro(opera, 8, [199,0], (1, 0), True)
c3 = Carro(opera, 8, [380,0], (1, 0), True)
c4 = Carro(opera, 8, [400,380], (0, 1), True)
c5 = Carro(opera, 8, [0,399], (0,1), True)
c6 = Carro(opera, 8, [-399,400], (-1,0), True)
c7 = Carro(opera, 8, [-400,0], (1, 0), True)
c8 = Carro(opera, 8, [-400,-400], (1, 0), True)
c9 = Carro(opera, 8, [-200,-400], (1, 0), True)
c10 = Carro(opera, 8, [180,-400], (1,0), True)

coches = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]

"""
[200, 0]
[400, 0]
[400, 400]
[0, 400]
[-400, 400]
[-400, 0]
[-400, -400]
[-200, -400]
[200, -400]

Intersecciones:
[-400,400]
[0, 400]    
[400,400]   
[-400, 0]   
[-200, 0]   
[200, 0]    
[400, 0]    
[-400, -400]
[-200, -400]
[200, -400] 
[400,-400] 

[0,800]
[400,800]
[800,800]
[0,400]
[200, 400]
[400,400]
[600, 400]
[800,400]
[0,0]
[200, 0]
[600, 0]
[800 ,0]

[200, 0]
[400, 0]
[400, 400]
[0, 400]
[-400, 400]
[-400, 0]
[-400, -400]
[-200, -400]
[200, -400]


"""

pygame.init()

screen_width = 900
screen_height = 900

    #Variables para dibujar los ejes del sistema
X_MIN=-450
X_MAX=450
Y_MIN=-450
Y_MAX=450
    

def Axis():
    glShadeModel(GL_FLAT)
    glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
    glLineWidth(3.0)
    #X axis in red
    glColor3f(1.0,0.0,0.0)
    glBegin(GL_LINES)
    glVertex2f(X_MIN,0.0)
    glVertex2f(X_MAX,0.0)
    glEnd()
    #Y axis in green
    glColor3f(0.0,1.0,0.0)
    glBegin(GL_LINES)
    glVertex2f(0.0,Y_MIN)
    glVertex2f(0.0,Y_MAX)
    glEnd()
    glLineWidth(1.0)

def Tablero():
    glShadeModel(GL_FLAT)
    glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
    glLineWidth(3.0)
    glColor3f(1.0,1.0,1.0)

    glBegin(GL_LINES)
    glVertex2f(X_MIN+50,0.0)
    glVertex2f(X_MAX-50,0.0)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(0.0,0)
    glVertex2f(0.0,Y_MAX-50)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(X_MIN+50,Y_MAX-50)
    glVertex2f(X_MAX-50,Y_MAX-50)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(X_MIN+50,Y_MIN+50)
    glVertex2f(X_MAX-50,Y_MIN+50)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(X_MIN+50,Y_MAX-50)
    glVertex2f(X_MIN+50,Y_MIN+50)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f(X_MAX-50,Y_MAX-50)
    glVertex2f(X_MAX-50,Y_MIN+50)
    glEnd()    
    
    glBegin(GL_LINES)
    glVertex2f((X_MIN+50)/2,Y_MIN+50)
    glVertex2f((X_MIN+50)/2,0)
    glEnd()

    glBegin(GL_LINES)
    glVertex2f((X_MAX-50)/2,Y_MIN+50)
    glVertex2f((X_MAX-50)/2,0)
    glEnd()

    glLineWidth(1.0)
        
screen = pygame.display.set_mode(
    (screen_width, screen_height), DOUBLEBUF | OPENGL)
pygame.display.set_caption("OpenGL: ejes 3D")

def init():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-450,450,-450,450)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glClearColor(0,0,0,0)
    glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)



def display():
    for i in coches:
        i.render()
        i.update()
        i.checkCol(coches)

    # main program
init()
opera.loadId()
done = False
while not done:
    keys = pygame.key.get_pressed()
    print(c1.pos)
        
    if keys[K_UP]:
        if not c1.avanza and not c1.locked:
            c1.avanza = True
            c1.fwd()
                
    if keys[K_LEFT]:  
        c1.rotation('L')
                
    if keys[K_RIGHT]:
        c1.rotation('R')

    if keys[K_SPACE]:
        c1.speed = c1.normalSpeed/2
    else:
        c1.speed = c1.normalSpeed
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    glClear(GL_COLOR_BUFFER_BIT)
    #Axis()
    Tablero()
    display()
    pygame.display.flip()
    pygame.time.wait(10)

pygame.quit()