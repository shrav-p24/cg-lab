import pygame
import math
import numpy as np

class Camera:
    def __init__(self):
        self.pos = np.array([0.0, 2.0, 20.0])
        self.front = np.array([0.0, 0.0, -1.0])
        self.up = np.array([0.0, 1.0, 0.0])
        self.speed = 0.5
        
        self.yaw = -90.0
        self.pitch = 0.0
        self.mouse_sensitivity = 0.2
        
    def process_keyboard(self, keys):
        if keys[pygame.K_w]:
            self.pos += self.speed * self.front
        if keys[pygame.K_s]:
            self.pos -= self.speed * self.front
        if keys[pygame.K_a]:
            right = np.cross(self.front, self.up)
            right = right / np.linalg.norm(right)
            self.pos -= self.speed * right
        if keys[pygame.K_d]:
            right = np.cross(self.front, self.up)
            right = right / np.linalg.norm(right)
            self.pos += self.speed * right
        if keys[pygame.K_q]:
            self.pos += self.speed * self.up
        if keys[pygame.K_e]:
            self.pos -= self.speed * self.up

    def process_mouse_movement(self, xoffset, yoffset, constrain_pitch=True):
        xoffset *= self.mouse_sensitivity
        yoffset *= self.mouse_sensitivity

        self.yaw += xoffset
        self.pitch -= yoffset

        if constrain_pitch:
            if self.pitch > 89.0:
                self.pitch = 89.0
            if self.pitch < -89.0:
                self.pitch = -89.0

        self.update_camera_vectors()

    def update_camera_vectors(self):
        front = np.zeros(3)
        front[0] = math.cos(math.radians(self.yaw)) * math.cos(math.radians(self.pitch))
        front[1] = math.sin(math.radians(self.pitch))
        front[2] = math.sin(math.radians(self.yaw)) * math.cos(math.radians(self.pitch))
        self.front = front / np.linalg.norm(front)


class Planet:
    def __init__(self, name, radius, distance, orbit_speed, rotation_speed, color):
        self.name = name
        self.radius = radius
        self.distance = distance
        self.orbit_speed = orbit_speed
        self.rotation_speed = rotation_speed
        self.color = color
        self.orbit_angle = 0.0
        self.rotation_angle = 0.0

    def update(self, dt):
        self.orbit_angle += self.orbit_speed * dt
        self.rotation_angle += self.rotation_speed * dt
        if self.orbit_angle > 360:
            self.orbit_angle -= 360
        if self.rotation_angle > 360:
            self.rotation_angle -= 360

class GameState:
    def __init__(self):
        self.camera = Camera()
        self.planets = [
            Planet("Mercury", 0.5, 4.0, 40.0, 10.0, (0.6, 0.6, 0.6)),
            Planet("Venus", 0.8, 7.0, 30.0, 5.0, (0.8, 0.7, 0.3)),
            Planet("Earth", 1.0, 10.0, 20.0, 20.0, (0.2, 0.2, 0.8)),
            Planet("Mars", 0.6, 14.0, 15.0, 18.0, (0.8, 0.2, 0.1)),
            Planet("Jupiter", 2.0, 22.0, 10.0, 40.0, (0.7, 0.5, 0.3)),
        ]
        
    def update(self, dt):
        for planet in self.planets:
            planet.update(dt)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.camera.process_keyboard(keys)
