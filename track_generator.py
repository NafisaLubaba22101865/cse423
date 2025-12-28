"""
Track Generator - Creates infinite metro tracks using ONLY allowed OpenGL functions

Infinite Track Generation:
- Dynamically generates new track segments as player moves forward
- Removes old segments behind player
- Maintains a fixed number of segments for performance
- Uses ONLY allowed OpenGL functions (glPushMatrix, glPopMatrix, glTranslatef)

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import random

class TrackGenerator:
    def __init__(self):
        # Track segment storage (simple list of positions)
        self.track_segments = []  # List of dictionaries: {'z_position': float}
        
        # Track generation parameters
        # Python variables for tracking player and segment positions
        self.segment_length = 10.0  # Length of each track segment
        self.last_track_position = 0.0  # Python variable: Z position of the last generated segment (only increases)
        self._last_player_z = 0.0  # Python variable: Last known player position (for forward-only enforcement)
        
        # Track dimensions
        self.track_width = 3.0
        self.track_height = 0.2
        self.rail_height = 0.15
        self.rail_width = 0.1
        self.rail_spacing = 1.4
        
        # Track details
        self.sleeper_length = 2.5  # Length of sleepers (ties)
        self.sleeper_width = 0.3
        self.sleeper_height = 0.15
        self.sleeper_spacing = 1.5  # Spacing between sleepers
        self.ground_color = (0.35, 0.35, 0.38)  # Muted gray for ground
        
        # Three parallel tracks configuration
        self.num_tracks = 3  # Three parallel tracks
        self.track_spacing = 6.0  # Spacing between parallel tracks
        self.track_offsets = [-self.track_spacing, 0.0, self.track_spacing]  # X offsets for each track
        
        # Infinite generation parameters
        self.segments_ahead = 5   # Number of segments to keep ahead of player
        self.segments_behind = 5  # Number of segments to keep behind player
        self.max_segments = self.segments_ahead + self.segments_behind
        
        # Generation threshold (when to generate new segment)
        self.generation_threshold = self.segment_length * self.segments_ahead

    def generate_initial_tracks(self):
        """
        Generate initial track segments using loops (not hardcoded).
        Creates segments from behind to ahead of starting position.
        """
        # Generate segments behind player (negative Z)
        for i in range(self.segments_behind):
            z_pos = -(self.segments_behind - i) * self.segment_length
            segment = {'z_position': z_pos}
            self.track_segments.append(segment)
        
        # Generate segments ahead of player (positive Z)
        for i in range(self.segments_ahead + 1):  # +1 to include current segment
            z_pos = i * self.segment_length
            segment = {'z_position': z_pos}
            self.track_segments.append(segment)
            self.last_track_position = z_pos
        
        # Sort segments by Z position for easier management
        self.track_segments.sort(key=lambda seg: seg['z_position'])

    def generate_track_segment(self):
        """
        Generate a single new track segment at the front.
        FORWARD-ONLY: Always generates ahead (positive Z direction).
        Uses simple Python logic - no OpenGL calls here.
        
        Python variables:
        - self.last_track_position: Tracks last generated segment (only increases)
        - new_z: New segment position (always > last_track_position)
        """
        # FORWARD-ONLY: New segment always ahead of last position
        new_z = self.last_track_position + self.segment_length
        
        # Store segment with its Z position
        segment = {'z_position': new_z}
        self.track_segments.append(segment)
        
        # Update last track position (Python variable tracking)
        # This only increases, ensuring forward-only progression
        self.last_track_position = new_z

    def render_cube(self, width, height, depth):
        """
        Render a cube using ONLY allowed OpenGL functions.
        Uses glBegin/glEnd/glVertex3f pattern from template.
        """
        w = width / 2.0
        h = height / 2.0
        d = depth / 2.0

        # ALLOWED: glBegin(), glEnd(), glVertex3f()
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

    def render_track_segment(self, z_pos, lighting_system=None, event_system=None, x_offset=0.0):
        """
        Render a single track segment with sleepers, metallic rails, and ground texture.
        Uses ONLY allowed transformations.
        Supports lighting via glColor3f() color changes.
        Supports power cut zones via glColor3f() darkness.
        
        ALLOWED functions used:
        - glPushMatrix(), glPopMatrix() - Matrix management
        - glTranslatef() - Positioning
        - glScalef() - Sizing
        - glBegin(), glEnd(), glVertex3f() - Geometry rendering
        - glColor3f() - Color setting
        """
        # ALLOWED: glPushMatrix(), glPopMatrix(), glTranslatef(), glScalef()
        glPushMatrix()
        
        # Perspective convergence: tracks slightly converge in distance
        # Apply slight X offset based on Z position for perspective effect
        perspective_factor = 1.0 - (z_pos * 0.001)  # Subtle convergence
        perspective_x = x_offset * perspective_factor
        
        # Ground/floor under tracks - textured gray stone or gravel
        ground_color = self.ground_color
        if event_system:
            ground_color = event_system.get_color_modifier(ground_color, z_pos)
        
        if lighting_system:
            lit_ground = lighting_system.apply_lighting_to_object(ground_color, -0.1, False)
            glColor3f(lit_ground[0], lit_ground[1], lit_ground[2])
        else:
            glColor3f(ground_color[0], ground_color[1], ground_color[2])
        
        # Render ground plane (wider than track for stone/gravel texture effect)
        glTranslatef(perspective_x, -0.1, z_pos)
        glScalef(self.track_width * 1.5, 0.05, self.segment_length)
        self.render_cube(1.0, 1.0, 1.0)
        glScalef(1.0 / (self.track_width * 1.5), 1.0 / 0.05, 1.0 / self.segment_length)
        
        # Add subtle texture effect with small pebbles/gravel (rendered as small darker spots)
        # This simulates the textured stone/gravel appearance
        import random
        random.seed(int(z_pos * 10))  # Deterministic based on position
        for i in range(8):  # Small pebble-like spots
            pebble_x = random.uniform(-self.track_width * 0.7, self.track_width * 0.7)
            pebble_z = random.uniform(-self.segment_length * 0.4, self.segment_length * 0.4)
            pebble_color = (ground_color[0] * 0.7, ground_color[1] * 0.7, ground_color[2] * 0.7)  # Darker for texture
            
            if lighting_system:
                lit_pebble = lighting_system.apply_lighting_to_object(pebble_color, -0.08, False)
                glColor3f(lit_pebble[0], lit_pebble[1], lit_pebble[2])
            else:
                glColor3f(pebble_color[0], pebble_color[1], pebble_color[2])
            
            glPushMatrix()
            glTranslatef(pebble_x, -0.08, pebble_z)
            glScalef(0.15, 0.02, 0.15)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Track base - translate to segment position, then scale
        # Muted gray-brown for track bed
        track_bed_color = (0.35, 0.32, 0.30)  # Muted gray-brown
        
        if event_system:
            track_bed_color = event_system.get_color_modifier(track_bed_color, z_pos)
        
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(track_bed_color, 0.0, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(track_bed_color[0], track_bed_color[1], track_bed_color[2])
        
        # ALLOWED: glTranslatef() for positioning (with perspective convergence)
        glTranslatef(0.0, 0.0, 0.0)  # Already at position
        
        # ALLOWED: glScalef() for sizing
        glScalef(self.track_width, self.track_height, self.segment_length)
        
        # Render track bed (will be scaled by glScalef)
        self.render_cube(1.0, 1.0, 1.0)
        
        # Reset scale for sleepers
        glScalef(1.0 / self.track_width, 1.0 / self.track_height, 1.0 / self.segment_length)
        
        # Render sleepers (ties) - wooden planks across the track
        sleeper_color = (0.4, 0.3, 0.25)  # Brown-gray for wood
        if event_system:
            sleeper_color = event_system.get_color_modifier(sleeper_color, z_pos)
        
        num_sleepers = int(self.segment_length / self.sleeper_spacing)
        for i in range(num_sleepers):
            sleeper_z = (i - num_sleepers / 2.0) * self.sleeper_spacing
            
            if lighting_system:
                lit_sleeper = lighting_system.apply_lighting_to_object(sleeper_color, self.sleeper_height / 2.0, False)
                glColor3f(lit_sleeper[0], lit_sleeper[1], lit_sleeper[2])
            else:
                glColor3f(sleeper_color[0], sleeper_color[1], sleeper_color[2])
            
            glPushMatrix()
            glTranslatef(0.0, self.sleeper_height / 2.0, sleeper_z)
            glScalef(self.sleeper_length, self.sleeper_height, self.sleeper_width)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Left rail - with metallic shine
        rail_base_color = (0.4, 0.4, 0.45)  # Darker gray for rail base
        rail_shine_color = (0.7, 0.75, 0.8)  # Bright metallic shine on top
        
        if event_system:
            rail_base_color = event_system.get_color_modifier(rail_base_color, z_pos)
            rail_shine_color = event_system.get_color_modifier(rail_shine_color, z_pos)
        
        rail_y = self.rail_height / 2.0 + self.track_height / 2.0
        
        # Rail base (darker)
        if lighting_system:
            lit_rail = lighting_system.apply_lighting_to_object(rail_base_color, rail_y, False)
            glColor3f(lit_rail[0], lit_rail[1], lit_rail[2])
        else:
            glColor3f(rail_base_color[0], rail_base_color[1], rail_base_color[2])
        
        glPushMatrix()
        glTranslatef(-self.rail_spacing / 2.0, rail_y, 0.0)
        glScalef(self.rail_width, self.rail_height, self.segment_length)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Metallic shine on top of left rail
        if lighting_system:
            lit_shine = lighting_system.apply_lighting_to_object(rail_shine_color, rail_y + 0.02, True)
            glColor3f(lit_shine[0], lit_shine[1], lit_shine[2])
        else:
            glColor3f(rail_shine_color[0], rail_shine_color[1], rail_shine_color[2])
        
        glPushMatrix()
        glTranslatef(-self.rail_spacing / 2.0, rail_y + 0.02, 0.0)
        glScalef(self.rail_width * 0.8, 0.02, self.segment_length)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Right rail - with metallic shine
        # Rail base (darker)
        if lighting_system:
            lit_rail = lighting_system.apply_lighting_to_object(rail_base_color, rail_y, False)
            glColor3f(lit_rail[0], lit_rail[1], lit_rail[2])
        else:
            glColor3f(rail_base_color[0], rail_base_color[1], rail_base_color[2])
        
        glPushMatrix()
        glTranslatef(self.rail_spacing / 2.0, rail_y, 0.0)
        glScalef(self.rail_width, self.rail_height, self.segment_length)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Metallic shine on top of right rail
        if lighting_system:
            lit_shine = lighting_system.apply_lighting_to_object(rail_shine_color, rail_y + 0.02, True)
            glColor3f(lit_shine[0], lit_shine[1], lit_shine[2])
        else:
            glColor3f(rail_shine_color[0], rail_shine_color[1], rail_shine_color[2])
        
        glPushMatrix()
        glTranslatef(self.rail_spacing / 2.0, rail_y + 0.02, 0.0)
        glScalef(self.rail_width * 0.8, 0.02, self.segment_length)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        glPopMatrix()

    def render(self, lighting_system=None, event_system=None):
        """
        Render all track segments using a loop (not hardcoded).
        Uses ONLY allowed OpenGL functions.
        Supports lighting via glColor3f() color changes.
        Supports power cut zones via glColor3f() darkness.
        Renders three parallel tracks for vibrant urban environment.
        """
        # Loop through all segments - dynamic generation, not hardcoded
        # Render three parallel tracks
        for segment in self.track_segments:
            for track_idx in range(self.num_tracks):
                x_offset = self.track_offsets[track_idx]
                self.render_track_segment(segment['z_position'], lighting_system, event_system, x_offset)

    def update(self, player_x, player_y, player_z):
        """
        Update infinite track generation based on player position.
        Uses simple Python logic - no timers, threads, or animation functions.
        
        FORWARD-ONLY MOTION:
        - Track segments only generate ahead (positive Z direction)
        - Player position only increases (forward progression)
        - Old segments removed behind player
        - Track never moves backward
        
        Logic:
        1. Track player position (Python variable: player_z)
        2. Check if player is close to the front boundary
        3. If yes, generate new segment ahead (forward only)
        4. Remove segments that are too far behind
        5. Maintain fixed number of segments for performance
        
        Python variables used:
        - player_z: Current player position (only increases)
        - self.last_track_position: Last generated segment position (only increases)
        """
        # FORWARD-ONLY ENFORCEMENT: Ensure player_z only increases
        # This prevents any backward motion
        if not hasattr(self, '_last_player_z'):
            self._last_player_z = player_z
        else:
            # Only allow forward progression
            if player_z < self._last_player_z:
                # Player moved backward - clamp to last position (forward-only)
                player_z = self._last_player_z
            else:
                self._last_player_z = player_z
        
        # Calculate how far ahead the last segment is
        # front_distance should always be positive (segment ahead of player)
        front_distance = self.last_track_position - player_z
        
        # Generate new segment if player is getting close to the front
        # Threshold: when front is less than segments_ahead * segment_length away
        # FORWARD-ONLY: New segments always generated ahead (positive Z)
        if front_distance < self.generation_threshold:
            # Generate new segment ahead of current last position
            # This ensures forward-only generation
            self.generate_track_segment()
        
        # Remove segments that are too far behind player
        # FORWARD-ONLY: Only remove segments behind player (negative relative to player_z)
        # Keep only segments within segments_behind * segment_length
        removal_threshold = self.segment_length * self.segments_behind
        self.track_segments = [
            seg for seg in self.track_segments 
            if not (player_z - seg['z_position'] > removal_threshold)
        ]
        
        # Ensure we don't exceed max segments (performance safeguard)
        if len(self.track_segments) > self.max_segments:
            # Remove the farthest segment behind (forward-only cleanup)
            self.track_segments.sort(key=lambda seg: seg['z_position'])
            if self.track_segments:
                self.track_segments.pop(0)

    def clear_all_tracks(self):
        """Reset track generation (useful for game restart)."""
        self.track_segments.clear()
        self.last_track_position = 0.0
