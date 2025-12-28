"""
Platform Generator - Creates metro platforms using ONLY allowed OpenGL functions

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import random
import time

class PlatformGenerator:
    def __init__(self):
        self.platforms = []
        self.last_platform_position = 0.0
        self.platform_length = 20.0
        self.platform_width = 8.0
        self.platform_height = 0.3
        self.platform_spacing = 50.0
        self.platform_offset_x = 6.0
        self.platform_count = 0
        random.seed(time.time())

    def generate_initial_platforms(self):
        for i in range(3):
            self.generate_platform()

    def generate_platform(self):
        # Alternate sides for variety
        side = 1.0 if (self.platform_count % 2 == 0) else -1.0
        platform_x = side * self.platform_offset_x

        platform = {
            'x_position': platform_x,
            'z_position': self.last_platform_position
        }
        self.platforms.append(platform)

        self.last_platform_position += self.platform_spacing
        self.platform_count += 1

    def render_cube(self, width, height, depth):
        w = width / 2.0
        h = height / 2.0
        d = depth / 2.0

        glBegin(GL_QUADS)
        
        # Front face
        glVertex3f(-w, -h,  d)
        glVertex3f( w, -h,  d)
        glVertex3f( w,  h,  d)
        glVertex3f(-w,  h,  d)
        
        # Back face
        glVertex3f(-w, -h, -d)
        glVertex3f(-w,  h, -d)
        glVertex3f( w,  h, -d)
        glVertex3f( w, -h, -d)
        
        # Left face
        glVertex3f(-w, -h, -d)
        glVertex3f(-w, -h,  d)
        glVertex3f(-w,  h,  d)
        glVertex3f(-w,  h, -d)
        
        # Right face
        glVertex3f( w, -h, -d)
        glVertex3f( w,  h, -d)
        glVertex3f( w,  h,  d)
        glVertex3f( w, -h,  d)
        
        # Top face
        glVertex3f(-w,  h, -d)
        glVertex3f(-w,  h,  d)
        glVertex3f( w,  h,  d)
        glVertex3f( w,  h, -d)
        
        # Bottom face
        glVertex3f(-w, -h, -d)
        glVertex3f( w, -h, -d)
        glVertex3f( w, -h,  d)
        glVertex3f(-w, -h,  d)
        
        glEnd()

    def render_platform(self, x_pos, z_pos, lighting_system=None):
        glPushMatrix()
        
        # Platform base with lighting
        base_color = (0.9, 0.9, 0.9)  # Light gray/white base
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(base_color, self.platform_height / 2.0, True)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        glTranslatef(x_pos, self.platform_height / 2.0, z_pos)
        self.render_cube(self.platform_width, self.platform_height, self.platform_length)
        
        # Front edge (yellow safety line) - brighter in danger zones
        edge_base_color = (1.0, 1.0, 0.0)  # Yellow base
        if lighting_system:
            zone_mod = lighting_system.get_zone_color_modifier()
            edge_color = (
                min(1.0, edge_base_color[0] * zone_mod[0]),
                min(1.0, edge_base_color[1] * zone_mod[1]),
                min(1.0, edge_base_color[2] * zone_mod[2])
            )
            glColor3f(edge_color[0], edge_color[1], edge_color[2])
        else:
            glColor3f(edge_base_color[0], edge_base_color[1], edge_base_color[2])
        glTranslatef(0.0, self.platform_height / 2.0 + 0.05, self.platform_length / 2.0)
        self.render_cube(self.platform_width, 0.1, 0.2)
        
        # Back edge (yellow safety line)
        glTranslatef(0.0, 0.0, -self.platform_length)
        self.render_cube(self.platform_width, 0.1, 0.2)
        
        glPopMatrix()

    def render(self, lighting_system=None):
        for platform in self.platforms:
            self.render_platform(platform['x_position'], platform['z_position'], lighting_system)

    def update(self, player_x, player_y, player_z):
        if player_z > self.last_platform_position - self.platform_spacing * 2:
            self.generate_platform()
            self.remove_old_platforms(player_z)

    def remove_old_platforms(self, player_z):
        self.platforms = [plat for plat in self.platforms 
                         if not (player_z - plat['z_position'] > self.platform_spacing * 2)]

    def clear_all_platforms(self):
        self.platforms.clear()
        self.last_platform_position = 0.0
        self.platform_count = 0

