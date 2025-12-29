"""
UI Renderer - Renders simple text-based UI using OpenGL

UI Features:
- Score display
- Distance display
- Lives display
- Game over message

Note: Simple text rendering using OpenGL primitives.
For full text rendering, would need font rendering library,
but this provides basic visual feedback using allowed functions only.
"""
from OpenGL.GL import *

class UIRenderer:
    def __init__(self, window_width, window_height):
        self.window_width = window_width
        self.window_height = window_height
    
    def render_text_primitive(self, x, y, text):
        """
        Render simple text using OpenGL primitives.
        This is a basic implementation - full text rendering would require
        font libraries, but we use simple shapes for visual feedback.
        """
        glPushMatrix()
        glTranslatef(x, y, 0.0)
        glScalef(0.01, 0.01, 0.01)
        
        glColor3f(1.0, 1.0, 1.0)
        glBegin(GL_QUADS)
        glVertex3f(-1.0, -1.0, 0.0)
        glVertex3f(1.0, -1.0, 0.0)
        glVertex3f(1.0, 1.0, 0.0)
        glVertex3f(-1.0, 1.0, 0.0)
        glEnd()
        
        glPopMatrix()
    
    def render_emergency_announcements(self, announcements):
        """Render emergency announcements as visual cues."""
        if not announcements:
            return
        
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        for i, ann in enumerate(announcements):
            glColor3f(1.0, 0.0, 0.0)
            glBegin(GL_QUADS)
            y_pos = self.window_height - 60 - (i * 40)
            glVertex3f(self.window_width / 2 - 200, y_pos, 0.0)
            glVertex3f(self.window_width / 2 + 200, y_pos, 0.0)
            glVertex3f(self.window_width / 2 + 200, y_pos + 30, 0.0)
            glVertex3f(self.window_width / 2 - 200, y_pos + 30, 0.0)
            glEnd()
            
            glColor3f(1.0, 1.0, 0.0)
            glBegin(GL_QUADS)
            glVertex3f(self.window_width / 2 - 195, y_pos + 5, 0.0)
            glVertex3f(self.window_width / 2 + 195, y_pos + 5, 0.0)
            glVertex3f(self.window_width / 2 + 195, y_pos + 25, 0.0)
            glVertex3f(self.window_width / 2 - 195, y_pos + 25, 0.0)
            glEnd()
        
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
    
    def render_digit_segment(self, x, y, width, height):
        glBegin(GL_QUADS)
        glVertex3f(x, y, 0.0)
        glVertex3f(x + width, y, 0.0)
        glVertex3f(x + width, y + height, 0.0)
        glVertex3f(x, y + height, 0.0)
        glEnd()
    
    def render_digit(self, x, y, digit, scale=1.0):
        """Render a single digit (0-9) using 7-segment display style."""
        seg_w = 12.0 * scale  # Segment width
        seg_h = 3.0 * scale   # Segment height/thickness
        digit_w = seg_w * 1.5
        digit_h = seg_w * 2.0
        
        segments = {
            0: [0, 1, 2, 3, 4, 5],
            1: [1, 2],
            2: [0, 1, 6, 4, 3],
            3: [0, 1, 2, 3, 6],
            4: [5, 6, 1, 2],
            5: [0, 5, 6, 2, 3],
            6: [0, 5, 4, 3, 2, 6],
            7: [0, 1, 2],
            8: [0, 1, 2, 3, 4, 5, 6],
            9: [0, 1, 2, 3, 5, 6]
        }
        
        active = segments.get(int(digit), [])
        
        if 0 in active:
            self.render_digit_segment(x + seg_w * 0.25, y, seg_w * 0.5, seg_h)
        if 1 in active:
            self.render_digit_segment(x + seg_w * 0.75, y + seg_h, seg_h, seg_w * 0.5)
        if 2 in active:
            self.render_digit_segment(x + seg_w * 0.75, y + seg_w * 0.75, seg_h, seg_w * 0.5)
        if 3 in active:
            self.render_digit_segment(x + seg_w * 0.25, y + seg_w * 1.5, seg_w * 0.5, seg_h)
        if 4 in active:
            self.render_digit_segment(x, y + seg_w * 0.75, seg_h, seg_w * 0.5)
        if 5 in active:
            self.render_digit_segment(x, y + seg_h, seg_h, seg_w * 0.5)
        if 6 in active:
            self.render_digit_segment(x + seg_w * 0.25, y + seg_w * 0.75, seg_w * 0.5, seg_h)
    
    def render_number(self, x, y, number, scale=1.0):
        """Render a number by rendering each digit."""
        digits = list(str(int(number)))
        digit_spacing = 20.0 * scale
        for i, digit_str in enumerate(digits):
            self.render_digit(x + i * digit_spacing, y, int(digit_str), scale)
    
    def render_hud(self, score, distance, lives):
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        top_y = self.window_height - 50
        right_x = self.window_width - 30
        
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glColor4f(0.0, 0.0, 0.0, 0.5)
        glBegin(GL_QUADS)
        glVertex3f(right_x - 200, top_y - 80, 0.0)
        glVertex3f(right_x, top_y - 80, 0.0)
        glVertex3f(right_x, top_y + 10, 0.0)
        glVertex3f(right_x - 200, top_y + 10, 0.0)
        glEnd()
        glDisable(GL_BLEND)
        
        glColor3f(1.0, 0.2, 0.2)
        lives_y = top_y - 10
        for i in range(lives):
            x = right_x - 50 - i * 28
            glBegin(GL_QUADS)
            glVertex3f(x, lives_y, 0.0)
            glVertex3f(x + 18, lives_y, 0.0)
            glVertex3f(x + 18, lives_y + 18, 0.0)
            glVertex3f(x, lives_y + 18, 0.0)
            glEnd()
        
        glColor3f(1.0, 1.0, 1.0)
        self.render_number(right_x - 180, lives_y, lives, 1.0)
        
        glColor3f(1.0, 1.0, 0.9)
        self.render_number(right_x - 180, top_y - 50, score, 1.0)
        
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
    
    def render_game_over(self, final_score, high_score):
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        glColor3f(0.0, 0.0, 0.0)
        glBegin(GL_QUADS)
        glVertex3f(0, 0, 0.0)
        glVertex3f(self.window_width, 0, 0.0)
        glVertex3f(self.window_width, self.window_height, 0.0)
        glVertex3f(0, self.window_height, 0.0)
        glEnd()
        
        glColor3f(1.0, 0.0, 0.0)
        cx = self.window_width / 2
        cy = self.window_height / 2
        size = 50.0
        
        glBegin(GL_QUADS)
        glVertex3f(cx - size, cy - size, 0.0)
        glVertex3f(cx + size, cy - size, 0.0)
        glVertex3f(cx + size, cy + size, 0.0)
        glVertex3f(cx - size, cy + size, 0.0)
        glEnd()
        
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
