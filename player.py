import pygame
from constants import *
from circleshape import *

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 180

    # visible sprite
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        #print(f"a: {a}, b: {b}, c: {c}")
        return [a, b, c]
    
    def boost_triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        base_midpoint = (b + c) / 2
        
        # Mirror tip (a) across base line
        # Formula for reflection of a point p across line defined by points b and c:
        # p' = p - 2 * n * ((p - base_midpoint) · n)
        # where n is a unit normal to the line (b-c)
        base_dir = (c - b).normalize()                # direction vector along the base
        normal = pygame.Vector2(-base_dir.y, base_dir.x)  # perpendicular unit vector
        # Full mirrored version of the tip
        mirrored_tip = a - 2 * normal * (a - base_midpoint).dot(normal)

        # Now scale ALL vertices (mirrored_tip, b, c) toward the base midpoint
        scale = 0.5  # half size
        a_scaled = base_midpoint + scale * (mirrored_tip - base_midpoint)
        b_scaled = base_midpoint + scale * (b - base_midpoint)
        c_scaled = base_midpoint + scale * (c - base_midpoint)

        return [a_scaled, b_scaled, c_scaled]
    
    def draw(self, screen):
        keys = pygame.key.get_pressed()
        #if to check for boost
        if keys[pygame.K_SPACE]:
            pygame.draw.polygon(screen, "red", self.boost_triangle(), 2)
            pygame.draw.polygon(screen, "white", self.triangle(), 2)
        else:
            pygame.draw.polygon(screen, "white", self.triangle(), 2)
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(dt * -1)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)
        
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            #if to check for boost
            if keys[pygame.K_SPACE]:
                dt *= PLAYER_BOOST
                self.move(dt)
            self.move(dt)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(dt * -1)