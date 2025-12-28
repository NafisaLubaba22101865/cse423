"""
Player Character - Dobby the Dog on Hoverboard
Renders the cute cartoon dog mascot using ONLY allowed OpenGL functions

Player Features:
- Dobby: Cute cartoon dog with light brown fur, white belly/stripe
- Blue collar with silver medallion
- Mini hoverboard with paw-print design
- Happy expression
- Motion blur trail effect
- Uses ONLY allowed OpenGL functions

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef(), glRotatef(), glScalef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import math

class Player:
    def __init__(self):
        self.x = 0.0
        self.y = 1.0
        self.z = 0.0
        self.width = 0.6
        self.height = 0.8
        self.depth = 0.5
        
        # Dobby colors
        self.fur_color = (0.7, 0.5, 0.3)  # Light brown fur
        self.belly_color = (0.95, 0.95, 0.95)  # White belly
        self.collar_color = (0.2, 0.4, 0.8)  # Blue collar
        self.medallion_color = (0.8, 0.8, 0.9)  # Silver medallion
        
        # Hoverboard colors
        self.hoverboard_color = (0.3, 0.3, 0.4)  # Dark base
        self.paw_print_color = (0.9, 0.9, 0.95)  # Light for paw prints
        
        # Motion blur trail positions (for speed effect)
        self.trail_positions = []

    def render_cube(self, width, height, depth):
        """Render a cube using ONLY allowed OpenGL functions."""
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

    def render_motion_blur_trail(self, lighting_system=None):
        """Render motion blur trail behind Dobby for speed effect."""
        if not self.trail_positions:
            return
        
        glPushMatrix()
        # Render semi-transparent trail objects (simulated by darker colors)
        for i, (trail_x, trail_y, trail_z) in enumerate(self.trail_positions):
            alpha_factor = (len(self.trail_positions) - i) / len(self.trail_positions)  # Fade with distance
            
            # Hoverboard trail - darker, more transparent
            trail_color = (
                self.hoverboard_color[0] * alpha_factor * 0.5,
                self.hoverboard_color[1] * alpha_factor * 0.5,
                self.hoverboard_color[2] * alpha_factor * 0.5
            )
            
            if lighting_system:
                lit_trail = lighting_system.apply_lighting_to_object(trail_color, trail_y, False)
                glColor3f(lit_trail[0], lit_trail[1], lit_trail[2])
            else:
                glColor3f(trail_color[0], trail_color[1], trail_color[2])
            
            glPushMatrix()
            glTranslatef(trail_x, trail_y, trail_z)
            glScalef(0.8, 0.15, 0.4)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        glPopMatrix()
    
    def render(self, lighting_system=None, delta_time=0.0):
        """Render Dobby the dog on hoverboard with all details."""
        glPushMatrix()
        
        # Update motion blur trail
        self.trail_positions.insert(0, (self.x, self.y, self.z))
        if len(self.trail_positions) > 5:  # Keep last 5 positions
            self.trail_positions.pop()
        
        # Render motion blur trail first (behind Dobby)
        self.render_motion_blur_trail(lighting_system)
        
        # Position Dobby
        glTranslatef(self.x, self.y, self.z)
        
        # Render hoverboard (mini hoverboard with paw-print design)
        hoverboard_y = -0.2
        if lighting_system:
            lit_hoverboard = lighting_system.apply_lighting_to_object(self.hoverboard_color, hoverboard_y, False)
            glColor3f(lit_hoverboard[0], lit_hoverboard[1], lit_hoverboard[2])
        else:
            glColor3f(self.hoverboard_color[0], self.hoverboard_color[1], self.hoverboard_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, hoverboard_y, 0.0)
        glScalef(0.7, 0.1, 0.5)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Paw-print design on hoverboard (simple circular spots)
        if lighting_system:
            lit_paw = lighting_system.apply_lighting_to_object(self.paw_print_color, hoverboard_y + 0.05, True)
            glColor3f(lit_paw[0], lit_paw[1], lit_paw[2])
        else:
            glColor3f(self.paw_print_color[0], self.paw_print_color[1], self.paw_print_color[2])
        
        # Render paw prints (simplified as small cubes)
        for paw_x, paw_z in [(-0.2, 0.1), (0.2, 0.1), (-0.2, -0.1), (0.2, -0.1)]:
            glPushMatrix()
            glTranslatef(paw_x, hoverboard_y + 0.05, paw_z)
            glScalef(0.08, 0.05, 0.08)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Render Dobby's body (light brown fur)
        body_y = 0.3
        if lighting_system:
            lit_fur = lighting_system.apply_lighting_to_object(self.fur_color, body_y, False)
            glColor3f(lit_fur[0], lit_fur[1], lit_fur[2])
        else:
            glColor3f(self.fur_color[0], self.fur_color[1], self.fur_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, body_y, 0.0)
        glScalef(0.5, 0.5, 0.4)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # White belly and stripe
        if lighting_system:
            lit_belly = lighting_system.apply_lighting_to_object(self.belly_color, body_y - 0.1, True)
            glColor3f(lit_belly[0], lit_belly[1], lit_belly[2])
        else:
            glColor3f(self.belly_color[0], self.belly_color[1], self.belly_color[2])
        
        # Belly
        glPushMatrix()
        glTranslatef(0.0, body_y - 0.1, 0.15)
        glScalef(0.35, 0.3, 0.1)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Stripe on back
        glPushMatrix()
        glTranslatef(0.0, body_y + 0.15, -0.15)
        glScalef(0.3, 0.15, 0.1)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Render Dobby's head (light brown with happy expression)
        head_y = body_y + 0.4
        if lighting_system:
            lit_head = lighting_system.apply_lighting_to_object(self.fur_color, head_y, True)
            glColor3f(lit_head[0], lit_head[1], lit_head[2])
        else:
            glColor3f(self.fur_color[0], self.fur_color[1], self.fur_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, head_y, 0.0)
        glScalef(0.4, 0.4, 0.35)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Happy eyes (dark spots)
        eye_color = (0.1, 0.1, 0.1)
        for eye_x in [-0.1, 0.1]:
            glPushMatrix()
            glTranslatef(eye_x, head_y + 0.05, 0.2)
            glScalef(0.05, 0.05, 0.05)
            glColor3f(eye_color[0], eye_color[1], eye_color[2])
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Happy mouth (smile - simple curve approximation)
        mouth_color = (0.1, 0.1, 0.1)
        glColor3f(mouth_color[0], mouth_color[1], mouth_color[2])
        glPushMatrix()
        glTranslatef(0.0, head_y - 0.1, 0.2)
        glScalef(0.15, 0.05, 0.05)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Blue collar with silver medallion
        collar_y = body_y + 0.15
        if lighting_system:
            lit_collar = lighting_system.apply_lighting_to_object(self.collar_color, collar_y, True)
            glColor3f(lit_collar[0], lit_collar[1], lit_collar[2])
        else:
            glColor3f(self.collar_color[0], self.collar_color[1], self.collar_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, collar_y, 0.25)
        glScalef(0.3, 0.08, 0.05)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Silver medallion on collar
        if lighting_system:
            lit_medallion = lighting_system.apply_lighting_to_object(self.medallion_color, collar_y, True)
            glColor3f(lit_medallion[0], lit_medallion[1], lit_medallion[2])
        else:
            glColor3f(self.medallion_color[0], self.medallion_color[1], self.medallion_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, collar_y, 0.3)
        glScalef(0.1, 0.1, 0.05)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        glPopMatrix()

    def get_bounds(self):
        """Get player collision bounds."""
        return {
            'min_x': self.x - self.width / 2.0,
            'max_x': self.x + self.width / 2.0,
            'min_y': self.y,
            'max_y': self.y + self.height,
            'min_z': self.z - self.depth / 2.0,
            'max_z': self.z + self.depth / 2.0
        }

    def update_position(self, x, y, z):
        """Update player position."""
        self.x = x
        self.y = y
        self.z = z

