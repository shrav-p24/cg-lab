import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from graphics_engine import draw_sphere, draw_spaceship, setup_lighting, draw_stars
from game_logic import GameState
import math

# Screen dimensions
WIDTH, HEIGHT = 800, 600

def draw_scene(game_state):
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    # Set camera view
    cam = game_state.camera
    center = cam.pos + cam.front
    gluLookAt(
        cam.pos[0], cam.pos[1], cam.pos[2],
        center[0], center[1], center[2],
        cam.up[0], cam.up[1], cam.up[2]
    )
    
    # Draw background stars
    glPushMatrix()
    # To keep stars as a background, we could translate them with the camera,
    # but for a simple space scene, placing them far away is fine.
    draw_stars()
    glPopMatrix()
    
    # Draw the Sun
    glPushMatrix()
    glDisable(GL_LIGHTING) # Sun is the light source, so it's fully bright
    glColor3f(1.0, 0.9, 0.0) # Yellow sun
    draw_sphere(2.5)
    glEnable(GL_LIGHTING)
    glPopMatrix()
    
    # Draw planets
    for planet in game_state.planets:
        glPushMatrix()
        
        # Orbit rotation around sun
        glRotatef(planet.orbit_angle, 0, 1, 0)
        
        # Translate to distance
        glTranslatef(planet.distance, 0, 0)
        
        # Planet's own rotation
        glRotatef(planet.rotation_angle, 0, 1, 0)
        
        # Draw the planet
        glColor3f(*planet.color)
        draw_sphere(planet.radius)
        
        glPopMatrix()
        
    # Draw the spaceship in front of the camera
    glPushMatrix()
    # Move spaceship slightly ahead and down from camera
    ship_pos = cam.pos + cam.front * 3.0 - cam.up * 1.0
    glTranslatef(ship_pos[0], ship_pos[1], ship_pos[2])
    
    # Calculate yaw and pitch for spaceship orientation
    yaw_deg = -cam.yaw - 90
    pitch_deg = cam.pitch
    
    glRotatef(yaw_deg, 0, 1, 0)
    glRotatef(pitch_deg, 1, 0, 0)
    
    draw_spaceship()
    glPopMatrix()
    
    pygame.display.flip()

def main():
    pygame.init()
    
    # Set up Pygame window and OpenGL context
    pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("3D Space Explorer")
    
    # Enable mouse look
    pygame.mouse.set_visible(False)
    pygame.event.set_grab(True)
    
    # Set up OpenGL view
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, (WIDTH / HEIGHT), 0.1, 100.0)
    
    glMatrixMode(GL_MODELVIEW)
    
    # Initial setup
    setup_lighting()
    
    # Initialize game state
    game_state = GameState()
    
    clock = pygame.time.Clock()
    running = True
    
    while running:
        dt = clock.tick(60) / 1000.0 # Delta time in seconds
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEMOTION:
                dx, dy = event.rel
                game_state.camera.process_mouse_movement(dx, dy)
                
        game_state.handle_input()
        game_state.update(dt)
        
        draw_scene(game_state)
        
    pygame.quit()

if __name__ == "__main__":
    main()
