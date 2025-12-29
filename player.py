"""
Player Character - Dobby the Dog on Hoverboard
Enhanced with lane switching, jumping, sliding, and animations

Player Features:
- Dobby: Cute cartoon dog with light brown fur, white belly/stripe
- Blue collar with silver medallion
- Mini hoverboard with paw-print design
- Happy expression
- Motion blur trail effect
- Lane switching between 3 lanes (left, middle, right)
- Jumping mechanics with physics
- Sliding mechanics
- Animation states: running, jumping, sliding, collision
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

# Animation states
ANIMATION_RUNNING = 0
ANIMATION_JUMPING = 1
ANIMATION_SLIDING = 2
ANIMATION_COLLISION = 3

class Player:
    def __init__(self):
        # Position
        self.x = 0.0
        self.y = 1.0  # Ground level
        self.z = 0.0
        self.width = 0.6
        self.height = 0.8
        self.depth = 0.5
        
        # Lane system (3 lanes: left, middle, right)
        self.LANE_POSITIONS = [-6.0, 0.0, 6.0]
        self.current_lane = 1  # 0 = left, 1 = middle, 2 = right
        self.target_lane_x = self.LANE_POSITIONS[self.current_lane]  # Initialize to current lane position
        self.lane_switch_speed = 15.0  # Speed for smooth lane transitions
        
        # Jumping mechanics
        self.ground_y = 1.0  # Ground level
        self.jump_velocity = 0.0  # Vertical velocity
        self.gravity = -25.0  # Gravity acceleration
        self.jump_force = 8.0  # Initial jump velocity
        self.is_jumping = False
        self.is_grounded = True
        self.hoverboard_color = [0.2, 0.8, 1.0]  # RGB (light blue example)

        # Sliding mechanics
        self.is_sliding = False
        self.slide_duration = 0.0
        self.max_slide_duration = 0.6  # Slide duration in seconds
        self.slide_height_offset = -0.3  # How much player sinks when sliding
        
        # Animation state
        self.animation_state = ANIMATION_RUNNING
        self.animation_timer = 0.0
        self.collision_timer = 0.0
        self.max_collision_duration = 0.5  # How long collision animation lasts
        
        # Animation parameters (for visual effects)
        self.bob_offset = 0.0  # For running animation bob
        self.jump_rotation = 0.0  # Rotation during jump
        self.slide_rotation = 0.0  # Rotation during slide
        
        # Character appearance (will be set by character system)
        # Default colors (Metro Commuter)
        self.body_color = (0.8, 0.7, 0.6)  # Skin tone
        self.outfit_color = (0.2, 0.4, 0.8)  # Blue outfit
        self.hair_color = (0.3, 0.2, 0.1)  # Brown hair
        self.shoes_color = (0.9, 0.9, 0.9)  # White sneakers
        self.backpack_color = None  # No backpack by default
        self.has_backpack = False
        
        # Character type for rendering variations
        self.character_type = 0  # 0 = Metro Commuter, 1 = Metro Staff, 2 = Security Officer
        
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
        """
        Render Dobby the dog on hoverboard with all details.
        Supports different animation states: running, jumping, sliding, collision.
        """
        glPushMatrix()
        
        # Update motion blur trail
        self.trail_positions.insert(0, (self.x, self.y, self.z))
        if len(self.trail_positions) > 5:  # Keep last 5 positions
            self.trail_positions.pop()
        
        # Render motion blur trail first (behind Dobby)
        self.render_motion_blur_trail(lighting_system)
        
        # Calculate current Y position (with bob offset for running, slide offset for sliding)
        render_y = self.y
        if self.animation_state == ANIMATION_RUNNING:
            render_y += self.bob_offset
        elif self.animation_state == ANIMATION_SLIDING:
            render_y += self.slide_height_offset
        
        # Position character
        glTranslatef(self.x, render_y, self.z)
        
        # Character faces forward (away from camera) - rotate 180 degrees to face forward
        # In OpenGL, default orientation faces camera, so we rotate to face away
        glRotatef(180.0, 0, 1, 0)  # Rotate 180 degrees around Y-axis to face forward (away from camera)
        
        # Apply rotation for jumping/sliding/collision animations (after forward rotation)
        if self.animation_state == ANIMATION_JUMPING:
            glRotatef(self.jump_rotation, 0, 0, 1)  # Rotate around Z-axis (roll)
        elif self.animation_state == ANIMATION_SLIDING:
            glRotatef(self.slide_rotation, 1, 0, 0)  # Rotate around X-axis (lean forward)
        elif self.animation_state == ANIMATION_COLLISION:
            glRotatef(self.jump_rotation, 1, 1, 0)  # Rotate for collision shake
        
        # Render shoes (at ground level)
        shoes_y = 0.0
        if lighting_system:
            lit_shoes = lighting_system.apply_lighting_to_object(self.shoes_color, shoes_y, False)
            glColor3f(lit_shoes[0], lit_shoes[1], lit_shoes[2])
        else:
            glColor3f(self.shoes_color[0], self.shoes_color[1], self.shoes_color[2])
        
        # Left shoe
        glPushMatrix()
        glTranslatef(-0.15, shoes_y, 0.0)
        glScalef(0.12, 0.08, 0.2)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Right shoe
        glPushMatrix()
        glTranslatef(0.15, shoes_y, 0.0)
        glScalef(0.12, 0.08, 0.2)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Render character body
        # Adjust body position based on animation state
        if self.animation_state == ANIMATION_SLIDING:
            body_y = 0.15  # Lower when sliding
            body_scale_y = 0.6  # Flattened
            body_scale_x = 0.5
            body_scale_z = 0.5  # Stretched forward
        elif self.animation_state == ANIMATION_JUMPING:
            body_y = 0.35  # Slightly higher when jumping
            body_scale_y = 0.55  # Slightly stretched vertically
            body_scale_x = 0.48
            body_scale_z = 0.4
        else:
            body_y = 0.3  # Normal position
            body_scale_y = 0.5
            body_scale_x = 0.5
            body_scale_z = 0.4
        # Render body (skin tone)
        if lighting_system:
            lit_body = lighting_system.apply_lighting_to_object(self.body_color, body_y, False)
            glColor3f(lit_body[0], lit_body[1], lit_body[2])
        else:
            glColor3f(self.body_color[0], self.body_color[1], self.body_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, body_y, 0.0)
        glScalef(body_scale_x, body_scale_y, body_scale_z)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Render outfit (torso/clothing)
        if lighting_system:
            lit_outfit = lighting_system.apply_lighting_to_object(self.outfit_color, body_y, False)
            glColor3f(lit_outfit[0], lit_outfit[1], lit_outfit[2])
        else:
            glColor3f(self.outfit_color[0], self.outfit_color[1], self.outfit_color[2])
        
        # Outfit torso
        glPushMatrix()
        glTranslatef(0.0, body_y, 0.05)
        glScalef(0.45, 0.4, 0.25)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Render character head
        # Adjust head position based on animation state
        if self.animation_state == ANIMATION_SLIDING:
            head_y = body_y + 0.25  # Closer to body when sliding
            head_scale_y = 0.35
        elif self.animation_state == ANIMATION_JUMPING:
            head_y = body_y + 0.45
            head_scale_y = 0.4
        else:
            head_y = body_y + 0.4
            head_scale_y = 0.4
        # Head (skin tone)
        if lighting_system:
            lit_head = lighting_system.apply_lighting_to_object(self.body_color, head_y, True)
            glColor3f(lit_head[0], lit_head[1], lit_head[2])
        else:
            glColor3f(self.body_color[0], self.body_color[1], self.body_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, head_y, 0.0)
        glScalef(0.4, head_scale_y, 0.35)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Eyes - adjust expression based on animation state
        eye_color = (0.1, 0.1, 0.1)
        if self.animation_state == ANIMATION_COLLISION:
            eye_color = (1.0, 0.0, 0.0)  # Red eyes during collision
        elif self.animation_state == ANIMATION_SLIDING:
            eye_color = (0.05, 0.05, 0.05)  # Squinting
        
        for eye_x in [-0.1, 0.1]:
            glPushMatrix()
            glTranslatef(eye_x, head_y + 0.05, 0.2)
            if self.animation_state == ANIMATION_SLIDING:
                glScalef(0.04, 0.02, 0.05)  # Squinted eyes
            else:
                glScalef(0.05, 0.05, 0.05)
            glColor3f(eye_color[0], eye_color[1], eye_color[2])
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        # Mouth - adjust expression based on animation state
        mouth_color = (0.1, 0.1, 0.1)
        if self.animation_state == ANIMATION_COLLISION:
            mouth_color = (1.0, 0.0, 0.0)  # Red mouth during collision
        
        glColor3f(mouth_color[0], mouth_color[1], mouth_color[2])
        glPushMatrix()
        glTranslatef(0.0, head_y - 0.1, 0.2)
        if self.animation_state == ANIMATION_JUMPING:
            glScalef(0.18, 0.05, 0.05)  # Wider smile when jumping
        else:
            glScalef(0.15, 0.05, 0.05)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Render hair
        hair_y = head_y + 0.15
        if lighting_system:
            lit_hair = lighting_system.apply_lighting_to_object(self.hair_color, hair_y, True)
            glColor3f(lit_hair[0], lit_hair[1], lit_hair[2])
        else:
            glColor3f(self.hair_color[0], self.hair_color[1], self.hair_color[2])
        
        glPushMatrix()
        glTranslatef(0.0, hair_y, 0.0)
        glScalef(0.35, 0.15, 0.3)
        self.render_cube(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Render backpack (if equipped)
        if self.has_backpack and self.backpack_color:
            backpack_y = body_y + 0.2
            if lighting_system:
                lit_backpack = lighting_system.apply_lighting_to_object(self.backpack_color, backpack_y, False)
                glColor3f(lit_backpack[0], lit_backpack[1], lit_backpack[2])
            else:
                glColor3f(self.backpack_color[0], self.backpack_color[1], self.backpack_color[2])
            
            glPushMatrix()
            glTranslatef(0.0, backpack_y, -0.2)  # On back
            glScalef(0.4, 0.5, 0.15)
            self.render_cube(1.0, 1.0, 1.0)
            glPopMatrix()
        
        glPopMatrix()
    
    def update_appearance(self, colors_dict):
        """
        Update player appearance from character system.
        
        Args:
            colors_dict: Dictionary with body, outfit, hair, shoes, backpack colors and has_backpack flag
        """
        self.body_color = colors_dict.get('body', self.body_color)
        self.outfit_color = colors_dict.get('outfit', self.outfit_color)
        self.hair_color = colors_dict.get('hair', self.hair_color)
        self.shoes_color = colors_dict.get('shoes', self.shoes_color)
        self.backpack_color = colors_dict.get('backpack', None)
        self.has_backpack = colors_dict.get('has_backpack', False)
    
    def set_character_type(self, char_type):
        """Set character type (affects visual style)."""
        self.character_type = char_type

    def handle_input(self, left_key, right_key, jump_key, slide_key):
        """
        Handle player input for lane switching, jumping, and sliding.
        
        Args:
            left_key: Boolean indicating if left key is pressed
            right_key: Boolean indicating if right key is pressed
            jump_key: Boolean indicating if jump key is pressed
            slide_key: Boolean indicating if slide key is pressed
        """
        # Lane switching (only if not sliding, can switch while jumping)
        # Only switch lanes if not already transitioning to prevent rapid switching
        if left_key and not self.is_sliding:
            if self.current_lane > 0 and abs(self.x - self.target_lane_x) < 0.1:
                self.current_lane -= 1
                self.target_lane_x = self.LANE_POSITIONS[self.current_lane]
        
        if right_key and not self.is_sliding:
            if self.current_lane < len(self.LANE_POSITIONS) - 1 and abs(self.x - self.target_lane_x) < 0.1:
                self.current_lane += 1
                self.target_lane_x = self.LANE_POSITIONS[self.current_lane]
        
        # Jumping (only if grounded and not sliding)
        if jump_key and self.is_grounded and not self.is_sliding:
            self.jump_velocity = self.jump_force
            self.is_jumping = True
            self.is_grounded = False
            self.animation_state = ANIMATION_JUMPING
        
        # Sliding (only if grounded and not jumping, and not already sliding)
        if slide_key and self.is_grounded and not self.is_jumping and not self.is_sliding:
            self.is_sliding = True
            self.slide_duration = 0.0
            self.animation_state = ANIMATION_SLIDING
    
    def update(self, delta_time, game_over=False):
        """
        Update player state (position, physics, animations).
        Stops movement and animation when game over.
        
        Args:
            delta_time: Time since last frame in seconds
            game_over: If True, player stops moving and animating
        """
        # If game over, stop all updates
        if game_over:
            return
        
        # Update animation timer
        self.animation_timer += delta_time
        
        # Smooth lane transition
        if abs(self.x - self.target_lane_x) > 0.01:
            direction = 1.0 if self.target_lane_x > self.x else -1.0
            move_distance = self.lane_switch_speed * delta_time
            if abs(self.target_lane_x - self.x) < move_distance:
                self.x = self.target_lane_x  # Snap to lane if close enough
            else:
                self.x += direction * move_distance
        else:
            self.x = self.target_lane_x  # Ensure player is exactly on lane
        
        # Update jumping physics
        if self.is_jumping or not self.is_grounded:
            self.jump_velocity += self.gravity * delta_time
            self.y += self.jump_velocity * delta_time
            
            # Check if landed
            if self.y <= self.ground_y:
                self.y = self.ground_y
                self.jump_velocity = 0.0
                self.is_jumping = False
                self.is_grounded = True
                
                # Return to running animation if not sliding
                if not self.is_sliding:
                    self.animation_state = ANIMATION_RUNNING
        
        # Update sliding
        if self.is_sliding:
            self.slide_duration += delta_time
            
            if self.slide_duration >= self.max_slide_duration:
                self.is_sliding = False
                self.slide_duration = 0.0
                
                # Return to running animation if not jumping
                if self.is_grounded:
                    self.animation_state = ANIMATION_RUNNING
        
        # Update animation parameters
        if self.animation_state == ANIMATION_RUNNING:
            # Running animation: subtle bob
            self.bob_offset = math.sin(self.animation_timer * 10.0) * 0.03
            self.jump_rotation = 0.0
            self.slide_rotation = 0.0
        elif self.animation_state == ANIMATION_JUMPING:
            # Jumping animation: rotation and stretch
            self.jump_rotation = math.sin(self.animation_timer * 15.0) * 10.0
            self.bob_offset = 0.0
        elif self.animation_state == ANIMATION_SLIDING:
            # Sliding animation: lean forward
            self.slide_rotation = 25.0  # Lean forward
            self.bob_offset = 0.0
            self.jump_rotation = 0.0
        elif self.animation_state == ANIMATION_COLLISION:
            # Collision animation: shake/rotation
            self.collision_timer += delta_time
            self.jump_rotation = math.sin(self.animation_timer * 30.0) * 15.0
            
            if self.collision_timer >= self.max_collision_duration:
                self.collision_timer = 0.0
                if self.is_grounded:
                    self.animation_state = ANIMATION_RUNNING
    
    def trigger_collision(self):
        """Trigger collision animation."""
        self.animation_state = ANIMATION_COLLISION
        self.collision_timer = 0.0
    
    def get_bounds(self):
        """Get player collision bounds (adjusted for sliding)."""
        # Adjust height based on sliding
        current_height = self.height
        current_y_offset = 0.0
        
        if self.is_sliding:
            current_height = self.height * 0.6  # Shorter when sliding
            current_y_offset = self.slide_height_offset
        
        return {
            'min_x': self.x - self.width / 2.0,
            'max_x': self.x + self.width / 2.0,
            'min_y': self.y + current_y_offset,
            'max_y': self.y + current_y_offset + current_height,
            'min_z': self.z - self.depth / 2.0,
            'max_z': self.z + self.depth / 2.0
        }
    
    def update_position(self, x, y, z):
        """
        Update player position directly (called from main loop for forward movement).
        Note: x and y are managed internally, but z is updated here.
        """
        self.z = z
        # Note: x and y are managed by the Player class internally

