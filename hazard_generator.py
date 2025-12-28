"""
Hazard Generator - Creates environmental hazards using ONLY allowed OpenGL functions

Environmental Hazards:
- Rotating arms: Continuous spinning motion using glRotatef()
- Moving blocks: Linear movement using glTranslatef()
- Expanding/shrinking obstacles: Pulsating effect using glScalef()
- All controlled by Python variables updated each frame
- NO animation or timer functions

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef(), glRotatef(), glScalef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import math
import random
import time
import time

class HazardGenerator:
    def __init__(self):
        # Hazard storage
        self.hazards = []  # List of hazard dictionaries
        
        # Hazard generation parameters
        self.hazard_spacing = 25.0  # Distance between hazard groups
        self.last_hazard_position = 0.0
        
        # Hazard motion variables (updated each frame)
        self.rotating_arm_angles = {}  # Rotation angles for rotating arms
        self.moving_block_positions = {}  # Positions for moving blocks
        self.expanding_obstacle_scales = {}  # Scale factors for expanding obstacles
        self.expanding_directions = {}  # Direction of expansion (1 = expanding, -1 = shrinking)
        
        # Motion parameters
        self.rotation_speed = 60.0  # Degrees per second
        self.move_speed = 3.0  # Units per second
        self.move_range = 5.0  # How far blocks move
        self.expand_speed = 0.5  # Scale change per second
        self.min_scale = 0.5  # Minimum scale factor
        self.max_scale = 1.5  # Maximum scale factor
        
        self.hazard_id_counter = 0
        random.seed(time.time())

    def generate_initial_hazards(self):
        """Generate initial hazards using loops (not hardcoded)."""
        # Start hazards ahead of player
        for i in range(4):
            z_pos = 40.0 + (i * self.hazard_spacing)  # Start at Z=40, not Z=0
            self.generate_hazard_group(z_pos)
        self.last_hazard_position = 40.0 + (3 * self.hazard_spacing)

    def generate_hazard_group(self, z_position):
        """Generate a group of hazards at a given Z position."""
        # Randomly select hazard types
        hazard_types = ['rotating_arm', 'moving_block', 'expanding_obstacle']
        selected_type = random.choice(hazard_types)
        
        self.create_hazard(selected_type, z_position)

    def create_hazard(self, hazard_type, z_position):
        """Create a specific type of hazard."""
        hazard_id = self.hazard_id_counter
        self.hazard_id_counter += 1
        
        if hazard_type == 'rotating_arm':
            # Rotating arm hazard
            x_pos = random.choice([-2.0, 0.0, 2.0])
            axis = random.choice(['x', 'y', 'z'])
            
            hazard = {
                'type': 'rotating_arm',
                'id': hazard_id,
                'x': x_pos,
                'z': z_position,
                'axis': axis,
                'color': (0.8, 0.2, 0.2),  # Red
                'length': 2.0,
                'width': 0.2
            }
            self.hazards.append(hazard)
            # Initialize rotation angle variable
            self.rotating_arm_angles[hazard_id] = 0.0
            
        elif hazard_type == 'moving_block':
            # Moving block hazard
            base_x = random.choice([-2.5, 0.0, 2.5])
            direction = random.choice([1, -1])
            
            hazard = {
                'type': 'moving_block',
                'id': hazard_id,
                'base_x': base_x,
                'z': z_position,
                'direction': direction,
                'color': (0.8, 0.6, 0.0),  # Orange
                'size': 1.0
            }
            self.hazards.append(hazard)
            # Initialize position variable
            self.moving_block_positions[hazard_id] = 0.0
            
        elif hazard_type == 'expanding_obstacle':
            # Expanding/shrinking obstacle
            x_pos = random.choice([-1.5, 0.0, 1.5])
            
            hazard = {
                'type': 'expanding_obstacle',
                'id': hazard_id,
                'x': x_pos,
                'z': z_position,
                'color': (0.8, 0.0, 0.8),  # Magenta
                'base_size': 1.0
            }
            self.hazards.append(hazard)
            # Initialize scale variable
            self.expanding_obstacle_scales[hazard_id] = 1.0
            self.expanding_directions[hazard_id] = 1  # Start expanding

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

    def render_rotating_arm(self, hazard, delta_time, lighting_system=None):
        """Render a rotating arm hazard with lighting."""
        hazard_id = hazard['id']
        
        # Update rotation angle variable (Python variable, no timer)
        current_angle = self.rotating_arm_angles[hazard_id]
        current_angle += self.rotation_speed * delta_time
        if current_angle >= 360.0:
            current_angle -= 360.0
        
        # Store updated angle
        self.rotating_arm_angles[hazard_id] = current_angle
        
        # Render arm with lighting
        glPushMatrix()
        base_color = hazard['color']
        if lighting_system:
            # Danger zones make hazards glow brighter
            zone_mod = lighting_system.get_zone_color_modifier()
            modified_color = (
                min(1.0, base_color[0] * (1.0 + zone_mod[0] * 0.5)),
                min(1.0, base_color[1] * (1.0 + zone_mod[1] * 0.5)),
                min(1.0, base_color[2] * (1.0 + zone_mod[2] * 0.5))
            )
            lit_color = lighting_system.apply_lighting_to_object(modified_color, 1.5, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Translate to position
        glTranslatef(hazard['x'], 1.5, hazard['z'])
        
        # Rotate based on axis
        axis = hazard['axis']
        if axis == 'x':
            glRotatef(current_angle, 1.0, 0.0, 0.0)
        elif axis == 'y':
            glRotatef(current_angle, 0.0, 1.0, 0.0)
        else:  # 'z'
            glRotatef(current_angle, 0.0, 0.0, 1.0)
        
        # Render arm (long horizontal bar)
        self.render_cube(hazard['length'], hazard['width'], hazard['width'])
        
        glPopMatrix()

    def render_moving_block(self, hazard, delta_time, lighting_system=None):
        """Render a moving block hazard with lighting."""
        hazard_id = hazard['id']
        
        # Update position variable (Python variable, no timer)
        current_offset = self.moving_block_positions[hazard_id]
        direction = hazard['direction']
        
        current_offset += direction * self.move_speed * delta_time
        
        # Reverse direction at limits
        if current_offset >= self.move_range:
            current_offset = self.move_range
            hazard['direction'] = -1
        elif current_offset <= -self.move_range:
            current_offset = -self.move_range
            hazard['direction'] = 1
        
        # Store updated position
        self.moving_block_positions[hazard_id] = current_offset
        
        # Render block with lighting
        glPushMatrix()
        base_color = hazard['color']
        if lighting_system:
            zone_mod = lighting_system.get_zone_color_modifier()
            modified_color = (
                min(1.0, base_color[0] * zone_mod[0]),
                min(1.0, base_color[1] * zone_mod[1]),
                min(1.0, base_color[2] * zone_mod[2])
            )
            lit_color = lighting_system.apply_lighting_to_object(modified_color, hazard['size'] / 2.0, True)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Translate to position with updated offset
        x_pos = hazard['base_x'] + current_offset
        glTranslatef(x_pos, hazard['size'] / 2.0, hazard['z'])
        
        # Render block
        self.render_cube(hazard['size'], hazard['size'], hazard['size'])
        
        glPopMatrix()

    def render_expanding_obstacle(self, hazard, delta_time, lighting_system=None):
        """Render an expanding/shrinking obstacle with lighting."""
        hazard_id = hazard['id']
        
        # Update scale variable (Python variable, no timer)
        current_scale = self.expanding_obstacle_scales[hazard_id]
        direction = self.expanding_directions[hazard_id]
        
        current_scale += direction * self.expand_speed * delta_time
        
        # Reverse direction at limits
        if current_scale >= self.max_scale:
            current_scale = self.max_scale
            self.expanding_directions[hazard_id] = -1  # Start shrinking
        elif current_scale <= self.min_scale:
            current_scale = self.min_scale
            self.expanding_directions[hazard_id] = 1  # Start expanding
        
        # Store updated scale
        self.expanding_obstacle_scales[hazard_id] = current_scale
        
        # Render obstacle with lighting - pulsating effect enhanced by lighting
        glPushMatrix()
        base_color = hazard['color']
        if lighting_system:
            # Pulsating obstacles glow brighter when expanded
            scale_factor = 1.0 + (current_scale - self.min_scale) / (self.max_scale - self.min_scale) * 0.3
            zone_mod = lighting_system.get_zone_color_modifier()
            modified_color = (
                min(1.0, base_color[0] * zone_mod[0] * scale_factor),
                min(1.0, base_color[1] * zone_mod[1] * scale_factor),
                min(1.0, base_color[2] * zone_mod[2] * scale_factor)
            )
            lit_color = lighting_system.apply_lighting_to_object(
                modified_color, 
                hazard['base_size'] * current_scale / 2.0, 
                True
            )
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Translate to position
        glTranslatef(hazard['x'], hazard['base_size'] * current_scale / 2.0, hazard['z'])
        
        # Scale with updated factor (pulsating effect)
        glScalef(current_scale, current_scale, current_scale)
        
        # Render obstacle
        self.render_cube(hazard['base_size'], hazard['base_size'], hazard['base_size'])
        
        glPopMatrix()

    def render(self, delta_time, lighting_system=None):
        """Render all hazards with motion and lighting."""
        for hazard in self.hazards:
            if hazard['type'] == 'rotating_arm':
                self.render_rotating_arm(hazard, delta_time, lighting_system)
            elif hazard['type'] == 'moving_block':
                self.render_moving_block(hazard, delta_time, lighting_system)
            elif hazard['type'] == 'expanding_obstacle':
                self.render_expanding_obstacle(hazard, delta_time, lighting_system)

    def update(self, player_x, player_y, player_z):
        """Update hazard generation based on player position."""
        # Generate new hazards ahead of player
        if player_z > self.last_hazard_position - self.hazard_spacing * 2:
            self.generate_hazard_group(self.last_hazard_position + self.hazard_spacing)
            self.last_hazard_position += self.hazard_spacing
            self.remove_old_hazards(player_z)

    def remove_old_hazards(self, player_z):
        """Remove hazards that are too far behind the player."""
        removal_threshold = self.hazard_spacing * 3
        
        hazards_to_keep = []
        for hazard in self.hazards:
            if player_z - hazard['z'] <= removal_threshold:
                hazards_to_keep.append(hazard)
            else:
                # Clean up motion variables
                hazard_id = hazard['id']
                if hazard['type'] == 'rotating_arm' and hazard_id in self.rotating_arm_angles:
                    del self.rotating_arm_angles[hazard_id]
                elif hazard['type'] == 'moving_block' and hazard_id in self.moving_block_positions:
                    del self.moving_block_positions[hazard_id]
                elif hazard['type'] == 'expanding_obstacle':
                    if hazard_id in self.expanding_obstacle_scales:
                        del self.expanding_obstacle_scales[hazard_id]
                    if hazard_id in self.expanding_directions:
                        del self.expanding_directions[hazard_id]
        
        self.hazards = hazards_to_keep

    def clear_all_hazards(self):
        """Reset all hazards (useful for game restart)."""
        self.hazards.clear()
        self.rotating_arm_angles.clear()
        self.moving_block_positions.clear()
        self.expanding_obstacle_scales.clear()
        self.expanding_directions.clear()
        self.last_hazard_position = 0.0
        self.hazard_id_counter = 0

