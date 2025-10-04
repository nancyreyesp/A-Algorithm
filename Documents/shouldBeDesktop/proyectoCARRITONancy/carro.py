from cmath import sqrt
from dis import dis
import pygame
from pygame.locals import *

# Cargamos las bibliotecas de OpenGL
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

import random
import math
import numpy as np

Xpc = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 
-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1, 
-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 2, 
-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 3, 
-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 4]

Ypc = [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 0, 
-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 1, 
-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 2]

controlMatrix = [
    [10, 10, 0, 20, 30, 0],
    [40, 40, 20, 10, 30, 0],
    [50, 0, 60, 0, 60 , 0],
    [0, 0, 0, 0, 0, 0]
]

def vector_to_degrees(vector):
    x, y = vector
    angle_rad = math.atan2(y, x)  # returns angle in radians from x-axis
    angle_deg = math.degrees(angle_rad)  # convert to degrees
    angle_deg = (angle_deg + 360) % 360  # normalize to [0, 360)
    return angle_deg

class Carro():
    def __init__(self, op, esc, pos, dir, auto):
        self.points = np.array([[-4.0,-2.0,1.0], [4.0,-2.0,1.0], [4.0,2.0,1.0], [-4.0,2.0,1.0]])
        self.wheels = np.array([ 
            [-4.0, -3.0, 1.0], [-2.5, -3.0, 1.0], [-2.5, -3.5, 1.0], [-4.0, -3.5, 1.0],  
            [1.5, -3.0, 1.0], [3.0, -3.0, 1.0], [3.0, -3.5, 1.0], [1.5, -3.5, 1.0],  
            [-4.0, 3.0, 1.0], [-2.5, 3.0, 1.0], [-2.5, 3.5, 1.0], [-4.0, 3.5, 1.0],  
            [1.5, 3.0, 1.0], [3.0, 3.0, 1.0], [3.0, 3.5, 1.0], [1.5, 3.5, 1.0]  
        ])
        self.opera = op
        self.auto = auto
        if self.auto:
            self.speed = 1
        else:
            self.speed = 2
            self.normalSpeed = 2
        self.escala = esc
        self.stack = []
        self.pos = pos
        self.dir = dir
        self.deg = 0.0
        self.target_rot = vector_to_degrees(self.dir)
        self.avance_rot = 0.0
        self.paso = 5.0
        self.rot = False
        self.inter = 0
        self.avanza = True
        self.choices = ["fwd", "L", "R"]
        self.locked = False
        
        self.rotIzq = {
            (1, 0): (0, 1),
            (0, 1): (-1, 0),
            (-1, 0): (0, -1),
            (0, -1): (1, 0)
        }

        self.rotDer = {
            (0, -1): (-1, 0),
            (-1, 0): (0, 1),
            (0, 1): (1, 0),
            (1, 0): (0, -1)

        }
              
        
                
    def render(self):
        self.opera.push()
        glColor3f(0.0,1.0,0.0)
        self.opera.translate(self.pos[0], self.pos[1])
        self.opera.rotate(self.deg)
        self.opera.scale(self.escala, self.escala) # x2 - x3
        pointsR = self.opera.mult_Points(self.points) 
        wheelsR = self.opera.mult_Points(self.wheels)
        glBegin(GL_QUADS)
        glVertex2f(pointsR[0][0], pointsR[0][1])
        glVertex2f(pointsR[1][0], pointsR[1][1])
        glVertex2f(pointsR[2][0], pointsR[2][1])
        glVertex2f(pointsR[3][0], pointsR[3][1])
        glEnd()           
        glColor3f(1.0, 0.0, 0.0) 
        glBegin(GL_QUADS)
        for i in range(0, len(wheelsR), 4):
            glVertex2f(wheelsR[i][0], wheelsR[i][1])
            glVertex2f(wheelsR[i+1][0], wheelsR[i+1][1])
            glVertex2f(wheelsR[i+2][0], wheelsR[i+2][1])
            glVertex2f(wheelsR[i+3][0], wheelsR[i+3][1])
        glEnd()
        self.opera.pop() 
    
    def allowedFwd(self):
        if self.inter == 20 and self.dir == (1,0):
            return True
        elif self.inter == 20 and self.dir == (0,1):
            return True
        elif self.inter == 30 and self.dir == (0,1):
            return True
        elif self.inter == 60 and self.dir == (-1,0):
            return True
        elif self.inter == 50 and self.dir == (0,-1):
            return True
        elif self.inter == 40 and self.dir == (0,-1):
            return True
        elif self.inter == 40 and self.dir == (1,0):
            return True
        elif self.inter == 10 and self.dir == (1,0):
            return True
        elif self.inter == 0:
            return True
        return False



    def allowedTurnIzq(self):
        if self.inter == 20 and self.dir == (1,0):
            return True
        elif self.inter == 30 and self.dir == (1,0):
            return True
        elif self.inter == 60 and self.dir == (0,1):
            return True
        elif self.inter == 50 and self.dir == (-1,0):
            return True    
        elif self.inter == 40 and self.dir == (0,-1):
            return True
        elif self.inter == 10 and self.dir == (0,-1):
            return True
        return False

    def allowedTurnDer(self):
        if self.inter == 40 and self.dir == (1,0):
            return True
        if self.inter == 10 and self.dir == (0,1):
            return True
        return False

    def checkCol(self, carsList):
        for i in carsList:
            if i != self:
                dist = math.sqrt((i.pos[0] - self.pos[0])**2 + (i.pos[1] - self.pos[1])**2)

                if dist < 70:
                    self.avanza = False
                    self.locked = True

    def rotation(self, char_dir):
        if self.target_rot == 0:
            if char_dir == 'R' and self.inter and self.allowedTurnDer():
                self.target_rot = -90
                self.dir = self.rotDer[self.dir]
                
            if char_dir == 'L' and self.inter and self.allowedTurnIzq():
                self.target_rot = 90
                self.dir = self.rotIzq[self.dir]
                
    def update(self):
        if self.pos[0] > 400:
            self.pos[0] = 400
        if self.pos[0] < -400:
            self.pos[0] = -400

        if self.pos[1] > 400:
            self.pos[1] = 400
        if self.pos[1] < -400:
            self.pos[1] = -400

        
        self.inter = controlMatrix[Ypc[int(self.pos[1])+450-1]][Xpc[int(self.pos[0])+450-1]]
        #print(self.inter)
        self.pos[0] = int(self.pos[0])
        self.pos[1] = int(self.pos[1])
        #print(self.dir, self.inter, self.pos)

        if self.inter != 0:
            self.avanza = False

            if self.auto:
                random.shuffle(self.choices)
                for i in self.choices:
                    if i == "fwd" and self.allowedFwd():
                        self.avanza = True
                        break
                    elif i == "L" and self.allowedTurnIzq():
                        self.rotation("L")
                        self.avanza = True
                        break
                    elif i == "R" and self.allowedTurnDer():
                        self.rotation("R")
                        self.avanza = True
                    #else:
                        #print("Se intentó hacer", i, "Pero no se pudo")
                #print(i)


            
        if self.avanza:
            self.fwd()

        if self.target_rot < 0:
            self.deg -= self.paso
            self.target_rot += self.paso
                
        if self.target_rot > 0:
            self.deg += self.paso
            self.target_rot -= self.paso
        
        if self.target_rot == 0:
            self.deg = round(self.deg)
             
    def fwd(self):
        if self.target_rot == 0 and self.allowedFwd():
            rad = math.radians(self.deg)
            self.pos[0] += self.speed * math.cos(rad)
            self.pos[1] += self.speed * math.sin(rad)   


    def bwd(self):
        if self.target_rot == 0:
            rad = math.radians(self.deg)
            self.pos[0] -= self.speed * math.cos(rad)
            self.pos[1] -= self.speed * math.sin(rad)   
      