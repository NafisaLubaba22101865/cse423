"""
Background Generator - Creates pillars, electric lines, buildings, walls, sky, and decorative objects
using ONLY allowed OpenGL functions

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

class BackgroundGenerator:
    def __init__(self):
        self.pillars = []
        self.electric_lines = []
        self.buildings = []
        self.walls = []
        self.decorative_objects = []
        self.trees = []  # Trees on both sides
        self.bushes = []  # Bushes for natural detail
        self.sidewalks = []  # Sidewalks with urban elements
        self.clouds = []  # Sky clouds
        self.streetlights = []  # Streetlights/roadlights along sidewalks
        
        # Pillar settings
        self.last_pillar_position = 0.0
        self.pillar_spacing = 15.0
        self.pillar_height = 8.0
        self.pillar_width = 0.8
        self.pillar_offset_x = 10.0
        self.pillar_count = 0
        
        # Electric line settings
        self.last_electric_line_position = 0.0
        self.electric_line_height = 6.0
        self.electric_line_spacing = 20.0
        self.generate_electric_lines = True
        
        # Building settings
        self.last_building_position = 0.0
        self.building_spacing = 25.0
        self.building_distance_x = 25.0  # Distance from track center
        
        # Wall/barrier settings (low walls on both sides)
        self.wall_distance_x = 12.0  # Distance from track center
        self.wall_height = 1.2  # Low wall height
        self.wall_width = 0.3
        self.last_wall_position = 0.0
        
        # Sidewalk settings
        self.sidewalk_distance_x = 14.0  # Just outside walls
        self.sidewalk_width = 3.0
        self.sidewalk_height = 0.1
        self.sidewalk_color = (0.75, 0.75, 0.78)  # Light concrete color
        self.last_sidewalk_position = 0.0
        
        # Tree settings
        self.tree_distance_x = 18.0  # Beyond sidewalks
        self.tree_spacing = 8.0
        self.last_tree_position = 0.0
        
        # Bush settings
        self.bush_distance_x = 16.0  # Between trees and sidewalks
        self.bush_spacing = 4.0
        self.last_bush_position = 0.0
        
        # Streetlight settings
        self.streetlight_distance_x = 14.0  # On sidewalks
        self.streetlight_spacing = 12.0
        self.last_streetlight_position = 0.0
        self.streetlight_glow_radius = 3.0  # Radius of warm glow effect
        
        # Urban element settings (benches, signs, fences on sidewalks)
        self.urban_element_spacing = 15.0
        self.last_urban_element_position = 0.0
        
        # Cloud settings
        self.cloud_spacing = 40.0
        self.last_cloud_position = 0.0
        
        # Decorative object settings
        self.last_decorative_position = 0.0
        self.decorative_spacing = 12.0

    def generate_initial_background(self):
        # Generate initial pillars
        for i in range(5):
            self.generate_pillar_pair()

        # Generate initial electric lines
        if self.generate_electric_lines:
            for i in range(3):
                self.generate_electric_line()
        
        # Generate initial trees
        for i in range(10):
            self.generate_tree_pair()
        
        # Generate initial bushes
        for i in range(15):
            self.generate_bush_pair()
        
        # Generate initial streetlights
        for i in range(8):
            self.generate_streetlight_pair()
        
        # Generate initial sidewalks
        for i in range(5):
            self.generate_sidewalk_segments()
        
        # Generate initial walls/barriers
        for i in range(5):
            self.generate_wall_segments()
        
        # Generate initial urban elements
        for i in range(5):
            self.generate_urban_element_pair()
        
        # Generate initial clouds
        for i in range(3):
            self.generate_cloud()
        
        # Generate initial buildings
        for i in range(4):
            self.generate_building_pair()
        
        # Generate initial decorative objects
        for i in range(6):
            self.generate_decorative_object()

    def generate_pillar_pair(self):
        # Left pillar
        left_pillar = {
            'x_position': -self.pillar_offset_x,
            'z_position': self.last_pillar_position
        }
        self.pillars.append(left_pillar)

        # Right pillar
        right_pillar = {
            'x_position': self.pillar_offset_x,
            'z_position': self.last_pillar_position
        }
        self.pillars.append(right_pillar)

        self.last_pillar_position += self.pillar_spacing
        self.pillar_count += 1

    def render_cylinder(self, radius, height, segments):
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

    def render_pillar(self, x_pos, z_pos, lighting_system=None):
        glPushMatrix()
        base_color = (0.6, 0.6, 0.6)  # Concrete gray base
        if lighting_system:
            # Pillar sides get ambient, top gets highlight
            lit_color = lighting_system.apply_lighting_to_object(base_color, self.pillar_height / 2.0, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        glTranslatef(x_pos, self.pillar_height / 2.0, z_pos)
        self.render_cylinder(self.pillar_width / 2.0, self.pillar_height, 16)
        glPopMatrix()

    def render_electric_line(self, z_pos, lighting_system=None):
        # Support beam with lighting
        glPushMatrix()
        base_color = (0.3, 0.3, 0.3)  # Dark gray base
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(base_color, self.electric_line_height, True)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        glTranslatef(0.0, self.electric_line_height, z_pos)
        self.render_cube(12.0, 0.3, 0.3)
        glPopMatrix()
        
        # Electric wire (thin cylinder along X axis) - glows in danger zones
        glPushMatrix()
        wire_base_color = (0.8, 0.8, 0.2)  # Yellow/gold base
        if lighting_system:
            zone_mod = lighting_system.get_zone_color_modifier()
            # Make wire glow brighter in danger zones
            wire_color = (
                min(1.0, wire_base_color[0] * (1.0 + zone_mod[0] * 0.3)),
                min(1.0, wire_base_color[1] * (1.0 + zone_mod[1] * 0.3)),
                min(1.0, wire_base_color[2] * (1.0 + zone_mod[2] * 0.3))
            )
            glColor3f(wire_color[0], wire_color[1], wire_color[2])
        else:
            glColor3f(wire_base_color[0], wire_base_color[1], wire_base_color[2])
        glTranslatef(0.0, self.electric_line_height - 0.2, z_pos)
        glRotatef(90.0, 0.0, 0.0, 1.0)
        self.render_cylinder(0.05, 12.0, 8)
        glPopMatrix()
        
        # Support posts with lighting
        post_base_color = (0.4, 0.4, 0.4)  # Gray base
        for i in range(-1, 2):
            glPushMatrix()
            if lighting_system:
                lit_color = lighting_system.apply_lighting_to_object(post_base_color, self.electric_line_height / 2.0, False)
                glColor3f(lit_color[0], lit_color[1], lit_color[2])
            else:
                glColor3f(post_base_color[0], post_base_color[1], post_base_color[2])
            glTranslatef(i * 4.0, self.electric_line_height / 2.0, z_pos)
            self.render_cube(0.2, self.electric_line_height, 0.2)
            glPopMatrix()

    def render_plane(self, width, height):
        """Render a plane (flat quad) using ONLY allowed OpenGL functions."""
        w = width / 2.0
        h = height / 2.0
        
        glBegin(GL_QUADS)
        glVertex3f(-w, -h, 0.0)
        glVertex3f( w, -h, 0.0)
        glVertex3f( w,  h, 0.0)
        glVertex3f(-w,  h, 0.0)
        glEnd()
    
    def render_sky(self, lighting_system=None, event_system=None):
        """Render sky with gradient from soft blue at horizon to darker blue higher, with wispy clouds."""
        glPushMatrix()
        
        # Sky gradient: vibrant bright blue at horizon to deeper blue higher up
        sky_horizon_color = (0.7, 0.85, 1.0)  # Bright vibrant blue at horizon
        sky_mid_color = (0.5, 0.75, 0.95)  # Medium vibrant blue
        sky_top_color = (0.3, 0.6, 0.9)  # Deeper blue higher up
        
        # Render sky as large plane far behind
        glTranslatef(0.0, 15.0, -50.0)  # Far back, high up
        glRotatef(90.0, 1.0, 0.0, 0.0)  # Rotate to face forward
        
        # Top third - darker blue
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(sky_top_color, 0.0, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(sky_top_color[0], sky_top_color[1], sky_top_color[2])
        glBegin(GL_QUADS)
        glVertex3f(-100.0, 33.0, 0.0)
        glVertex3f( 100.0, 33.0, 0.0)
        glVertex3f( 100.0, 50.0, 0.0)
        glVertex3f(-100.0, 50.0, 0.0)
        glEnd()
        
        # Middle third - medium blue
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(sky_mid_color, 0.0, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(sky_mid_color[0], sky_mid_color[1], sky_mid_color[2])
        glBegin(GL_QUADS)
        glVertex3f(-100.0, 16.0, 0.0)
        glVertex3f( 100.0, 16.0, 0.0)
        glVertex3f( 100.0, 33.0, 0.0)
        glVertex3f(-100.0, 33.0, 0.0)
        glEnd()
        
        # Bottom third - soft blue at horizon
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(sky_horizon_color, 0.0, False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(sky_horizon_color[0], sky_horizon_color[1], sky_horizon_color[2])
        glBegin(GL_QUADS)
        glVertex3f(-100.0, -50.0, 0.0)
        glVertex3f( 100.0, -50.0, 0.0)
        glVertex3f( 100.0, 16.0, 0.0)
        glVertex3f(-100.0, 16.0, 0.0)
        glEnd()
        
        glPopMatrix()
        
        # Render wispy clouds
        self.render_clouds(lighting_system, event_system)
    
    def render_building(self, building, lighting_system=None, event_system=None):
        """Render a distant building using cuboids."""
        glPushMatrix()
        
        # Vibrant urban building colors - street art aesthetic
        vibrant_colors = [
            (0.9, 0.4, 0.3),  # Bright warm red-orange
            (0.2, 0.5, 0.95),  # Bright cool blue
            (0.2, 0.8, 0.4),  # Bright fresh green
            (1.0, 0.85, 0.3),  # Bright golden yellow
            (0.7, 0.3, 0.9),  # Bright purple
            (0.95, 0.5, 0.2),  # Bright orange
            (0.3, 0.9, 0.7),  # Bright cyan-green
        ]
        # Use vibrant color based on position for variety
        base_color = vibrant_colors[int(abs(building['x'])) % len(vibrant_colors)]
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(
                base_color, 
                building['height'] / 2.0, 
                True
            )
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Position building
        glTranslatef(building['x'], building['height'] / 2.0, building['z'])
        
        # Scale building
        glScalef(building['width'], building['height'], building['depth'])
        
        # Render as cube (will be scaled)
        self.render_cube(1.0, 1.0, 1.0)
        
        # Render windows (darker rectangles)
        glPushMatrix()
        window_color = (0.2, 0.3, 0.4)  # Dark blue windows
        glColor3f(window_color[0], window_color[1], window_color[2])
        
        # Windows on front face
        num_windows_x = 3
        num_windows_y = 4
        window_spacing_x = 1.0 / (num_windows_x + 1)
        window_spacing_y = 1.0 / (num_windows_y + 1)
        
        for i in range(num_windows_x):
            for j in range(num_windows_y):
                glPushMatrix()
                glTranslatef(
                    (i + 1) * window_spacing_x - 0.5,
                    (j + 1) * window_spacing_y - 0.5,
                    0.51  # Slightly in front
                )
                glScalef(0.15, 0.15, 0.01)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        glPopMatrix()
        
        glPopMatrix()
    
    def render_wall(self, wall, lighting_system=None, event_system=None):
        """Render a side wall using a plane/cuboid."""
        glPushMatrix()
        
        # Wall color - concrete gray
        base_color = (0.4, 0.4, 0.4)
        if event_system and isinstance(wall, dict) and 'z' in wall:
            base_color = event_system.get_color_modifier(base_color, wall['z'])
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(
                base_color,
                wall['height'] / 2.0,
                False
            )
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Position wall
        glTranslatef(wall['x'], wall['height'] / 2.0, wall['z'])
        
        # Scale wall
        glScalef(wall['width'], wall['height'], wall['depth'])
        
        # Render as cube
        self.render_cube(1.0, 1.0, 1.0)
        
        glPopMatrix()
    
    def render_decorative_object(self, obj, lighting_system=None, event_system=None):
        """Render decorative objects (signs, benches, etc.)."""
        glPushMatrix()
        
        # Object color
        base_color = obj.get('color', (0.7, 0.7, 0.7))
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(
                base_color,
                obj.get('height', 1.0) / 2.0,
                False
            )
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(base_color[0], base_color[1], base_color[2])
        
        # Position object
        glTranslatef(obj['x'], obj.get('height', 1.0) / 2.0, obj['z'])
        
        # Scale object
        glScalef(obj.get('width', 1.0), obj.get('height', 1.0), obj.get('depth', 1.0))
        
        # Render based on type
        if obj['type'] == 'sign':
            # Sign post
            self.render_cube(0.1, 2.0, 0.1)
            # Sign board
            glPushMatrix()
            glTranslatef(0.0, 1.0, 0.0)
            glScalef(1.5, 0.3, 0.05)
            glColor3f(0.9, 0.9, 0.1)  # Yellow sign
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        elif obj['type'] == 'bench':
            # Bench seat
            self.render_cube(2.0, 0.2, 0.5)
            # Bench back
            glPushMatrix()
            glTranslatef(0.0, 0.3, -0.25)
            glScalef(2.0, 0.8, 0.1)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        elif obj['type'] == 'lamp_post':
            # Lamp post
            self.render_cylinder(0.1, 3.0, 8)
            # Lamp top
            glPushMatrix()
            glTranslatef(0.0, 1.5, 0.0)
            glScalef(0.3, 0.3, 0.3)
            glColor3f(0.9, 0.9, 0.7)  # Light yellow
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        else:
            # Default cube
            self.render_cube(1.0, 1.0, 1.0)
        
        glPopMatrix()
    
    def generate_building_pair(self):
        """Generate a pair of buildings on both sides."""
        z_pos = self.last_building_position
        
        # Left building
        building_height = random.uniform(8.0, 15.0)
        building_width = random.uniform(4.0, 8.0)
        building_depth = random.uniform(6.0, 10.0)
        # More vibrant building colors
        vibrant_building_colors = [
            (0.7, 0.5, 0.4),  # Warm tan
            (0.5, 0.6, 0.7),  # Light blue-gray
            (0.6, 0.5, 0.4),  # Brown-gray
            (0.5, 0.5, 0.6),  # Blue-gray
        ]
        building_color = random.choice(vibrant_building_colors)
        
        left_building = {
            'x': -self.building_distance_x,
            'z': z_pos,
            'width': building_width,
            'height': building_height,
            'depth': building_depth,
            'color': building_color
        }
        self.buildings.append(left_building)
        
        # Right building
        building_height = random.uniform(8.0, 15.0)
        building_width = random.uniform(4.0, 8.0)
        building_depth = random.uniform(6.0, 10.0)
        building_color = random.choice(vibrant_building_colors)
        
        right_building = {
            'x': self.building_distance_x,
            'z': z_pos,
            'width': building_width,
            'height': building_height,
            'depth': building_depth,
            'color': building_color
        }
        self.buildings.append(right_building)
        
        self.last_building_position += self.building_spacing
    
    def generate_decorative_object(self):
        """Generate a decorative object (sign, bench, lamp post)."""
        z_pos = self.last_decorative_position
        obj_type = random.choice(['sign', 'bench', 'lamp_post'])
        side = random.choice(['left', 'right'])
        x_pos = -8.0 if side == 'left' else 8.0
        
        if obj_type == 'sign':
            obj = {
                'type': 'sign',
                'x': x_pos,
                'z': z_pos,
                'width': 0.1,
                'height': 2.0,
                'depth': 0.1,
                'color': (0.6, 0.6, 0.6)
            }
        elif obj_type == 'bench':
            obj = {
                'type': 'bench',
                'x': x_pos,
                'z': z_pos,
                'width': 2.0,
                'height': 0.5,
                'depth': 0.5,
                'color': (0.5, 0.3, 0.2)  # Brown
            }
        else:  # lamp_post
            obj = {
                'type': 'lamp_post',
                'x': x_pos,
                'z': z_pos,
                'width': 0.2,
                'height': 3.0,
                'depth': 0.2,
                'color': (0.4, 0.4, 0.4)  # Gray
            }
        
        self.decorative_objects.append(obj)
        self.last_decorative_position += self.decorative_spacing
    
    def render_cloud(self, cloud, lighting_system=None, event_system=None):
        """Render a wispy cloud in the sky."""
        glPushMatrix()
        
        cloud_color = (1.0, 1.0, 1.0)  # Bright white for clouds
        if event_system:
            cloud_color = event_system.get_color_modifier(cloud_color, cloud['z'])
        
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(cloud_color, cloud['y'], False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(cloud_color[0], cloud_color[1], cloud_color[2])
        
        # Render cloud as soft, wispy shape (multiple overlapping spheres approximated as cubes)
        glTranslatef(cloud['x'], cloud['y'], cloud['z'])
        
        # Main cloud body
        glPushMatrix()
        glScalef(cloud['width'], cloud['height'], 0.5)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Wispy extensions
        for offset_x in [-0.3, 0.3]:
            for offset_y in [-0.2, 0.2]:
                glPushMatrix()
                glTranslatef(offset_x, offset_y, 0.0)
                glScalef(cloud['width'] * 0.6, cloud['height'] * 0.6, 0.3)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        glPopMatrix()
    
    def render_clouds(self, lighting_system=None, event_system=None):
        """Render all clouds in the sky."""
        for cloud in self.clouds:
            self.render_cloud(cloud, lighting_system, event_system)
    
    def render_tree(self, tree, lighting_system=None, event_system=None):
        """
        Render a detailed, realistic deciduous tree with:
        - Textured trunk with bark details, moss patches
        - Exposed roots spreading across ground
        - Natural branching structure
        - Dense, varied canopy with seasonal colors
        - Ground details (fallen leaves, grass, rocks)
        """
        import random
        glPushMatrix()
        glTranslatef(tree['x'], 0.0, tree['z'])
        
        # Determine season based on tree position (for variety)
        season = tree.get('season', 'summer')  # spring, summer, autumn
        if 'season' not in tree:
            # Assign season based on position for variety
            random.seed(int(tree['z'] * 10))
            season = random.choice(['spring', 'summer', 'autumn'])
            tree['season'] = season
        
        # Render exposed roots first (spreading irregularly)
        root_color = (0.25, 0.15, 0.1)  # Dark brown for roots
        if event_system:
            root_color = event_system.get_color_modifier(root_color, tree['z'])
        
        if lighting_system:
            lit_root = lighting_system.apply_lighting_to_object(root_color, 0.1, False)
            glColor3f(lit_root[0], lit_root[1], lit_root[2])
        else:
            glColor3f(root_color[0], root_color[1], root_color[2])
        
        # Large exposed roots spreading outward
        random.seed(int(tree['z'] * 100))
        root_positions = [
            (0.3, 0.0, 0.2, 0.15, 0.08, 0.4),  # x, y, z, width, height, length
            (-0.25, 0.0, 0.15, 0.12, 0.06, 0.35),
            (0.2, 0.0, -0.3, 0.14, 0.07, 0.38),
            (-0.3, 0.0, -0.2, 0.13, 0.06, 0.32),
        ]
        for rx, ry, rz, rw, rh, rl in root_positions:
            glPushMatrix()
            glTranslatef(rx, ry, rz)
            glRotatef(random.uniform(-15, 15), 0, 1, 0)  # Slight rotation for natural look
            glScalef(rw, rh, rl)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Tree trunk - thick, tapering upward with textured bark
        # Base of trunk (wider)
        trunk_base_color = (0.25, 0.15, 0.1)  # Dark brown base
        trunk_mid_color = (0.35, 0.25, 0.18)  # Medium brown with tan highlights
        trunk_highlight = (0.45, 0.35, 0.25)  # Warm tan highlights (sunlit areas)
        moss_color = (0.4, 0.45, 0.4)  # Greenish-gray moss
        
        if event_system:
            trunk_base_color = event_system.get_color_modifier(trunk_base_color, tree['z'])
            trunk_mid_color = event_system.get_color_modifier(trunk_mid_color, tree['z'])
            trunk_highlight = event_system.get_color_modifier(trunk_highlight, tree['z'])
            moss_color = event_system.get_color_modifier(moss_color, tree['z'])
        
        # Trunk base (wider, darker)
        if lighting_system:
            lit_trunk_base = lighting_system.apply_lighting_to_object(trunk_base_color, tree['trunk_height'] * 0.2, False)
            glColor3f(lit_trunk_base[0], lit_trunk_base[1], lit_trunk_base[2])
        else:
            glColor3f(trunk_base_color[0], trunk_base_color[1], trunk_base_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, tree['trunk_height'] * 0.15, 0.0)
        glScalef(tree['trunk_width'] * 1.1, tree['trunk_height'] * 0.3, tree['trunk_width'] * 1.1)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Trunk middle section (tapered, with bark texture simulation)
        if lighting_system:
            lit_trunk_mid = lighting_system.apply_lighting_to_object(trunk_mid_color, tree['trunk_height'] * 0.5, False)
            glColor3f(lit_trunk_mid[0], lit_trunk_mid[1], lit_trunk_mid[2])
        else:
            glColor3f(trunk_mid_color[0], trunk_mid_color[1], trunk_mid_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, tree['trunk_height'] * 0.5, 0.0)
        glScalef(tree['trunk_width'] * 0.9, tree['trunk_height'] * 0.4, tree['trunk_width'] * 0.9)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Trunk top (narrower, with highlights)
        if lighting_system:
            lit_trunk_top = lighting_system.apply_lighting_to_object(trunk_highlight, tree['trunk_height'] * 0.85, True)
            glColor3f(lit_trunk_top[0], lit_trunk_top[1], lit_trunk_top[2])
        else:
            glColor3f(trunk_highlight[0], trunk_highlight[1], trunk_highlight[2])
        
        glPushMatrix()
        glTranslatef(0.0, tree['trunk_height'] * 0.85, 0.0)
        glScalef(tree['trunk_width'] * 0.7, tree['trunk_height'] * 0.3, tree['trunk_width'] * 0.7)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Moss patches on trunk (greenish-gray)
        random.seed(int(tree['z'] * 100))
        for i in range(2):  # 2-3 moss patches
            moss_y = random.uniform(0.2, 0.6) * tree['trunk_height']
            moss_side = random.choice([-1, 1])
            if lighting_system:
                lit_moss = lighting_system.apply_lighting_to_object(moss_color, moss_y, False)
                glColor3f(lit_moss[0], lit_moss[1], lit_moss[2])
            else:
                glColor3f(moss_color[0], moss_color[1], moss_color[2])
            
            glPushMatrix()
            glTranslatef(moss_side * tree['trunk_width'] * 0.6, moss_y, 0.0)
            glScalef(0.15, 0.2, 0.1)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Main branches - twisting, tapering, forking naturally
        branch_color = (0.3, 0.2, 0.15)  # Slightly lighter than trunk
        if event_system:
            branch_color = event_system.get_color_modifier(branch_color, tree['z'])
        
        # Primary branches extending from trunk
        random.seed(int(tree['z'] * 50))
        branch_positions = [
            (0.2, tree['trunk_height'] * 0.7, 0.15, 0.08, 0.6, 0.08, 25),  # x, y, z, width, length, height, angle
            (-0.25, tree['trunk_height'] * 0.75, -0.1, 0.07, 0.55, 0.07, -20),
            (0.15, tree['trunk_height'] * 0.8, 0.2, 0.06, 0.5, 0.06, 30),
            (-0.2, tree['trunk_height'] * 0.65, -0.15, 0.09, 0.65, 0.09, -25),
        ]
        
        for bx, by, bz, bw, bl, bh, angle in branch_positions:
            if lighting_system:
                lit_branch = lighting_system.apply_lighting_to_object(branch_color, by, False)
                glColor3f(lit_branch[0], lit_branch[1], lit_branch[2])
            else:
                glColor3f(branch_color[0], branch_color[1], branch_color[2])
            
            glPushMatrix()
            glTranslatef(bx, by, bz)
            glRotatef(angle, 0, 1, 0)
            glRotatef(random.uniform(-10, 10), 1, 0, 0)  # Slight vertical angle
            glScalef(bw, bl, bh)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
            
            # Secondary branches (forking from primary)
            for sub_angle in [angle + 30, angle - 30]:
                glPushMatrix()
                glTranslatef(bx + random.uniform(-0.1, 0.1), by + bl * 0.4, bz + random.uniform(-0.1, 0.1))
                glRotatef(sub_angle, 0, 1, 0)
                glRotatef(random.uniform(-5, 5), 1, 0, 0)
                glScalef(bw * 0.6, bl * 0.4, bh * 0.6)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        # Seasonal leaf colors
        if season == 'spring':
            base_leaf_color = (0.2, 0.8, 0.3)  # Bright fresh green
            highlight_leaf = (0.3, 0.9, 0.4)  # Brighter green highlights
        elif season == 'summer':
            base_leaf_color = (0.1, 0.6, 0.2)  # Deep forest green
            highlight_leaf = (0.2, 0.7, 0.25)  # Subtle yellow-green highlights
        else:  # autumn
            base_leaf_color = (0.8, 0.5, 0.2)  # Warm orange
            highlight_leaf = (0.9, 0.3, 0.1)  # Red-orange
        
        if event_system:
            base_leaf_color = event_system.get_color_modifier(base_leaf_color, tree['z'])
            highlight_leaf = event_system.get_color_modifier(highlight_leaf, tree['z'])
        
        # Dense, varied canopy - main clusters at different heights
        random.seed(int(tree['z'] * 20))
        canopy_clusters = [
            (0.0, tree['trunk_height'] + tree['leaf_height'] * 0.5, 0.0, tree['leaf_width'], tree['leaf_height'] * 0.6, tree['leaf_depth']),
            (0.25, tree['trunk_height'] + tree['leaf_height'] * 0.7, 0.2, tree['leaf_width'] * 0.7, tree['leaf_height'] * 0.5, tree['leaf_depth'] * 0.7),
            (-0.2, tree['trunk_height'] + tree['leaf_height'] * 0.65, -0.15, tree['leaf_width'] * 0.75, tree['leaf_height'] * 0.55, tree['leaf_depth'] * 0.75),
            (0.15, tree['trunk_height'] + tree['leaf_height'] * 0.8, 0.25, tree['leaf_width'] * 0.6, tree['leaf_height'] * 0.45, tree['leaf_depth'] * 0.6),
            (-0.25, tree['trunk_height'] + tree['leaf_height'] * 0.75, -0.2, tree['leaf_width'] * 0.65, tree['leaf_height'] * 0.5, tree['leaf_depth'] * 0.65),
        ]
        
        for cx, cy, cz, cw, ch, cd in canopy_clusters:
            # Mix base and highlight colors for natural variation
            mix_factor = random.uniform(0.3, 0.7)
            leaf_color = (
                base_leaf_color[0] * mix_factor + highlight_leaf[0] * (1 - mix_factor),
                base_leaf_color[1] * mix_factor + highlight_leaf[1] * (1 - mix_factor),
                base_leaf_color[2] * mix_factor + highlight_leaf[2] * (1 - mix_factor)
            )
            
            if lighting_system:
                # Sunlit edges and tips
                lit_leaves = lighting_system.apply_lighting_to_object(leaf_color, cy, True)
                glColor3f(lit_leaves[0], lit_leaves[1], lit_leaves[2])
            else:
                glColor3f(leaf_color[0], leaf_color[1], leaf_color[2])
            
            glPushMatrix()
            glTranslatef(cx, cy, cz)
            glRotatef(random.uniform(-5, 5), 0, 1, 0)  # Slight rotation for natural asymmetry
            glScalef(cw, ch, cd)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Optional: Small flowers or fruits (seasonal)
        if season == 'spring':
            flower_color = (1.0, 0.9, 0.9)  # Light pink/white
            random.seed(int(tree['z'] * 30))
            for fx, fz in [(0.2, 0.15), (-0.15, 0.2), (0.1, -0.2)]:
                if lighting_system:
                    lit_flower = lighting_system.apply_lighting_to_object(flower_color, tree['trunk_height'] + tree['leaf_height'] * 0.6, True)
                    glColor3f(lit_flower[0], lit_flower[1], lit_flower[2])
                else:
                    glColor3f(flower_color[0], flower_color[1], flower_color[2])
                glPushMatrix()
                glTranslatef(fx, tree['trunk_height'] + tree['leaf_height'] * 0.6, fz)
                glScalef(0.05, 0.05, 0.05)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        # Ground details around tree
        # Fallen leaves
        if season == 'autumn':
            fallen_leaf_colors = [(0.8, 0.4, 0.1), (0.7, 0.3, 0.1), (0.6, 0.2, 0.1)]
            random.seed(int(tree['z'] * 40))
            for i in range(5):
                lx = random.uniform(-0.8, 0.8)
                lz = random.uniform(-0.8, 0.8)
                leaf_color = random.choice(fallen_leaf_colors)
                if lighting_system:
                    lit_leaf = lighting_system.apply_lighting_to_object(leaf_color, 0.02, False)
                    glColor3f(lit_leaf[0], lit_leaf[1], lit_leaf[2])
                else:
                    glColor3f(leaf_color[0], leaf_color[1], leaf_color[2])
                glPushMatrix()
                glTranslatef(lx, 0.02, lz)
                glRotatef(random.uniform(0, 360), 0, 1, 0)
                glScalef(0.1, 0.01, 0.15)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        # Tufts of grass
        grass_color = (0.1, 0.5, 0.15)
        random.seed(int(tree['z'] * 60))
        for i in range(4):
            gx = random.uniform(-0.6, 0.6)
            gz = random.uniform(-0.6, 0.6)
            if lighting_system:
                lit_grass = lighting_system.apply_lighting_to_object(grass_color, 0.05, False)
                glColor3f(lit_grass[0], lit_grass[1], lit_grass[2])
            else:
                glColor3f(grass_color[0], grass_color[1], grass_color[2])
            glPushMatrix()
            glTranslatef(gx, 0.05, gz)
            glScalef(0.08, 0.1, 0.08)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Small rocks
        rock_color = (0.4, 0.4, 0.35)
        random.seed(int(tree['z'] * 70))
        for i in range(3):
            rx = random.uniform(-0.5, 0.5)
            rz = random.uniform(-0.5, 0.5)
            if lighting_system:
                lit_rock = lighting_system.apply_lighting_to_object(rock_color, 0.03, False)
                glColor3f(lit_rock[0], lit_rock[1], lit_rock[2])
            else:
                glColor3f(rock_color[0], rock_color[1], rock_color[2])
            glPushMatrix()
            glTranslatef(rx, 0.03, rz)
            glScalef(0.1, 0.06, 0.12)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Dappled shadow beneath tree (gentle shadow)
        if lighting_system:
            shadow_color = lighting_system.get_shadow_color((0.3, 0.3, 0.3))
            glColor3f(shadow_color[0], shadow_color[1], shadow_color[2])
            glPushMatrix()
            glTranslatef(0.0, -0.01, 0.0)
            glScalef(tree['leaf_width'] * 1.2, 0.02, tree['leaf_depth'] * 1.2)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        glPopMatrix()
    
    def render_bush(self, bush, lighting_system=None, event_system=None):
        """Render a bush with natural green foliage, varying size."""
        glPushMatrix()
        glTranslatef(bush['x'], 0.0, bush['z'])
        
        # Bush foliage - natural green
        bush_color = (0.1, 0.65, 0.2)  # Vibrant natural green
        if event_system:
            bush_color = event_system.get_color_modifier(bush_color, bush['z'])
        
        if lighting_system:
            # Gentle shadow beneath bush
            shadow_color = lighting_system.get_shadow_color(bush_color)
            glColor3f(shadow_color[0], shadow_color[1], shadow_color[2])
            glPushMatrix()
            glTranslatef(0.0, -0.03, 0.0)
            glScalef(bush['width'] * 1.1, 0.04, bush['width'] * 1.1)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
            
            lit_bush = lighting_system.apply_lighting_to_object(bush_color, bush['height'] / 2.0, False)
            glColor3f(lit_bush[0], lit_bush[1], lit_bush[2])
        else:
            glColor3f(bush_color[0], bush_color[1], bush_color[2])
        
        # Main bush body
        glPushMatrix()
        glTranslatef(0.0, bush['height'] / 2.0, 0.0)
        glScalef(bush['width'], bush['height'], bush['depth'])
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Additional bush clusters for natural variation
        for offset_x, offset_z in [(0.2, 0.15), (-0.2, -0.15), (0.15, -0.2)]:
            glPushMatrix()
            glTranslatef(offset_x, bush['height'] * 0.6, offset_z)
            glScalef(bush['width'] * 0.5, bush['height'] * 0.5, bush['depth'] * 0.5)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        glPopMatrix()
    
    def render_streetlight(self, light, lighting_system=None, event_system=None):
        """Render a streetlight/roadlight with warm yellow glow that illuminates nearby objects."""
        glPushMatrix()
        glTranslatef(light['x'], 0.0, light['z'])
        
        # Streetlight post - gray metal
        post_color = (0.4, 0.4, 0.42)  # Gray metal
        if event_system:
            post_color = event_system.get_color_modifier(post_color, light['z'])
        
        if lighting_system:
            lit_post = lighting_system.apply_lighting_to_object(post_color, light['post_height'] / 2.0, False)
            glColor3f(lit_post[0], lit_post[1], lit_post[2])
        else:
            glColor3f(post_color[0], post_color[1], post_color[2])
        
        # Render post
        glPushMatrix()
        glTranslatef(0.0, light['post_height'] / 2.0, 0.0)
        glScalef(0.15, light['post_height'], 0.15)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Streetlight head/arm - extends outward
        glPushMatrix()
        glTranslatef(0.0, light['post_height'], 0.0)
        
        # Arm extending outward
        arm_color = (0.35, 0.35, 0.37)  # Slightly darker gray
        if event_system:
            arm_color = event_system.get_color_modifier(arm_color, light['z'])
        
        if lighting_system:
            lit_arm = lighting_system.apply_lighting_to_object(arm_color, light['post_height'], False)
            glColor3f(lit_arm[0], lit_arm[1], lit_arm[2])
        else:
            glColor3f(arm_color[0], arm_color[1], arm_color[2])
        
        glPushMatrix()
        glTranslatef(1.5, 0.0, 0.0)  # Extend outward
        glScalef(3.0, 0.1, 0.1)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Warm yellow glow - light bulb/head
        glow_color = (1.0, 0.95, 0.7)  # Warm yellow glow
        if event_system:
            glow_color = event_system.get_color_modifier(glow_color, light['z'])
        else:
            # Make glow brighter (not dimmed by power cut)
            glow_color = (1.0, 0.95, 0.7)
        
        if lighting_system:
            # Glow is always bright
            lit_glow = lighting_system.apply_lighting_to_object(glow_color, light['post_height'] + 0.1, True)
            glColor3f(lit_glow[0], lit_glow[1], lit_glow[2])
        else:
            glColor3f(glow_color[0], glow_color[1], glow_color[2])
        
        # Light bulb/head
        glPushMatrix()
        glTranslatef(1.5, 0.0, 0.0)
        glScalef(0.3, 0.3, 0.3)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Warm glow effect - subtle illumination area (rendered as slightly brighter ground)
        # This simulates the light illuminating nearby objects
        glow_ground_color = (0.85, 0.82, 0.75)  # Slightly warmer, brighter ground under light
        if lighting_system:
            lit_glow_ground = lighting_system.apply_lighting_to_object(glow_ground_color, 0.05, True)
            glColor3f(lit_glow_ground[0], lit_glow_ground[1], lit_glow_ground[2])
        else:
            glColor3f(glow_ground_color[0], glow_ground_color[1], glow_ground_color[2])
        
        glPushMatrix()
        glTranslatef(1.5, -light['post_height'] + 0.05, 0.0)
        glScalef(2.0, 0.05, 2.0)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        glPopMatrix()
        
        # Gentle shadow beneath post
        if lighting_system:
            shadow_color = lighting_system.get_shadow_color(post_color)
            glColor3f(shadow_color[0], shadow_color[1], shadow_color[2])
            glPushMatrix()
            glTranslatef(0.0, -0.05, 0.0)
            glScalef(0.2, 0.05, 0.2)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        glPopMatrix()
    
    def render_wall_barrier(self, wall, lighting_system=None, event_system=None):
        """Render low wall/barrier on side of track."""
        glPushMatrix()
        
        wall_color = (0.5, 0.5, 0.52)  # Concrete gray
        if event_system:
            wall_color = event_system.get_color_modifier(wall_color, wall['z'])
        
        if lighting_system:
            # Gentle shadow beneath wall
            shadow_color = lighting_system.get_shadow_color(wall_color)
            glColor3f(shadow_color[0], shadow_color[1], shadow_color[2])
            glPushMatrix()
            glTranslatef(wall['x'], -0.05, wall['z'])
            glScalef(self.wall_width * 1.2, 0.05, wall['length'] * 1.2)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
            
            lit_wall = lighting_system.apply_lighting_to_object(wall_color, self.wall_height / 2.0, False)
            glColor3f(lit_wall[0], lit_wall[1], lit_wall[2])
        else:
            glColor3f(wall_color[0], wall_color[1], wall_color[2])
        
        glTranslatef(wall['x'], self.wall_height / 2.0, wall['z'])
        glScalef(self.wall_width, self.wall_height, wall['length'])
        self.render_cube(1.0, 1.0, 1.0)
        
        glPopMatrix()
    
    def render_sidewalk(self, sidewalk, lighting_system=None, event_system=None):
        """Render sidewalk with light concrete color."""
        glPushMatrix()
        
        sidewalk_color = self.sidewalk_color
        if event_system:
            sidewalk_color = event_system.get_color_modifier(sidewalk_color, sidewalk['z'])
        
        if lighting_system:
            lit_sidewalk = lighting_system.apply_lighting_to_object(sidewalk_color, self.sidewalk_height / 2.0, False)
            glColor3f(lit_sidewalk[0], lit_sidewalk[1], lit_sidewalk[2])
        else:
            glColor3f(sidewalk_color[0], sidewalk_color[1], sidewalk_color[2])
        
        glTranslatef(sidewalk['x'], self.sidewalk_height / 2.0, sidewalk['z'])
        glScalef(self.sidewalk_width, self.sidewalk_height, sidewalk['length'])
        self.render_cube(1.0, 1.0, 1.0)
        
        glPopMatrix()
    
    def render_urban_element(self, element, lighting_system=None, event_system=None):
        """Render urban elements: benches, signs, or small fences on sidewalks."""
        glPushMatrix()
        glTranslatef(element['x'], 0.0, element['z'])
        
        if element['type'] == 'bench':
            # Bench - brown with back
            bench_color = (0.45, 0.3, 0.2)  # Brown
            if event_system:
                bench_color = event_system.get_color_modifier(bench_color, element['z'])
            
            if lighting_system:
                lit_bench = lighting_system.apply_lighting_to_object(bench_color, 0.3, False)
                glColor3f(lit_bench[0], lit_bench[1], lit_bench[2])
            else:
                glColor3f(bench_color[0], bench_color[1], bench_color[2])
            
            # Bench seat
            glPushMatrix()
            glTranslatef(0.0, 0.3, 0.0)
            glScalef(1.5, 0.1, 0.4)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
            
            # Bench back
            glPushMatrix()
            glTranslatef(0.0, 0.5, -0.2)
            glScalef(1.5, 0.3, 0.1)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        elif element['type'] == 'sign':
            # Sign - yellow sign board on post
            sign_color = (0.9, 0.85, 0.1)  # Yellow
            post_color = (0.4, 0.4, 0.4)  # Gray post
            
            if event_system:
                sign_color = event_system.get_color_modifier(sign_color, element['z'])
                post_color = event_system.get_color_modifier(post_color, element['z'])
            
            # Post
            if lighting_system:
                lit_post = lighting_system.apply_lighting_to_object(post_color, 1.0, False)
                glColor3f(lit_post[0], lit_post[1], lit_post[2])
            else:
                glColor3f(post_color[0], post_color[1], post_color[2])
            
            glPushMatrix()
            glTranslatef(0.0, 1.0, 0.0)
            glScalef(0.1, 2.0, 0.1)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
            
            # Sign board
            if lighting_system:
                lit_sign = lighting_system.apply_lighting_to_object(sign_color, 2.2, True)
                glColor3f(lit_sign[0], lit_sign[1], lit_sign[2])
            else:
                glColor3f(sign_color[0], sign_color[1], sign_color[2])
            
            glPushMatrix()
            glTranslatef(0.0, 2.2, 0.0)
            glScalef(0.8, 0.4, 0.05)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        elif element['type'] == 'fence':
            # Small fence - gray posts with horizontal bars
            fence_color = (0.5, 0.5, 0.5)  # Gray
            if event_system:
                fence_color = event_system.get_color_modifier(fence_color, element['z'])
            
            if lighting_system:
                lit_fence = lighting_system.apply_lighting_to_object(fence_color, 0.4, False)
                glColor3f(lit_fence[0], lit_fence[1], lit_fence[2])
            else:
                glColor3f(fence_color[0], fence_color[1], fence_color[2])
            
            # Fence posts
            for i in range(3):
                glPushMatrix()
                glTranslatef(i * 0.5 - 0.5, 0.4, 0.0)
                glScalef(0.05, 0.8, 0.05)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
            
            # Horizontal bars
            for y in [0.2, 0.6]:
                glPushMatrix()
                glTranslatef(0.0, y, 0.0)
                glScalef(1.0, 0.05, 0.05)
                self.render_cube(1.0, 1.0, 1.0)
                glPopMatrix()
        
        glPopMatrix()
    
    def render(self, lighting_system=None, event_system=None):
        # Render sky first (background) with clouds
        self.render_sky(lighting_system, event_system)
        
        # Render distant buildings
        for building in self.buildings:
            self.render_building(building, lighting_system, event_system)
        
        # Render trees on both sides
        for tree in self.trees:
            self.render_tree(tree, lighting_system, event_system)
        
        # Render bushes alongside trees
        for bush in self.bushes:
            self.render_bush(bush, lighting_system, event_system)
        
        # Render streetlights/roadlights
        for light in self.streetlights:
            self.render_streetlight(light, lighting_system, event_system)
        
        # Render sidewalks
        for sidewalk in self.sidewalks:
            self.render_sidewalk(sidewalk, lighting_system, event_system)
        
        # Render low walls/barriers
        for wall in self.walls:
            if isinstance(wall, dict) and wall.get('type') == 'barrier':
                self.render_wall_barrier(wall, lighting_system, event_system)
            else:
                self.render_wall(wall, lighting_system, event_system)
        
        # Render pillars
        for pillar in self.pillars:
            self.render_pillar(pillar['x_position'], pillar['z_position'], lighting_system)

        # Render electric lines
        if self.generate_electric_lines:
            for line in self.electric_lines:
                self.render_electric_line(line['z_position'], lighting_system)
        
        # Render urban elements and decorative objects
        for obj in self.decorative_objects:
            if obj.get('type') in ['bench', 'sign', 'fence']:
                self.render_urban_element(obj, lighting_system, event_system)
            else:
                self.render_decorative_object(obj, lighting_system, event_system)

    def generate_electric_line(self):
        line = {'z_position': self.last_electric_line_position}
        self.electric_lines.append(line)
        self.last_electric_line_position += self.electric_line_spacing

    def update(self, player_x, player_y, player_z):
        # Update pillars
        if player_z > self.last_pillar_position - self.pillar_spacing * 3:
            self.generate_pillar_pair()
            self.remove_old_pillars(player_z)

        # Update electric lines
        if self.generate_electric_lines and player_z > self.last_electric_line_position - self.electric_line_spacing * 2:
            self.generate_electric_line()
            self.remove_old_electric_lines(player_z)
        
        # Update buildings
        if player_z > self.last_building_position - self.building_spacing * 2:
            self.generate_building_pair()
            self.remove_old_buildings(player_z)
        
        # Update decorative objects
        if player_z > self.last_decorative_position - self.decorative_spacing * 3:
            self.generate_decorative_object()
            self.remove_old_decorative_objects(player_z)
        
        # Update trees
        if player_z > self.last_tree_position - self.tree_spacing * 2:
            self.generate_tree_pair()
            self.remove_old_trees(player_z)
        
        # Update sidewalks
        if player_z > self.last_sidewalk_position - 20.0:
            self.generate_sidewalk_segments()
            self.remove_old_sidewalks(player_z)
        
        # Update low walls/barriers
        if player_z > self.last_wall_position - 20.0:
            self.generate_wall_segments()
            self.remove_old_walls(player_z)
        
        # Update urban elements (benches, signs, fences)
        if player_z > self.last_urban_element_position - self.urban_element_spacing * 2:
            self.generate_urban_element_pair()
            self.remove_old_urban_elements(player_z)
        
        # Update clouds
        if player_z > self.last_cloud_position - self.cloud_spacing * 2:
            self.generate_cloud()
            self.remove_old_clouds(player_z)
        
        # Update side walls (continuous walls on both sides)
        self.update_walls(player_z)

    def remove_old_pillars(self, player_z):
        self.pillars = [pillar for pillar in self.pillars 
                       if not (player_z - pillar['z_position'] > self.pillar_spacing * 3)]

    def remove_old_electric_lines(self, player_z):
        self.electric_lines = [line for line in self.electric_lines 
                              if not (player_z - line['z_position'] > self.electric_line_spacing * 2)]

    def update_walls(self, player_z):
        """Update side walls - continuous walls on both sides."""
        # Keep walls updated based on player position
        # Walls extend far ahead and behind player
        wall_segment_length = 20.0
        num_segments_ahead = 5
        num_segments_behind = 2
        
        # Clear old walls
        self.walls = [w for w in self.walls 
                     if abs(w['z'] - player_z) < wall_segment_length * (num_segments_ahead + num_segments_behind)]
        
        # Generate walls if needed
        existing_z_positions = {w['z'] for w in self.walls}
        
        for i in range(-num_segments_behind, num_segments_ahead + 1):
            z_pos = player_z + (i * wall_segment_length)
            
            # Check if wall segment already exists
            if not any(abs(w['z'] - z_pos) < 1.0 for w in self.walls):
                # Left wall
                left_wall = {
                    'x': -self.wall_distance_x,
                    'z': z_pos,
                    'width': 1.0,
                    'height': self.wall_height,
                    'depth': wall_segment_length
                }
                self.walls.append(left_wall)
                
                # Right wall
                right_wall = {
                    'x': self.wall_distance_x,
                    'z': z_pos,
                    'width': 1.0,
                    'height': self.wall_height,
                    'depth': wall_segment_length
                }
                self.walls.append(right_wall)
    
    def remove_old_buildings(self, player_z):
        """Remove buildings that are too far behind."""
        self.buildings = [b for b in self.buildings 
                        if not (player_z - b['z'] > self.building_spacing * 3)]
    
    def remove_old_decorative_objects(self, player_z):
        """Remove decorative objects that are too far behind."""
        self.decorative_objects = [obj for obj in self.decorative_objects 
                                  if not (player_z - obj['z'] > self.decorative_spacing * 3)]
    
    def generate_tree_pair(self):
        """Generate a pair of trees on both sides with varying height and shape."""
        z_pos = self.last_tree_position
        
        for side_x in [-self.tree_distance_x, self.tree_distance_x]:
            # Vary tree properties for realism
            trunk_height = random.uniform(2.5, 4.0)
            trunk_width = random.uniform(0.15, 0.25)
            leaf_height = random.uniform(2.0, 3.5)
            leaf_width = random.uniform(1.5, 2.5)
            leaf_depth = random.uniform(1.5, 2.5)
            
            # Assign season for variety
            season = random.choice(['spring', 'summer', 'autumn'])
            
            tree = {
                'x': side_x,
                'z': z_pos + random.uniform(-2.0, 2.0),  # Slight variation in Z
                'trunk_height': trunk_height,
                'trunk_width': trunk_width,
                'leaf_height': leaf_height,
                'leaf_width': leaf_width,
                'leaf_depth': leaf_depth,
                'season': season  # Store season for rendering
            }
            self.trees.append(tree)
        
        self.last_tree_position += self.tree_spacing
    
    def remove_old_trees(self, player_z):
        """Remove trees that are too far behind."""
        self.trees = [tree for tree in self.trees 
                     if not (player_z - tree['z'] > self.tree_spacing * 3)]
    
    def generate_sidewalk_segments(self):
        """Generate sidewalk segments on both sides."""
        z_pos = self.last_sidewalk_position
        segment_length = 20.0
        
        for side_x in [-self.sidewalk_distance_x, self.sidewalk_distance_x]:
            sidewalk = {
                'x': side_x,
                'z': z_pos,
                'length': segment_length
            }
            self.sidewalks.append(sidewalk)
        
        self.last_sidewalk_position += segment_length
    
    def remove_old_sidewalks(self, player_z):
        """Remove sidewalks that are too far behind."""
        self.sidewalks = [sidewalk for sidewalk in self.sidewalks 
                         if not (player_z - sidewalk['z'] > 50.0)]
    
    def generate_wall_segments(self):
        """Generate low wall/barrier segments on both sides."""
        z_pos = self.last_wall_position
        segment_length = 20.0
        
        for side_x in [-self.wall_distance_x, self.wall_distance_x]:
            wall = {
                'type': 'barrier',
                'x': side_x,
                'z': z_pos,
                'length': segment_length
            }
            self.walls.append(wall)
        
        self.last_wall_position += segment_length
    
    def remove_old_walls(self, player_z):
        """Remove walls that are too far behind."""
        self.walls = [wall for wall in self.walls 
                     if not (isinstance(wall, dict) and wall.get('type') == 'barrier' and 
                            player_z - wall['z'] > 50.0)]
    
    def generate_urban_element_pair(self):
        """Generate urban elements (benches, signs, fences) on sidewalks."""
        z_pos = self.last_urban_element_position
        
        for side_x in [-self.sidewalk_distance_x, self.sidewalk_distance_x]:
            element_type = random.choice(['bench', 'sign', 'fence'])
            element = {
                'type': element_type,
                'x': side_x,
                'z': z_pos + random.uniform(-3.0, 3.0)
            }
            self.decorative_objects.append(element)
        
        self.last_urban_element_position += self.urban_element_spacing
    
    def remove_old_urban_elements(self, player_z):
        """Remove urban elements that are too far behind."""
        self.decorative_objects = [obj for obj in self.decorative_objects 
                                  if not (obj.get('type') in ['bench', 'sign', 'fence'] and 
                                         player_z - obj['z'] > self.urban_element_spacing * 3)]
    
    def generate_cloud(self):
        """Generate a wispy cloud in the sky."""
        cloud = {
            'x': random.uniform(-30.0, 30.0),
            'y': random.uniform(20.0, 35.0),  # High in sky
            'z': self.last_cloud_position,
            'width': random.uniform(8.0, 15.0),
            'height': random.uniform(3.0, 6.0)
        }
        self.clouds.append(cloud)
        self.last_cloud_position += self.cloud_spacing
    
    def remove_old_clouds(self, player_z):
        """Remove clouds that are too far behind."""
        self.clouds = [cloud for cloud in self.clouds 
                     if not (player_z - cloud['z'] > self.cloud_spacing * 3)]
    
    def generate_bush_pair(self):
        """Generate a pair of bushes on both sides with varying size."""
        z_pos = self.last_bush_position
        
        for side_x in [-self.bush_distance_x, self.bush_distance_x]:
            # Vary bush properties for natural detail
            bush_height = random.uniform(0.4, 0.7)
            bush_width = random.uniform(0.6, 1.0)
            bush_depth = random.uniform(0.6, 1.0)
            
            bush = {
                'x': side_x + random.uniform(-1.0, 1.0),  # Slight variation
                'z': z_pos + random.uniform(-1.5, 1.5),  # Slight variation in Z
                'height': bush_height,
                'width': bush_width,
                'depth': bush_depth
            }
            self.bushes.append(bush)
        
        self.last_bush_position += self.bush_spacing
    
    def remove_old_bushes(self, player_z):
        """Remove bushes that are too far behind."""
        self.bushes = [bush for bush in self.bushes 
                      if not (player_z - bush['z'] > self.bush_spacing * 3)]
    
    def generate_streetlight_pair(self):
        """Generate a pair of streetlights/roadlights on both sides."""
        z_pos = self.last_streetlight_position
        
        for side_x in [-self.streetlight_distance_x, self.streetlight_distance_x]:
            streetlight = {
                'x': side_x,
                'z': z_pos,
                'post_height': 4.5  # Height of streetlight post
            }
            self.streetlights.append(streetlight)
        
        self.last_streetlight_position += self.streetlight_spacing
    
    def remove_old_streetlights(self, player_z):
        """Remove streetlights that are too far behind."""
        self.streetlights = [light for light in self.streetlights 
                            if not (player_z - light['z'] > self.streetlight_spacing * 3)]
    
    def clear_all_background(self):
        self.pillars.clear()
        self.electric_lines.clear()
        self.buildings.clear()
        self.walls.clear()
        self.decorative_objects.clear()
        self.last_pillar_position = 0.0
        self.last_electric_line_position = 0.0
        self.last_building_position = 0.0
        self.last_decorative_position = 0.0
        self.pillar_count = 0

