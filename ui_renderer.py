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
        # For now, render a simple indicator bar
        # In a full implementation, would use font rendering
        glPushMatrix()
        glTranslatef(x, y, 0.0)
        glScalef(0.01, 0.01, 0.01)
        
        # Render simple indicator (small cube)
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
        
        # Render announcement banner at top center
        for i, ann in enumerate(announcements):
            # Red warning background
            glColor3f(1.0, 0.0, 0.0)  # Red
            glBegin(GL_QUADS)
            y_pos = self.window_height - 60 - (i * 40)
            glVertex3f(self.window_width / 2 - 200, y_pos, 0.0)
            glVertex3f(self.window_width / 2 + 200, y_pos, 0.0)
            glVertex3f(self.window_width / 2 + 200, y_pos + 30, 0.0)
            glVertex3f(self.window_width / 2 - 200, y_pos + 30, 0.0)
            glEnd()
            
            # Yellow text area (simulated)
            glColor3f(1.0, 1.0, 0.0)  # Yellow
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
    
    def render_hud(self, score, distance, lives):
        """Render HUD elements (simplified - uses console output for text)."""
        # Note: Full text rendering in OpenGL requires font libraries
        # For assignment compliance, we'll use console output
        # and simple visual indicators
        
        # Render score indicator (simple visual bar)
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        # Score bar (top left) - using glVertex3f (allowed function)
        glColor3f(0.0, 1.0, 0.0)  # Green
        glBegin(GL_QUADS)
        bar_width = min(200.0, score / 10.0)  # Scale bar based on score
        glVertex3f(10, self.window_height - 30, 0.0)
        glVertex3f(10 + bar_width, self.window_height - 30, 0.0)
        glVertex3f(10 + bar_width, self.window_height - 10, 0.0)
        glVertex3f(10, self.window_height - 10, 0.0)
        glEnd()
        
        # Distance bar (top center)
        glColor3f(0.0, 0.0, 1.0)  # Blue
        glBegin(GL_QUADS)
        dist_bar = min(200.0, distance / 5.0)
        glVertex3f(self.window_width / 2 - 100, self.window_height - 30, 0.0)
        glVertex3f(self.window_width / 2 - 100 + dist_bar, self.window_height - 30, 0.0)
        glVertex3f(self.window_width / 2 - 100 + dist_bar, self.window_height - 10, 0.0)
        glVertex3f(self.window_width / 2 - 100, self.window_height - 10, 0.0)
        glEnd()
        
        # Lives indicator (top right, but leave space for logo)
        glColor3f(1.0, 0.0, 0.0)  # Red
        for i in range(lives):
            glBegin(GL_QUADS)
            x_pos = self.window_width - 30 - (i * 25)
            glVertex3f(x_pos, self.window_height - 30, 0.0)
            glVertex3f(x_pos + 20, self.window_height - 30, 0.0)
            glVertex3f(x_pos + 20, self.window_height - 10, 0.0)
            glVertex3f(x_pos, self.window_height - 10, 0.0)
            glEnd()
        
        # Restore matrices properly
        glPopMatrix()  # Pop MODELVIEW
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()  # Pop PROJECTION
        glMatrixMode(GL_MODELVIEW)
    
    def render_game_logo(self):
        """Render graffiti-inspired yellow and orange game logo at top right."""
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        # Logo position (top right)
        logo_x = self.window_width - 180
        logo_y = self.window_height - 80
        logo_width = 160
        logo_height = 60
        
        # Graffiti-style background (yellow and orange)
        # Yellow base
        glColor3f(1.0, 0.9, 0.1)  # Bright yellow
        glBegin(GL_QUADS)
        glVertex3f(logo_x, logo_y, 0.0)
        glVertex3f(logo_x + logo_width, logo_y, 0.0)
        glVertex3f(logo_x + logo_width, logo_y + logo_height, 0.0)
        glVertex3f(logo_x, logo_y + logo_height, 0.0)
        glEnd()
        
        # Orange accent stripe
        glColor3f(1.0, 0.6, 0.1)  # Bright orange
        glBegin(GL_QUADS)
        glVertex3f(logo_x + 10, logo_y + 10, 0.0)
        glVertex3f(logo_x + logo_width - 10, logo_y + 10, 0.0)
        glVertex3f(logo_x + logo_width - 10, logo_y + 25, 0.0)
        glVertex3f(logo_x + 10, logo_y + 25, 0.0)
        glEnd()
        
        # Orange accent stripe (bottom)
        glBegin(GL_QUADS)
        glVertex3f(logo_x + 10, logo_y + 35, 0.0)
        glVertex3f(logo_x + logo_width - 10, logo_y + 35, 0.0)
        glVertex3f(logo_x + logo_width - 10, logo_y + 50, 0.0)
        glVertex3f(logo_x + 10, logo_y + 50, 0.0)
        glEnd()
        
        # Graffiti-style border (dark outline)
        glColor3f(0.1, 0.1, 0.1)  # Dark outline
        glLineWidth(2.0)
        glBegin(GL_LINE_LOOP)
        glVertex3f(logo_x, logo_y, 0.0)
        glVertex3f(logo_x + logo_width, logo_y, 0.0)
        glVertex3f(logo_x + logo_width, logo_y + logo_height, 0.0)
        glVertex3f(logo_x, logo_y + logo_height, 0.0)
        glEnd()
        
        # Restore matrices properly
        glPopMatrix()  # Pop MODELVIEW
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()  # Pop PROJECTION
        glMatrixMode(GL_MODELVIEW)
    
    def render_game_over(self, final_score, high_score):
        """Render game over screen."""
        # Render semi-transparent overlay
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        # Dark overlay - using glVertex3f (allowed function)
        glColor3f(0.0, 0.0, 0.0)  # Black (no transparency in immediate mode)
        glBegin(GL_QUADS)
        glVertex3f(0, 0, 0.0)
        glVertex3f(self.window_width, 0, 0.0)
        glVertex3f(self.window_width, self.window_height, 0.0)
        glVertex3f(0, self.window_height, 0.0)
        glEnd()
        
        # Game over indicator (center)
        glColor3f(1.0, 0.0, 0.0)  # Red
        center_x = self.window_width / 2
        center_y = self.window_height / 2
        
        # Large indicator
        glBegin(GL_QUADS)
        size = 50.0
        glVertex3f(center_x - size, center_y - size, 0.0)
        glVertex3f(center_x + size, center_y - size, 0.0)
        glVertex3f(center_x + size, center_y + size, 0.0)
        glVertex3f(center_x - size, center_y + size, 0.0)
        glEnd()
        
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)

