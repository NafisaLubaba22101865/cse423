"""
Character Selection Menu - Simple menu for selecting characters and customizations
Uses ONLY OpenGL primitives for rendering

Features:
- Character selection (only unlocked characters)
- Customization selection (outfit colors, shoes, backpacks)
- Simple visual feedback using OpenGL primitives
"""

from OpenGL.GL import *
from character_system import CHARACTER_METRO_COMMUTER, CHARACTER_METRO_STAFF, CHARACTER_SECURITY_OFFICER

class CharacterMenu:
    def __init__(self, window_width, window_height):
        self.window_width = window_width
        self.window_height = window_height
        self.is_open = False
        self.selected_section = 0  # 0 = characters, 1 = outfit, 2 = shoes, 3 = backpack
        self.selection_index = 0  # Index within current section
    
    def toggle(self):
        """Toggle menu open/closed state."""
        self.is_open = not self.is_open
    
    def render(self, character_system):
        """Render the character selection menu."""
        if not self.is_open:
            return
        
        # Set up 2D orthographic projection for menu
        glPushMatrix()
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.window_width, 0, self.window_height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        # Semi-transparent background overlay
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        glColor4f(0.0, 0.0, 0.0, 0.7)  # Dark semi-transparent
        glBegin(GL_QUADS)
        glVertex3f(0, 0, 0.0)
        glVertex3f(self.window_width, 0, 0.0)
        glVertex3f(self.window_width, self.window_height, 0.0)
        glVertex3f(0, self.window_height, 0.0)
        glEnd()
        glDisable(GL_BLEND)
        
        # Menu panel background
        menu_x = self.window_width / 2 - 300
        menu_y = self.window_height / 2 - 250
        menu_w = 600
        menu_h = 500
        
        glColor3f(0.2, 0.2, 0.3)  # Dark blue-gray
        glBegin(GL_QUADS)
        glVertex3f(menu_x, menu_y, 0.0)
        glVertex3f(menu_x + menu_w, menu_y, 0.0)
        glVertex3f(menu_x + menu_w, menu_y + menu_h, 0.0)
        glVertex3f(menu_x, menu_y + menu_h, 0.0)
        glEnd()
        
        # Menu border
        glColor3f(0.5, 0.5, 0.7)  # Light blue-gray
        glLineWidth(3.0)
        glBegin(GL_LINE_LOOP)
        glVertex3f(menu_x, menu_y, 0.0)
        glVertex3f(menu_x + menu_w, menu_y, 0.0)
        glVertex3f(menu_x + menu_w, menu_y + menu_h, 0.0)
        glVertex3f(menu_x, menu_y + menu_h, 0.0)
        glEnd()
        
        # Title
        title_y = menu_y + menu_h - 40
        glColor3f(1.0, 1.0, 1.0)  # White
        glBegin(GL_QUADS)
        # Simple title bar
        glVertex3f(menu_x + 20, title_y, 0.0)
        glVertex3f(menu_x + menu_w - 20, title_y, 0.0)
        glVertex3f(menu_x + menu_w - 20, title_y + 30, 0.0)
        glVertex3f(menu_x + 20, title_y + 30, 0.0)
        glEnd()
        
        # Character selection section
        char_section_y = title_y - 80
        glColor3f(0.8, 0.8, 0.9)  # Light gray
        glBegin(GL_QUADS)
        glVertex3f(menu_x + 30, char_section_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, char_section_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, char_section_y - 100, 0.0)
        glVertex3f(menu_x + 30, char_section_y - 100, 0.0)
        glEnd()
        
        # Render available characters as colored boxes
        available_chars = character_system.get_available_characters()
        char_box_w = 150
        char_box_h = 80
        char_start_x = menu_x + 50
        
        for i, char_id in enumerate(available_chars):
            char_data = character_system.characters[char_id]
            char_box_x = char_start_x + i * (char_box_w + 20)
            char_box_y = char_section_y - 20
            
            # Highlight if selected
            if character_system.current_character == char_id:
                glColor3f(1.0, 1.0, 0.0)  # Yellow highlight
                glBegin(GL_QUADS)
                glVertex3f(char_box_x - 5, char_box_y - 5, 0.0)
                glVertex3f(char_box_x + char_box_w + 5, char_box_y - 5, 0.0)
                glVertex3f(char_box_x + char_box_w + 5, char_box_y + char_box_h + 5, 0.0)
                glVertex3f(char_box_x - 5, char_box_y + char_box_h + 5, 0.0)
                glEnd()
            
            # Character box with outfit color
            outfit_color = char_data['base_colors']['outfit']
            glColor3f(outfit_color[0], outfit_color[1], outfit_color[2])
            glBegin(GL_QUADS)
            glVertex3f(char_box_x, char_box_y, 0.0)
            glVertex3f(char_box_x + char_box_w, char_box_y, 0.0)
            glVertex3f(char_box_x + char_box_w, char_box_y + char_box_h, 0.0)
            glVertex3f(char_box_x, char_box_y + char_box_h, 0.0)
            glEnd()
        
        # Customization sections
        custom_y = char_section_y - 140
        custom_h = 80
        
        # Outfit colors
        outfit_y = custom_y
        glColor3f(0.6, 0.6, 0.7)
        glBegin(GL_QUADS)
        glVertex3f(menu_x + 30, outfit_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, outfit_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, outfit_y - custom_h, 0.0)
        glVertex3f(menu_x + 30, outfit_y - custom_h, 0.0)
        glEnd()
        
        # Render outfit color options
        outfit_colors = character_system.customizations['outfit_colors']
        color_box_w = 80
        color_start_x = menu_x + 50
        
        for i, outfit_item in enumerate(outfit_colors):
            if not outfit_item.get('unlocked', False):
                continue  # Skip locked items
            color_box_x = color_start_x + (i % 6) * (color_box_w + 10)
            color_box_y = outfit_y - 20 - ((i // 6) * (color_box_w + 10))
            
            if i == character_system.current_customizations['outfit_color']:
                glColor3f(1.0, 1.0, 0.0)  # Yellow highlight
                glBegin(GL_QUADS)
                glVertex3f(color_box_x - 3, color_box_y - 3, 0.0)
                glVertex3f(color_box_x + color_box_w + 3, color_box_y - 3, 0.0)
                glVertex3f(color_box_x + color_box_w + 3, color_box_y + color_box_w + 3, 0.0)
                glVertex3f(color_box_x - 3, color_box_y + color_box_w + 3, 0.0)
                glEnd()
            
            outfit_color = outfit_item['color']
            glColor3f(outfit_color[0], outfit_color[1], outfit_color[2])
            glBegin(GL_QUADS)
            glVertex3f(color_box_x, color_box_y, 0.0)
            glVertex3f(color_box_x + color_box_w, color_box_y, 0.0)
            glVertex3f(color_box_x + color_box_w, color_box_y + color_box_w, 0.0)
            glVertex3f(color_box_x, color_box_y + color_box_w, 0.0)
            glEnd()
        
        # Similar for shoes and backpacks (simplified)
        shoes_y = custom_y - 100
        glColor3f(0.6, 0.6, 0.7)
        glBegin(GL_QUADS)
        glVertex3f(menu_x + 30, shoes_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, shoes_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, shoes_y - custom_h, 0.0)
        glVertex3f(menu_x + 30, shoes_y - custom_h, 0.0)
        glEnd()
        
        backpack_y = custom_y - 200
        glColor3f(0.6, 0.6, 0.7)
        glBegin(GL_QUADS)
        glVertex3f(menu_x + 30, backpack_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, backpack_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, backpack_y - custom_h, 0.0)
        glVertex3f(menu_x + 30, backpack_y - custom_h, 0.0)
        glEnd()
        
        # Instructions
        instructions_y = menu_y + 30
        glColor3f(0.9, 0.9, 0.9)
        glBegin(GL_QUADS)
        # Simple instruction bar
        glVertex3f(menu_x + 30, instructions_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, instructions_y, 0.0)
        glVertex3f(menu_x + menu_w - 30, instructions_y + 25, 0.0)
        glVertex3f(menu_x + 30, instructions_y + 25, 0.0)
        glEnd()
        
        # Restore matrices
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)

