"""
Graffiti Effects - Sparks and Paint Splashes
Renders graffiti-style visual effects using ONLY allowed OpenGL functions

Effects:
- Sparks (bright yellow/orange particles)
- Paint splashes (colorful splatters)
- Motion blur effects
- Urban street art aesthetic

Allowed functions used:
- glPushMatrix(), glPopMatrix()
- glTranslatef(), glRotatef(), glScalef()
- glBegin(), glEnd()
- glVertex3f()
- glColor3f()
"""
from OpenGL.GL import *
import random
import math

class GraffitiEffects:
    def __init__(self):
        self.sparks = []  # List of spark particles
        self.paint_splashes = []  # List of paint splash effects
        
    def generate_spark(self, x, y, z, velocity_x=0.0, velocity_y=0.0, velocity_z=0.0):
        """Generate a spark particle at the given position."""
        spark = {
            'x': x,
            'y': y,
            'z': z,
            'velocity_x': velocity_x + random.uniform(-0.5, 0.5),
            'velocity_y': velocity_y + random.uniform(0.0, 1.0),
            'velocity_z': velocity_z + random.uniform(-0.3, 0.3),
            'life': 1.0,  # Life remaining (0.0 to 1.0)
            'size': random.uniform(0.05, 0.15),
            'color': random.choice([
                (1.0, 0.9, 0.2),  # Bright yellow
                (1.0, 0.6, 0.1),  # Bright orange
                (1.0, 0.8, 0.3),  # Yellow-orange
            ])
        }
        self.sparks.append(spark)
    
    def generate_paint_splash(self, x, y, z):
        """Generate a paint splash effect at the given position."""
        splash_colors = [
            (1.0, 0.2, 0.3),  # Bright red
            (0.2, 0.3, 1.0),  # Bright blue
            (0.2, 1.0, 0.3),  # Bright green
            (1.0, 0.9, 0.1),  # Bright yellow
            (1.0, 0.5, 0.1),  # Bright orange
            (0.7, 0.1, 1.0),  # Bright purple
        ]
        
        # Create multiple splatter spots
        for i in range(random.randint(3, 6)):
            splash = {
                'x': x + random.uniform(-0.5, 0.5),
                'y': y + random.uniform(-0.3, 0.3),
                'z': z + random.uniform(-0.5, 0.5),
                'size': random.uniform(0.2, 0.5),
                'color': random.choice(splash_colors),
                'life': 1.0,
                'rotation': random.uniform(0, 360)
            }
            self.paint_splashes.append(splash)
    
    def update(self, delta_time):
        """Update all effects (sparks and paint splashes)."""
        # Update sparks
        for spark in self.sparks[:]:
            spark['x'] += spark['velocity_x'] * delta_time
            spark['y'] += spark['velocity_y'] * delta_time
            spark['z'] += spark['velocity_z'] * delta_time
            spark['life'] -= delta_time * 2.0  # Fade out
            
            # Remove dead sparks
            if spark['life'] <= 0.0:
                self.sparks.remove(spark)
        
        # Update paint splashes (fade out slowly)
        for splash in self.paint_splashes[:]:
            splash['life'] -= delta_time * 0.1  # Fade slowly
            
            # Remove faded splashes
            if splash['life'] <= 0.0:
                self.paint_splashes.remove(splash)
    
    def render_spark(self, spark, lighting_system=None):
        """Render a single spark particle."""
        glPushMatrix()
        
        # Fade color based on life
        alpha = spark['life']
        spark_color = (
            spark['color'][0] * alpha,
            spark['color'][1] * alpha,
            spark['color'][2] * alpha
        )
        
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(spark_color, spark['y'], True)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(spark_color[0], spark_color[1], spark_color[2])
        
        glTranslatef(spark['x'], spark['y'], spark['z'])
        glScalef(spark['size'], spark['size'], spark['size'])
        
        # Render spark as small cube (bright particle)
        glBegin(GL_QUADS)
        # Simple quad facing camera
        glVertex3f(-0.5, -0.5, 0.0)
        glVertex3f(0.5, -0.5, 0.0)
        glVertex3f(0.5, 0.5, 0.0)
        glVertex3f(-0.5, 0.5, 0.0)
        glEnd()
        
        glPopMatrix()
    
    def render_paint_splash(self, splash, lighting_system=None):
        """Render a paint splash splatter."""
        glPushMatrix()
        
        # Fade color based on life
        alpha = splash['life']
        splash_color = (
            splash['color'][0] * alpha,
            splash['color'][1] * alpha,
            splash['color'][2] * alpha
        )
        
        if lighting_system:
            lit_color = lighting_system.apply_lighting_to_object(splash_color, splash['y'], False)
            glColor3f(lit_color[0], lit_color[1], lit_color[2])
        else:
            glColor3f(splash_color[0], splash_color[1], splash_color[2])
        
        glTranslatef(splash['x'], splash['y'], splash['z'])
        glRotatef(splash['rotation'], 0.0, 1.0, 0.0)
        glScalef(splash['size'], splash['size'] * 0.3, splash['size'])
        
        # Render splash as flattened ellipsoid (splatter shape)
        glBegin(GL_QUADS)
        # Top face
        glVertex3f(-0.5, 0.0, -0.5)
        glVertex3f(0.5, 0.0, -0.5)
        glVertex3f(0.5, 0.0, 0.5)
        glVertex3f(-0.5, 0.0, 0.5)
        glEnd()
        
        glPopMatrix()
    
    def render(self, lighting_system=None):
        """Render all graffiti effects."""
        # Render sparks
        for spark in self.sparks:
            self.render_spark(spark, lighting_system)
        
        # Render paint splashes
        for splash in self.paint_splashes:
            self.render_paint_splash(splash, lighting_system)

