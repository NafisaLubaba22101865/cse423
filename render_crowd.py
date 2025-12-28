"""
Crowd Element Renderer - Renders crowd elements during Rush Hour Mode
Uses ONLY allowed OpenGL functions.
"""
from OpenGL.GL import *

def render_crowd_elements(crowd_elements):
    """Render crowd elements (people/groups) on the track."""
    if not crowd_elements:
        return
    
    for element in crowd_elements:
        glPushMatrix()
        
        # Position crowd element
        glTranslatef(element['x'], 0.5, element['z'])  # On track level
        
        # Render as simple cuboid (person or group)
        if element['type'] == 'person':
            # Single person - small cuboid
            glColor3f(0.2, 0.4, 0.8)  # Blue clothing
            render_simple_cuboid(0.3, 1.0, 0.3)
        else:
            # Group - larger cuboid
            glColor3f(0.3, 0.5, 0.9)  # Slightly brighter blue
            render_simple_cuboid(0.6, 1.2, 0.6)
        
        glPopMatrix()

def render_simple_cuboid(width, height, depth):
    """Render a simple cuboid using ONLY allowed OpenGL functions."""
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

