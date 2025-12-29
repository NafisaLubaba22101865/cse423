"""
Obstacle Generator - Creates static and dynamic obstacles using ONLY allowed OpenGL functions

Static Obstacles:
- Fixed position objects (pillars, walls, safety barriers)
- Created using glTranslatef() and glScalef()
- Basic 3D primitives (cubes, cylinders)

Dynamic Obstacles:
- Moving objects (sliding blocks, rotating barriers)
- Motion controlled by Python variables updated each frame
- Uses glTranslatef() for movement, glRotatef() for rotation
- NO timers or animation functions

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

# Seed random for consistent behavior (optional)
random.seed(time.time())

class ObstacleGenerator:
    def __init__(self):
        # Static obstacles storage
        self.static_obstacles = []  # List of dicts: {'type': str, 'x': float, 'z': float, 'scale': dict}
        
        # Dynamic obstacles storage
        self.dynamic_obstacles = []  # List of dicts with position/rotation variables
        
        # Obstacle generation parameters
        self.obstacle_spacing = 20.0  # Distance between obstacle groups
        self.last_obstacle_position = 0.0
        
        # Dynamic obstacle motion variables (updated each frame)
        self.sliding_block_positions = {}  # Track position for each sliding block
        self.rotating_barrier_angles = {}  # Track rotation angle for each barrier
        
        # Motion parameters
        self.slide_speed = 2.0  # Units per second
        self.slide_range = 4.0  # How far blocks slide
        self.rotation_speed = 45.0  # Degrees per second
        self.dynamic_obstacle_id_counter = 0

    def generate_initial_obstacles(self):
        """Generate initial obstacles using loops (not hardcoded)."""
        # Start obstacles ahead of player (not at starting position)
        for i in range(5):
            z_pos = 30.0 + (i * self.obstacle_spacing)  # Start at Z=30, not Z=0
            self.generate_obstacle_group(z_pos)
        self.last_obstacle_position = 30.0 + (4 * self.obstacle_spacing)

    def generate_obstacle_group(self, z_position):
        """
        Generate a group of obstacles at a given Z position.
        Uses loops and random selection (not hardcoded).
        """
        # Randomly select obstacle types
        obstacle_types = ['pillar', 'wall', 'barrier', 'sliding_block', 'rotating_barrier']
        selected_type = random.choice(obstacle_types)
        
        if selected_type in ['pillar', 'wall', 'barrier']:
            # Static obstacle
            self.create_static_obstacle(selected_type, z_position)
        else:
            # Dynamic obstacle
            self.create_dynamic_obstacle(selected_type, z_position)

    def create_static_obstacle(self, obstacle_type, z_position):
        """Create a static obstacle at the given position."""
        if obstacle_type == 'pillar':
            # Create pillar (cylinder) - can be on left, right, or center
            side = random.choice([-1, 0, 1])  # -1 = left, 0 = center, 1 = right
            x_pos = side * 2.5 if side != 0 else 0.0
            
            obstacle = {
                'type': 'pillar',
                'x': x_pos,
                'z': z_position,
                'scale': {'x': 0.5, 'y': 3.0, 'z': 0.5},  # Tall and thin
                'color': (0.6, 0.6, 0.6)  # Gray
            }
            self.static_obstacles.append(obstacle)
            
        elif obstacle_type == 'wall':
            # Create wall (scaled cube) - blocks one side
            side = random.choice([-1, 1])  # Left or right side
            x_pos = side * 1.5
            
            obstacle = {
                'type': 'wall',
                'x': x_pos,
                'z': z_position,
                'scale': {'x': 0.3, 'y': 2.0, 'z': 3.0},  # Long, tall, thin
                'color': (0.4, 0.4, 0.4)  # Dark gray
            }
            self.static_obstacles.append(obstacle)
            
        elif obstacle_type == 'barrier':
            # Create safety barrier (scaled cube) - low barrier
            x_pos = random.choice([-1.5, 0.0, 1.5])  # Random position
            
            obstacle = {
                'type': 'barrier',
                'x': x_pos,
                'z': z_position,
                'scale': {'x': 1.0, 'y': 0.5, 'z': 0.3},  # Wide, low, thin
                'color': (1.0, 0.8, 0.0)  # Yellow/orange
            }
            self.static_obstacles.append(obstacle)

    def create_dynamic_obstacle(self, obstacle_type, z_position):
        """Create a dynamic obstacle with motion variables."""
        obstacle_id = self.dynamic_obstacle_id_counter
        self.dynamic_obstacle_id_counter += 1
        
        if obstacle_type == 'sliding_block':
            # Sliding block that moves back and forth
            x_pos = random.choice([-2.0, 0.0, 2.0])  # Starting position
            
            obstacle = {
                'type': 'sliding_block',
                'id': obstacle_id,
                'base_x': x_pos,  # Base position
                'z': z_position,
                'scale': {'x': 0.8, 'y': 1.5, 'z': 0.8},
                'color': (0.8, 0.2, 0.2),  # Red
                'direction': 1  # 1 = moving right, -1 = moving left
            }
            self.dynamic_obstacles.append(obstacle)
            # Initialize position variable for this block
            self.sliding_block_positions[obstacle_id] = 0.0  # Offset from base_x
            
        elif obstacle_type == 'rotating_barrier':
            # Rotating barrier that spins continuously
            x_pos = random.choice([-1.5, 0.0, 1.5])
            
            obstacle = {
                'type': 'rotating_barrier',
                'id': obstacle_id,
                'x': x_pos,
                'z': z_position,
                'scale': {'x': 0.2, 'y': 2.5, 'z': 0.2},  # Tall, thin barrier
                'color': (0.2, 0.8, 0.2),  # Green
                'axis': random.choice(['x', 'y', 'z'])  # Rotation axis
            }
            self.dynamic_obstacles.append(obstacle)
            # Initialize rotation angle variable for this barrier
            self.rotating_barrier_angles[obstacle_id] = 0.0  # Current angle in degrees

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

    def render_cylinder(self, radius, height, segments=16):
        """Render a cylinder using ONLY allowed OpenGL functions."""
        half_height = height / 2.0

        # Side faces
        glBegin(GL_QUAD_STRIP)
        for i in range(segments + 1):
            angle = 2.0 * math.pi * i / segments
            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            
            glVertex3f(x, -half_height, z)
            glVertex3f(x, half_height, z)
        glEnd()

        # Top cap
        glBegin(GL_TRIANGLE_FAN)
        glVertex3f(0.0, half_height, 0.0)
        for i in range(segments + 1):
            angle = 2.0 * math.pi * i / segments
            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            glVertex3f(x, half_height, z)
        glEnd()

        # Bottom cap
        glBegin(GL_TRIANGLE_FAN)
        glVertex3f(0.0, -half_height, 0.0)
        for i in range(segments, -1, -1):
            angle = 2.0 * math.pi * i / segments
            x = math.cos(angle) * radius
            z = math.sin(angle) * radius
            glVertex3f(x, -half_height, z)
        glEnd()

    def render_static_obstacle(self, obstacle, lighting_system=None, event_system=None):
        """Render a static obstacle using transformations with lighting and power cut zones."""
        glPushMatrix()
        
        # Get base color
        base_color = obstacle['color']
        
        # Apply power cut zone darkness (uses glColor3f())
        if event_system:
            base_color = event_system.get_color_modifier(base_color, obstacle['z'])
        
        # Apply lighting using glColor3f() color changes
        if lighting_system:
            # Apply zone-based color modification (danger zones = red tint)
            zone_mod = lighting_system.get_zone_color_modifier()
            modified_color = (
                min(1.0, base_color[0] * zone_mod[0]),
                min(1.0, base_color[1] * zone_mod[1]),
                min(1.0, base_color[2] * zone_mod[2])
            )
            # Apply lighting effect (highlights/shadows)
            lit_color = lighting_system.apply_lighting_to_object(
                modified_color, 
                obstacle['scale']['y'] / 2.0, 
                False
            )
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Translate to position
        glTranslatef(obstacle['x'], obstacle['scale']['y'] / 2.0, obstacle['z'])
        
        # Scale the object
        glScalef(obstacle['scale']['x'], obstacle['scale']['y'], obstacle['scale']['z'])
        
        # Render based on type
        if obstacle['type'] == 'pillar':
            # Render as cylinder (scaled cube for simplicity, or use cylinder)
            self.render_cylinder(0.5, 1.0, 16)
        elif obstacle['type'] in ['wall', 'barrier']:
            # Render as cube
            self.render_cube(1.0, 1.0, 1.0)  # Will be scaled by glScalef
        
        glPopMatrix()

    def render_dynamic_obstacle(self, obstacle, delta_time, lighting_system=None, event_system=None, speed_multiplier=1.0):
        """Render a dynamic obstacle with motion applied, lighting, and power cut zones."""
        glPushMatrix()
        
        # Get base color
        base_color = obstacle['color']
        
        # Apply power cut zone darkness (uses glColor3f())
        if event_system:
            base_color = event_system.get_color_modifier(base_color, obstacle['z'])
        
        # Apply lighting using glColor3f() color changes
        if lighting_system:
            # Apply zone-based color modification
            zone_mod = lighting_system.get_zone_color_modifier()
            modified_color = (
                min(1.0, base_color[0] * zone_mod[0]),
                min(1.0, base_color[1] * zone_mod[1]),
                min(1.0, base_color[2] * zone_mod[2])
            )
            # Apply lighting effect
            y_pos = obstacle.get('scale', {}).get('y', 1.0) / 2.0 if 'scale' in obstacle else 0.5
            lit_color = lighting_system.apply_lighting_to_object(modified_color, y_pos, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        if obstacle['type'] == 'sliding_block':
            # Update position variable (Python variable, no timer function)
            obstacle_id = obstacle['id']
            current_offset = self.sliding_block_positions[obstacle_id]
            
            # Update offset based on direction and time (with speed multiplier)
            current_offset += obstacle['direction'] * self.slide_speed * speed_multiplier * delta_time
            
            # Reverse direction if at limits
            if current_offset >= self.slide_range:
                current_offset = self.slide_range
                obstacle['direction'] = -1
            elif current_offset <= -self.slide_range:
                current_offset = -self.slide_range
                obstacle['direction'] = 1
            
            # Store updated position
            self.sliding_block_positions[obstacle_id] = current_offset
            
            # Calculate actual position
            x_pos = obstacle['base_x'] + current_offset
            
            # Apply transformations
            glTranslatef(x_pos, obstacle['scale']['y'] / 2.0, obstacle['z'])
            glScalef(obstacle['scale']['x'], obstacle['scale']['y'], obstacle['scale']['z'])
            self.render_cube(1.0, 1.0, 1.0)
            
        elif obstacle['type'] == 'rotating_barrier':
            # Update rotation angle variable (Python variable, no timer function)
            obstacle_id = obstacle['id']
            current_angle = self.rotating_barrier_angles[obstacle_id]
            
            # Update angle based on time (with speed multiplier)
            current_angle += self.rotation_speed * speed_multiplier * delta_time
            if current_angle >= 360.0:
                current_angle -= 360.0
            
            # Store updated angle
            self.rotating_barrier_angles[obstacle_id] = current_angle
            
            # Apply transformations
            glTranslatef(obstacle['x'], obstacle['scale']['y'] / 2.0, obstacle['z'])
            
            # Rotate based on axis
            axis = obstacle['axis']
            if axis == 'x':
                glRotatef(current_angle, 1.0, 0.0, 0.0)
            elif axis == 'y':
                glRotatef(current_angle, 0.0, 1.0, 0.0)
            else:  # 'z'
                glRotatef(current_angle, 0.0, 0.0, 1.0)
            
            glScalef(obstacle['scale']['x'], obstacle['scale']['y'], obstacle['scale']['z'])
            self.render_cube(1.0, 1.0, 1.0)
        
        glPopMatrix()

    def render(self, delta_time, lighting_system=None, event_system=None, speed_multiplier=1.0):
        """Render all obstacles (static and dynamic) with lighting and event effects."""
        # Render static obstacles
        for obstacle in self.static_obstacles:
            self.render_static_obstacle(obstacle, lighting_system, event_system)
        
        # Render dynamic obstacles (with motion and speed multiplier)
        for obstacle in self.dynamic_obstacles:
            self.render_dynamic_obstacle(obstacle, delta_time, lighting_system, event_system, speed_multiplier)

    def update(self, player_x, player_y, player_z, event_system=None):
        """Update obstacle generation based on player position."""
        # Get rush hour multiplier from event system
        obstacle_multiplier = 1.0
        if event_system:
            multipliers = event_system.get_rush_hour_multipliers()
            obstacle_multiplier = multipliers['obstacle_multiplier']
        
        # Generate new obstacles ahead of player
        if player_z > self.last_obstacle_position - self.obstacle_spacing * 2:
            new_z = self.last_obstacle_position + self.obstacle_spacing
            self.generate_obstacle_group(new_z)
            
            # Rush Hour: Generate additional obstacles
            if obstacle_multiplier > 1.0:
                num_extra = int(obstacle_multiplier) - 1
                for i in range(num_extra):
                    extra_z = new_z + (i * 5.0)  # Space them out
                    self.generate_obstacle_group(extra_z)
            
            self.last_obstacle_position = new_z
            self.remove_old_obstacles(player_z)

    def remove_old_obstacles(self, player_z):
        """Remove obstacles that are too far behind the player."""
        removal_threshold = self.obstacle_spacing * 3
        
        # Remove static obstacles
        self.static_obstacles = [
            obs for obs in self.static_obstacles
            if not (player_z - obs['z'] > removal_threshold)
        ]
        
        # Remove dynamic obstacles and their motion variables
        obstacles_to_keep = []
        for obstacle in self.dynamic_obstacles:
            if player_z - obstacle['z'] <= removal_threshold:
                obstacles_to_keep.append(obstacle)
            else:
                # Clean up motion variables
                obstacle_id = obstacle['id']
                if obstacle['type'] == 'sliding_block' and obstacle_id in self.sliding_block_positions:
                    del self.sliding_block_positions[obstacle_id]
                elif obstacle['type'] == 'rotating_barrier' and obstacle_id in self.rotating_barrier_angles:
                    del self.rotating_barrier_angles[obstacle_id]
        
        self.dynamic_obstacles = obstacles_to_keep

    def clear_all_obstacles(self):
        """Reset all obstacles (useful for game restart)."""
        self.static_obstacles.clear()
        self.dynamic_obstacles.clear()
        self.sliding_block_positions.clear()
        self.rotating_barrier_angles.clear()
        self.last_obstacle_position = 0.0
        self.dynamic_obstacle_id_counter = 0

