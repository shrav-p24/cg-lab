import pygame
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import numpy as np
import math
import random

# Global variables for stars
stars = []

def init_stars(num_stars=500):
    global stars
    for _ in range(num_stars):
        x = random.uniform(-100, 100)
        y = random.uniform(-100, 100)
        z = random.uniform(-100, -10)
        stars.append((x, y, z))

def draw_stars():
    global stars
    if not stars:
        init_stars()
    
    glDisable(GL_LIGHTING) # Stars shouldn't be affected by lighting
    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_POINTS)
    for star in stars:
        glVertex3f(*star)
    glEnd()
    glEnable(GL_LIGHTING)

def draw_sphere(radius, slices=32, stacks=32):
    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)
    gluQuadricTexture(quadric, GL_TRUE)
    gluSphere(quadric, radius, slices, stacks)
    gluDeleteQuadric(quadric)

def draw_spaceship():
    # A simple spaceship using basic primitives
    
    # Body (Cylinder)
    glPushMatrix()
    glColor3f(0.8, 0.8, 0.8)
    glRotatef(90, 1, 0, 0)
    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)
    gluCylinder(quadric, 0.5, 0.5, 2.0, 16, 16)
    
    # Nose (Cone)
    glPushMatrix()
    glColor3f(0.9, 0.2, 0.2)
    glRotatef(180, 1, 0, 0)
    gluCylinder(quadric, 0.5, 0.0, 1.0, 16, 16)
    glPopMatrix()
    
    gluDeleteQuadric(quadric)
    glPopMatrix()
    
    # Wings (Triangles)
    glPushMatrix()
    glColor3f(0.2, 0.2, 0.8)
    glBegin(GL_TRIANGLES)
    # Right wing
    glVertex3f(0.5, 0, -1.0)
    glVertex3f(1.5, 0, -2.0)
    glVertex3f(0.5, 0, -2.0)
    
    # Left wing
    glVertex3f(-0.5, 0, -1.0)
    glVertex3f(-1.5, 0, -2.0)
    glVertex3f(-0.5, 0, -2.0)
    glEnd()
    glPopMatrix()
    
    # Engine glow
    glPushMatrix()
    glTranslatef(0, 0, -2.0)
    glDisable(GL_LIGHTING)
    glColor3f(0.0, 1.0, 1.0)
    draw_sphere(0.4)
    glEnable(GL_LIGHTING)
    glPopMatrix()

def setup_lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
    
    # Light positioned at the origin (Sun)
    light_pos = [0.0, 0.0, 0.0, 1.0] # 1.0 indicates positional light
    light_ambient = [0.2, 0.2, 0.2, 1.0]
    light_diffuse = [1.0, 1.0, 0.9, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    
    glLightfv(GL_LIGHT0, GL_POSITION, light_pos)
    glLightfv(GL_LIGHT0, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT0, GL_SPECULAR, light_specular)
    
    glEnable(GL_DEPTH_TEST)
    glShadeModel(GL_SMOOTH)
