"""
Train Generator - Creates moving metro trains using ONLY allowed OpenGL functions

Moving Metro Trains:
- Major dynamic elements that travel back and forth along the track
- Constructed using cuboids (train body and compartments)
- Movement controlled by Python variables updated each frame
- Reverses direction at boundaries
- Uses glTranslatef() for positioning
- NO animation or timer functions

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef(), glRotatef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import random
import time

class TrainGenerator:
    def __init__(self):
        # Train storage
        self.trains = []  # List of train dictionaries
        
        # Train generation parameters
        self.train_spacing = 100.0  # Distance between trains
        self.last_train_position = 0.0
        
        # Train motion variables (updated each frame)
        self.train_positions = {}  # Track Z position for each train
        self.train_directions = {}  # Track direction for each train (1 = forward, -1 = backward)
        
        # Train parameters
        self.train_speed = 15.0  # Units per second
        self.train_length = 20.0  # Length of train
        self.train_width = 2.5  # Width of train
        self.train_height = 3.0  # Height of train
        self.track_start = -50.0  # Start of track boundary
        self.track_end = 200.0  # End of track boundary (will extend dynamically)
        self.train_id_counter = 0
        
        # Random seed
        random.seed(time.time())

    def generate_initial_trains(self):
        """Generate initial trains using loops (not hardcoded)."""
        # Start trains ahead of player - more trains for bustling urban environment
        for i in range(4):  # More trains for vibrant urban scene
            z_pos = 50.0 + (i * self.train_spacing)  # Start at Z=50, not Z=0
            self.generate_train(z_pos)
        self.last_train_position = 50.0 + (3 * self.train_spacing)

    def generate_train(self, z_position):
        """Create a new train at the given Z position."""
        train_id = self.train_id_counter
        self.train_id_counter += 1
        
        # Randomly determine initial direction
        initial_direction = random.choice([1, -1])  # 1 = forward, -1 = backward
        
        # Vibrant urban train colors with graffiti aesthetic
        colors = [
            (0.9, 0.1, 0.3),  # Bright red
            (0.1, 0.3, 0.9),  # Bright blue
            (0.1, 0.9, 0.3),  # Bright green
            (0.9, 0.9, 0.1),  # Bright yellow
            (0.9, 0.5, 0.1),  # Bright orange
            (0.7, 0.1, 0.9),  # Bright purple
        ]
        train_color = random.choice(colors)
        
        # Assign to one of three parallel tracks (EXACTLY aligned with lane positions)
        # Trains must ONLY move inside rail lanes - these are the exact lane X positions
        track_offsets = [-6.0, 0.0, 6.0]  # Left, Middle, Right lanes
        x_position = random.choice(track_offsets)
        # Ensure train is exactly aligned with lane (no floating or offset)
        
        train = {
            'id': train_id,
            'initial_z': z_position,
            'z': z_position,  # Current Z position
            'x': x_position,  # X position for parallel tracks
            'direction': initial_direction,
            'color': train_color,  # Vibrant urban color
            'window_color': (0.1, 0.1, 0.1),  # Dark windows
            'graffiti_pattern': random.choice(['stripes', 'blocks', 'dots'])  # Graffiti style
        }
        
        self.trains.append(train)
        
        # Initialize motion variables
        self.train_positions[train_id] = z_position
        self.train_directions[train_id] = initial_direction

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

    def render_train(self, train, delta_time, lighting_system=None, event_system=None, speed_multiplier=1.0):
        """Render a complete train with compartments, lighting, and rush hour speed."""
        train_id = train['id']
        
        # Get train speed (rush hour multiplier from event system + game speed multiplier)
        train_speed = self.train_speed * speed_multiplier
        if event_system:
            multipliers = event_system.get_rush_hour_multipliers()
            train_speed *= multipliers['train_speed_multiplier']
        
        # Update train position variable (Python variable, no timer)
        current_z = self.train_positions[train_id]
        direction = self.train_directions[train_id]
        
        # Update position based on direction and time (with rush hour speed + speed multiplier)
        current_z += direction * train_speed * delta_time
        
        # Reverse direction at boundaries
        if current_z >= self.track_end:
            current_z = self.track_end
            direction = -1  # Reverse to go backward
        elif current_z <= self.track_start:
            current_z = self.track_start
            direction = 1  # Reverse to go forward
        
        # Store updated values
        self.train_positions[train_id] = current_z
        self.train_directions[train_id] = direction
        train['z'] = current_z
        
        # Render train using transformations
        glPushMatrix()
        
        # Translate to train position (EXACTLY on lane - train['x'] is lane-aligned)
        # train['x'] is one of: -6.0 (left), 0.0 (middle), 6.0 (right)
        glTranslatef(train['x'], self.train_height / 2.0, current_z)
        
        # Render train body (main compartment) with lighting and graffiti
        base_color = train['color']
        if lighting_system:
            # Apply lighting - top gets highlight, sides get ambient
            lit_color = lighting_system.apply_lighting_to_object(base_color, self.train_height / 2.0, True)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        self.render_cube(self.train_width, self.train_height, self.train_length)
        
        # Render graffiti tags on train sides (street art aesthetic)
        self.render_graffiti(train, lighting_system, event_system)
        
        # Render train compartments (multiple cars)
        num_compartments = 3
        compartment_length = self.train_length / num_compartments
        compartment_spacing = self.train_length / num_compartments
        
        for i in range(1, num_compartments):
            # Position each compartment
            glPushMatrix()
            offset_z = (i - num_compartments / 2.0) * compartment_spacing
            glTranslatef(0.0, 0.0, offset_z)
            
            # Render compartment body
            glColor3f(train['color'][0], train['color'][1], train['color'][2])
            self.render_cube(self.train_width * 0.95, self.train_height * 0.95, compartment_length * 0.8)
            
            # Render windows on sides
            glColor3f(train['window_color'][0], train['window_color'][1], train['window_color'][2])
            # Left side windows
            glPushMatrix()
            glTranslatef(-self.train_width / 2.0 - 0.05, 0.3, 0.0)
            self.render_cube(0.1, 0.4, compartment_length * 0.6)
            glPopMatrix()
            # Right side windows
            glPushMatrix()
            glTranslatef(self.train_width / 2.0 + 0.05, 0.3, 0.0)
            self.render_cube(0.1, 0.4, compartment_length * 0.6)
            glPopMatrix()
            
            glPopMatrix()
        
        # Render train front/back details
        glPushMatrix()
        glTranslatef(0.0, 0.0, self.train_length / 2.0)
        glColor3f(0.1, 0.1, 0.1)  # Dark front
        self.render_cube(self.train_width, self.train_height, 0.5)
        glPopMatrix()
        
        glPushMatrix()
        glTranslatef(0.0, 0.0, -self.train_length / 2.0)
        glColor3f(0.1, 0.1, 0.1)  # Dark back
        self.render_cube(self.train_width, self.train_height, 0.5)
        glPopMatrix()
        
        glPopMatrix()
    
    def render_graffiti(self, train, lighting_system=None, event_system=None):
        """Render colorful graffiti tags on train sides (street art aesthetic)."""
        glPushMatrix()
        
        # Graffiti colors - vibrant street art palette
        graffiti_colors = [
            (1.0, 0.2, 0.2),  # Bright red
            (0.2, 0.2, 1.0),  # Bright blue
            (1.0, 1.0, 0.2),  # Bright yellow
            (1.0, 0.5, 0.0),  # Bright orange
            (0.8, 0.0, 1.0),  # Bright purple
            (0.0, 1.0, 0.5),  # Bright cyan
        ]
        
        pattern = train.get('graffiti_pattern', 'stripes')
        
        if pattern == 'stripes':
            # Horizontal stripes on sides
            num_stripes = 4
            stripe_height = self.train_height / num_stripes
            for i in range(num_stripes):
                color = graffiti_colors[i % len(graffiti_colors)]
                if event_system:
                    color = event_system.get_color_modifier(color, train['z'])
                if lighting_system:
                    color = lighting_system.apply_lighting_to_object(color, (i + 0.5) * stripe_height, False)
                glColor3f(color[0], color[1], color[2])
                
                # Left side stripe
                glPushMatrix()
                glTranslatef(-self.train_width / 2.0 - 0.05, -self.train_height / 2.0 + (i + 0.5) * stripe_height, 0.0)
                glScalef(0.1, stripe_height * 0.8, self.train_length * 0.9)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
                
                # Right side stripe
                glPushMatrix()
                glTranslatef(self.train_width / 2.0 + 0.05, -self.train_height / 2.0 + (i + 0.5) * stripe_height, 0.0)
                glScalef(0.1, stripe_height * 0.8, self.train_length * 0.9)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        elif pattern == 'blocks':
            # Colorful blocks pattern
            block_size = self.train_length / 3.0
            for i in range(3):
                color = graffiti_colors[i % len(graffiti_colors)]
                if event_system:
                    color = event_system.get_color_modifier(color, train['z'])
                if lighting_system:
                    color = lighting_system.apply_lighting_to_object(color, self.train_height / 2.0, False)
                glColor3f(color[0], color[1], color[2])
                
                # Left side block
                glPushMatrix()
                glTranslatef(-self.train_width / 2.0 - 0.05, 0.0, -self.train_length / 2.0 + (i + 0.5) * block_size)
                glScalef(0.1, self.train_height * 0.7, block_size * 0.8)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        elif pattern == 'dots':
            # Polka dot pattern
            dot_spacing = self.train_length / 4.0
            for i in range(4):
                color = graffiti_colors[i % len(graffiti_colors)]
                if event_system:
                    color = event_system.get_color_modifier(color, train['z'])
                if lighting_system:
                    color = lighting_system.apply_lighting_to_object(color, self.train_height / 2.0, True)
                glColor3f(color[0], color[1], color[2])
                
                # Left side dot
                glPushMatrix()
                glTranslatef(-self.train_width / 2.0 - 0.05, 0.0, -self.train_length / 2.0 + (i + 0.5) * dot_spacing)
                glScalef(0.15, 0.3, 0.3)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        glPopMatrix()

    def render(self, delta_time, lighting_system=None, event_system=None, speed_multiplier=1.0):
        """Render all trains with motion, lighting, and event effects."""
        for train in self.trains:
            self.render_train(train, delta_time, lighting_system, event_system, speed_multiplier)

    def update(self, player_x, player_y, player_z):
        """Update train generation based on player position."""
        # Extend track boundaries as player moves
        if player_z > self.track_end - 50.0:
            self.track_end = player_z + 100.0
        
        # Generate new trains ahead of player
        if player_z > self.last_train_position - self.train_spacing * 2:
            self.generate_train(self.last_train_position + self.train_spacing)
            self.last_train_position += self.train_spacing
            self.remove_old_trains(player_z)

    def remove_old_trains(self, player_z):
        """Remove trains that are too far behind the player."""
        removal_threshold = self.train_spacing * 3
        
        trains_to_keep = []
        for train in self.trains:
            if player_z - train['z'] <= removal_threshold:
                trains_to_keep.append(train)
            else:
                # Clean up motion variables
                train_id = train['id']
                if train_id in self.train_positions:
                    del self.train_positions[train_id]
                if train_id in self.train_directions:
                    del self.train_directions[train_id]
        
        self.trains = trains_to_keep

    def clear_all_trains(self):
        """Reset all trains (useful for game restart)."""
        self.trains.clear()
        self.train_positions.clear()
        self.train_directions.clear()
        self.last_train_position = 0.0
        self.train_id_counter = 0

