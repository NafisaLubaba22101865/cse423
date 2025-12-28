"""
Detailed Tree Renderer - Creates realistic deciduous trees
Uses ONLY allowed OpenGL functions
"""
from OpenGL.GL import *
import random

def render_detailed_tree(tree, lighting_system=None, event_system=None, render_cube_func=None):
    """
    Render a detailed, realistic deciduous tree with:
    - Textured trunk with bark details, moss patches
    - Exposed roots spreading across ground
    - Natural branching structure
    - Dense, varied canopy with seasonal colors
    - Ground details (fallen leaves, grass, rocks)
    """
    if render_cube_func is None:
        return
    
    glPushMatrix()
    glTranslatef(tree['x'], 0.0, tree['z'])
    
    # Determine season
    season = tree.get('season', 'summer')
    if 'season' not in tree:
        random.seed(int(tree['z'] * 10))
        season = random.choice(['spring', 'summer', 'autumn'])
        tree['season'] = season
    
    # Exposed roots
    root_color = (0.25, 0.15, 0.1)
    if event_system:
        root_color = event_system.get_color_modifier(root_color, tree['z'])
    
    if lighting_system:
        lit_root = lighting_system.apply_lighting_to_object(root_color, 0.1, False)
        glColor3f(lit_root[0], lit_root[1], lit_root[2])
    else:
        glColor3f(root_color[0], root_color[1], root_color[2])
    
    random.seed(int(tree['z'] * 100))
    root_positions = [
        (0.3, 0.0, 0.2, 0.15, 0.08, 0.4),
        (-0.25, 0.0, 0.15, 0.12, 0.06, 0.35),
        (0.2, 0.0, -0.3, 0.14, 0.07, 0.38),
        (-0.3, 0.0, -0.2, 0.13, 0.06, 0.32),
    ]
    for rx, ry, rz, rw, rh, rl in root_positions:
        glPushMatrix()
        glTranslatef(rx, ry, rz)
        glRotatef(random.uniform(-15, 15), 0, 1, 0)
        glScalef(rw, rh, rl)
        render_cube_func(1.0, 1.0, 1.0)
        glPopMatrix()
    
    # Trunk - three sections (base, mid, top) for tapering effect
    trunk_base_color = (0.25, 0.15, 0.1)
    trunk_mid_color = (0.35, 0.25, 0.18)
    trunk_highlight = (0.45, 0.35, 0.25)
    moss_color = (0.4, 0.45, 0.4)
    
    if event_system:
        trunk_base_color = event_system.get_color_modifier(trunk_base_color, tree['z'])
        trunk_mid_color = event_system.get_color_modifier(trunk_mid_color, tree['z'])
        trunk_highlight = event_system.get_color_modifier(trunk_highlight, tree['z'])
        moss_color = event_system.get_color_modifier(moss_color, tree['z'])
    
    # Trunk base (wider)
    if lighting_system:
        lit_trunk_base = lighting_system.apply_lighting_to_object(trunk_base_color, tree['trunk_height'] * 0.2, False)
        glColor3f(lit_trunk_base[0], lit_trunk_base[1], lit_trunk_base[2])
    else:
        glColor3f(trunk_base_color[0], trunk_base_color[1], trunk_base_color[2])
    
    glPushMatrix()
    glTranslatef(0.0, tree['trunk_height'] * 0.15, 0.0)
    glScalef(tree['trunk_width'] * 1.1, tree['trunk_height'] * 0.3, tree['trunk_width'] * 1.1)
    render_cube_func(1.0, 1.0, 1.0)
    glPopMatrix()
    
    # Trunk middle
    if lighting_system:
        lit_trunk_mid = lighting_system.apply_lighting_to_object(trunk_mid_color, tree['trunk_height'] * 0.5, False)
        glColor3f(lit_trunk_mid[0], lit_trunk_mid[1], lit_trunk_mid[2])
    else:
        glColor3f(trunk_mid_color[0], trunk_mid_color[1], trunk_mid_color[2])
    
    glPushMatrix()
    glTranslatef(0.0, tree['trunk_height'] * 0.5, 0.0)
    glScalef(tree['trunk_width'] * 0.9, tree['trunk_height'] * 0.4, tree['trunk_width'] * 0.9)
    render_cube_func(1.0, 1.0, 1.0)
    glPopMatrix()
    
    # Trunk top (narrower, highlighted)
    if lighting_system:
        lit_trunk_top = lighting_system.apply_lighting_to_object(trunk_highlight, tree['trunk_height'] * 0.85, True)
        glColor3f(lit_trunk_top[0], lit_trunk_top[1], lit_trunk_top[2])
    else:
        glColor3f(trunk_highlight[0], trunk_highlight[1], trunk_highlight[2])
    
    glPushMatrix()
    glTranslatef(0.0, tree['trunk_height'] * 0.85, 0.0)
    glScalef(tree['trunk_width'] * 0.7, tree['trunk_height'] * 0.3, tree['trunk_width'] * 0.7)
    render_cube_func(1.0, 1.0, 1.0)
    glPopMatrix()
    
    # Moss patches
    random.seed(int(tree['z'] * 100))
    for i in range(2):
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
        render_cube_func(1.0, 1.0, 1.0)
        glPopMatrix()
    
    # Branches
    branch_color = (0.3, 0.2, 0.15)
    if event_system:
        branch_color = event_system.get_color_modifier(branch_color, tree['z'])
    
    random.seed(int(tree['z'] * 50))
    branch_positions = [
        (0.2, tree['trunk_height'] * 0.7, 0.15, 0.08, 0.6, 0.08, 25),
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
        glRotatef(random.uniform(-10, 10), 1, 0, 0)
        glScalef(bw, bl, bh)
        render_cube_func(1.0, 1.0, 1.0)
        glPopMatrix()
        
        # Secondary branches
        for sub_angle in [angle + 30, angle - 30]:
            glPushMatrix()
            glTranslatef(bx + random.uniform(-0.1, 0.1), by + bl * 0.4, bz + random.uniform(-0.1, 0.1))
            glRotatef(sub_angle, 0, 1, 0)
            glRotatef(random.uniform(-5, 5), 1, 0, 0)
            glScalef(bw * 0.6, bl * 0.4, bh * 0.6)
            render_cube_func(1.0, 1.0, 1.0)
            glPopMatrix()
    
    # Seasonal leaf colors
    if season == 'spring':
        base_leaf_color = (0.2, 0.8, 0.3)
        highlight_leaf = (0.3, 0.9, 0.4)
    elif season == 'summer':
        base_leaf_color = (0.1, 0.6, 0.2)
        highlight_leaf = (0.2, 0.7, 0.25)
    else:  # autumn
        base_leaf_color = (0.8, 0.5, 0.2)
        highlight_leaf = (0.9, 0.3, 0.1)
    
    if event_system:
        base_leaf_color = event_system.get_color_modifier(base_leaf_color, tree['z'])
        highlight_leaf = event_system.get_color_modifier(highlight_leaf, tree['z'])
    
    # Dense canopy clusters
    random.seed(int(tree['z'] * 20))
    canopy_clusters = [
        (0.0, tree['trunk_height'] + tree['leaf_height'] * 0.5, 0.0, tree['leaf_width'], tree['leaf_height'] * 0.6, tree['leaf_depth']),
        (0.25, tree['trunk_height'] + tree['leaf_height'] * 0.7, 0.2, tree['leaf_width'] * 0.7, tree['leaf_height'] * 0.5, tree['leaf_depth'] * 0.7),
        (-0.2, tree['trunk_height'] + tree['leaf_height'] * 0.65, -0.15, tree['leaf_width'] * 0.75, tree['leaf_height'] * 0.55, tree['leaf_depth'] * 0.75),
        (0.15, tree['trunk_height'] + tree['leaf_height'] * 0.8, 0.25, tree['leaf_width'] * 0.6, tree['leaf_height'] * 0.45, tree['leaf_depth'] * 0.6),
        (-0.25, tree['trunk_height'] + tree['leaf_height'] * 0.75, -0.2, tree['leaf_width'] * 0.65, tree['leaf_height'] * 0.5, tree['leaf_depth'] * 0.65),
    ]
    
    for cx, cy, cz, cw, ch, cd in canopy_clusters:
        mix_factor = random.uniform(0.3, 0.7)
        leaf_color = (
            base_leaf_color[0] * mix_factor + highlight_leaf[0] * (1 - mix_factor),
            base_leaf_color[1] * mix_factor + highlight_leaf[1] * (1 - mix_factor),
            base_leaf_color[2] * mix_factor + highlight_leaf[2] * (1 - mix_factor)
        )
        
        if lighting_system:
            lit_leaves = lighting_system.apply_lighting_to_object(leaf_color, cy, True)
            glColor3f(lit_leaves[0], lit_leaves[1], lit_leaves[2])
        else:
            glColor3f(leaf_color[0], leaf_color[1], leaf_color[2])
        
        glPushMatrix()
        glTranslatef(cx, cy, cz)
        glRotatef(random.uniform(-5, 5), 0, 1, 0)
        glScalef(cw, ch, cd)
        render_cube_func(1.0, 1.0, 1.0)
        glPopMatrix()
    
    # Spring flowers
    if season == 'spring':
        flower_color = (1.0, 0.9, 0.9)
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
            render_cube_func(1.0, 1.0, 1.0)
            glPopMatrix()
    
    # Fallen leaves (autumn)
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
            render_cube_func(1.0, 1.0, 1.0)
            glPopMatrix()
    
    # Grass tufts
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
        render_cube_func(1.0, 1.0, 1.0)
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
        render_cube_func(1.0, 1.0, 1.0)
        glPopMatrix()
    
    # Dappled shadow
    if lighting_system:
        shadow_color = lighting_system.get_shadow_color((0.3, 0.3, 0.3))
        glColor3f(shadow_color[0], shadow_color[1], shadow_color[2])
        glPushMatrix()
        glTranslatef(0.0, -0.01, 0.0)
        glScalef(tree['leaf_width'] * 1.2, 0.02, tree['leaf_depth'] * 1.2)
        render_cube_func(1.0, 1.0, 1.0)
        glPopMatrix()
    
    glPopMatrix()

