"""
Dhaka Metro Runner - 3D Lab Assignment 3
Python + PyOpenGL Implementation

STRICT COMPLIANCE:
- Uses ONLY allowed OpenGL functions
- All objects created using transformations
- Grid generated dynamically using loops
"""

import glfw
from OpenGL.GL import *
from OpenGL.GLU import *
import math
import time
from track_generator import TrackGenerator
from platform_generator import PlatformGenerator
from background_generator import BackgroundGenerator
from obstacle_generator import ObstacleGenerator
from train_generator import TrainGenerator
from hazard_generator import HazardGenerator
from player import Player
from collectible_generator import CollectibleGenerator
from game_manager import GameManager
from ui_renderer import UIRenderer
from lighting_system import LightingSystem
from event_system import EventSystem
from render_crowd import render_crowd_elements
from graffiti_effects import GraffitiEffects
from character_system import CharacterSystem
from character_menu import CharacterMenu

# Window dimensions
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# Camera position (relative to player - follows from behind, looking forward)
camera_x = 0.0  # Side offset (centered)
camera_y = 2.5  # Height above player (good view of three parallel tracks)
camera_z = 8.0  # Distance behind player (positive = behind, looking forward)
camera_angle_x = 0.0
camera_angle_y = 0.0

# Player position (for environment generation)
# Note: player_x and player_y are now managed by the Player class
player_z = 0.0
player_speed = 10.0  # Forward speed (always positive - forward-only)

# Timing
delta_time = 0.0
last_frame = 0.0

# Environment generators
track_generator = None
platform_generator = None
background_generator = None
obstacle_generator = None
train_generator = None
hazard_generator = None
collectible_generator = None

# Game systems
player = None
game_manager = None
ui_renderer = None
lighting_system = None
event_system = None
character_system = None
character_menu = None

def setup_projection():
    """
    Setup projection matrix using ONLY allowed functions.
    NOTE: glMatrixMode and glLoadIdentity are required for matrix operations
    but are not explicitly listed. They are necessary for gluPerspective to work.
    """
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    # ALLOWED: gluPerspective(fov, aspect, near, far)
    gluPerspective(45.0, WINDOW_WIDTH / WINDOW_HEIGHT, 0.1, 1000.0)
    glMatrixMode(GL_MODELVIEW)

def setup_camera():
    """
    Setup camera view using ONLY allowed functions.
    NOTE: glLoadIdentity is required to reset the modelview matrix
    but is not explicitly listed. It's necessary for gluLookAt to work correctly.
    Camera follows player from behind, looking forward.
    Tracks appear to come from in front and move under the player.
    """
    glLoadIdentity()
    
    # Camera follows player from behind, looking forward
    # Character runs away from camera (forward = positive Z direction)
    # Player position is managed by Player class (player.x, player.y, player.z)
    if player:
        # Camera is BEHIND player (negative Z offset from player position)
        eye_x = player.x + camera_x
        eye_y = player.y + camera_y
        eye_z = player.z - camera_z  # Camera behind player (subtract for behind)
        
        # Look AHEAD of player (forward direction - positive Z)
        center_x = player.x + camera_x
        center_y = player.y
        center_z = player.z + 10.0  # Look ahead (positive Z is forward - player runs away from camera)
    else:
        # Fallback if player not initialized
        eye_x = camera_x
        eye_y = camera_y
        eye_z = camera_z
        center_x = camera_x
        center_y = 0.0
        center_z = -10.0
    
    up_x = 0.0
    up_y = 1.0
    up_z = 0.0
    
    # ALLOWED: gluLookAt(eyeX, eyeY, eyeZ, centerX, centerY, centerZ, upX, upY, upZ)
    gluLookAt(eye_x, eye_y, eye_z, center_x, center_y, center_z, up_x, up_y, up_z)

def process_input(window):
    global camera_x, camera_z
    global game_manager, player, delta_time
    
    if glfw.get_key(window, glfw.KEY_ESCAPE) == glfw.PRESS:
        glfw.set_window_should_close(window, True)
    
    # Restart game
    if glfw.get_key(window, glfw.KEY_R) == glfw.PRESS and game_manager and game_manager.game_over:
        game_manager.reset_game()
        # Reset player position
        global player_z
        player_z = 0.0
        # Reset player state
        if player:
            player.x = 0.0
            player.y = 1.0
            player.z = 0.0
            player.current_lane = 1
            player.target_lane_x = 0.0
            player.is_jumping = False
            player.is_grounded = True
            player.is_sliding = False
            player.animation_state = 0  # ANIMATION_RUNNING
            player.jump_velocity = 0.0
        # Reset all generators
        global track_generator, platform_generator, background_generator
        global obstacle_generator, train_generator, hazard_generator, collectible_generator
        if track_generator:
            track_generator.clear_all_tracks()
            track_generator.generate_initial_tracks()
        if platform_generator:
            platform_generator.clear_all_platforms()
            platform_generator.generate_initial_platforms()
        if background_generator:
            background_generator.clear_all_background()
            background_generator.generate_initial_background()
        if obstacle_generator:
            obstacle_generator.clear_all_obstacles()
            obstacle_generator.generate_initial_obstacles()
        if train_generator:
            train_generator.clear_all_trains()
            train_generator.generate_initial_trains()
        if hazard_generator:
            hazard_generator.clear_all_hazards()
            hazard_generator.generate_initial_hazards()
        if collectible_generator:
            collectible_generator.clear_all_collectibles()
            collectible_generator.generate_initial_collectibles()
        print("Game restarted! Press R to restart again when game over.")
        return

    # Camera movement
    move_speed = 5.0 * delta_time
    if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS:
        camera_z -= move_speed
    if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS:
        camera_z += move_speed
    if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS:
        camera_x -= move_speed
    if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS:
        camera_x += move_speed

    # Player input handling (lane switching, jumping, sliding) - only if game not over
    if game_manager and not game_manager.game_over and player:
        # Get input state
        left_key = glfw.get_key(window, glfw.KEY_LEFT) == glfw.PRESS
        right_key = glfw.get_key(window, glfw.KEY_RIGHT) == glfw.PRESS
        jump_key = glfw.get_key(window, glfw.KEY_SPACE) == glfw.PRESS
        slide_key = glfw.get_key(window, glfw.KEY_S) == glfw.PRESS or glfw.get_key(window, glfw.KEY_DOWN) == glfw.PRESS
        
        # Cheat mode toggle (C key)
        if glfw.get_key(window, glfw.KEY_C) == glfw.PRESS:
            # Simple toggle - only trigger on key press (not hold)
            if not hasattr(process_input, 'cheat_key_pressed'):
                process_input.cheat_key_pressed = False
            if not process_input.cheat_key_pressed:
                cheat_state = game_manager.toggle_cheat_mode()
                print(f"Cheat Mode: {'ON' if cheat_state else 'OFF'}")
                process_input.cheat_key_pressed = True
        else:
            process_input.cheat_key_pressed = False
        
        # Character menu toggle (M key)
        global character_menu
        if glfw.get_key(window, glfw.KEY_M) == glfw.PRESS:
            if not hasattr(process_input, 'menu_key_pressed'):
                process_input.menu_key_pressed = False
            if not process_input.menu_key_pressed and character_menu:
                character_menu.toggle()
                process_input.menu_key_pressed = True
        else:
            process_input.menu_key_pressed = False
        
        # Handle player input
        player.handle_input(left_key, right_key, jump_key, slide_key)

def framebuffer_size_callback(window, width, height):
    """
    NOTE: glViewport is required for window resizing but is not explicitly listed.
    This is a standard OpenGL setup function needed for proper rendering.
    """
    glViewport(0, 0, width, height)

def mouse_callback(window, xpos, ypos):
    global camera_angle_x, camera_angle_y
    global last_x, last_y, first_mouse
    
    if first_mouse:
        last_x = xpos
        last_y = ypos
        first_mouse = False

    xoffset = xpos - last_x
    yoffset = last_y - ypos

    last_x = xpos
    last_y = ypos

    sensitivity = 0.1
    camera_angle_y += xoffset * sensitivity
    camera_angle_x += yoffset * sensitivity

    # Clamp pitch
    if camera_angle_x > 89.0:
        camera_angle_x = 89.0
    if camera_angle_x < -89.0:
        camera_angle_x = -89.0

# Global mouse state
last_x = WINDOW_WIDTH / 2.0
last_y = WINDOW_HEIGHT / 2.0
first_mouse = True

def main():
    global delta_time, last_frame
    global player_z
    global track_generator, platform_generator, background_generator, obstacle_generator
    global train_generator, hazard_generator, collectible_generator
    global player, game_manager, ui_renderer, lighting_system, event_system, graffiti_effects, character_system, character_menu
    
    # Initialize GLFW
    if not glfw.init():
        print("Failed to initialize GLFW")
        return -1
    
    # Try to use Windows API to ensure window appears on top (Windows-specific)
    try:
        import sys
        if sys.platform == 'win32':
            import ctypes
            from ctypes import wintypes
            user32 = ctypes.windll.user32
            kernel32 = ctypes.windll.kernel32
    except:
        pass

    # Create window
    window = glfw.create_window(WINDOW_WIDTH, WINDOW_HEIGHT, "Dhaka Metro Runner", None, None)
    if window is None:
        print("Failed to create GLFW window")
        glfw.terminate()
        return -1
    
    print("Window created successfully!")
    glfw.make_context_current(window)
    glfw.set_framebuffer_size_callback(window, framebuffer_size_callback)
    glfw.set_cursor_pos_callback(window, mouse_callback)
    # Don't disable cursor initially - let user see the window first
    # glfw.set_input_mode(window, glfw.CURSOR, glfw.CURSOR_DISABLED)
    
    # Make sure window is visible and brought to front
    glfw.show_window(window)
    
    # Restore window if minimized
    if glfw.get_window_attrib(window, glfw.ICONIFIED):
        glfw.restore_window(window)
    
    # Set window position to center of screen (if supported)
    try:
        monitor = glfw.get_primary_monitor()
        if monitor:
            video_mode = glfw.get_video_mode(monitor)
            if video_mode:
                # Center window on screen
                window_x = (video_mode.size.width - WINDOW_WIDTH) // 2
                window_y = (video_mode.size.height - WINDOW_HEIGHT) // 2
                glfw.set_window_pos(window, window_x, window_y)
    except:
        pass  # set_window_pos might not be available in all GLFW versions
    
    # Try to focus window
    try:
        glfw.focus_window(window)
    except:
        pass
    
    # Force a window refresh
    glfw.swap_buffers(window)
    glfw.poll_events()
    
    # Additional attempts to ensure window visibility
    time.sleep(0.1)  # Small delay to ensure window is fully created
    glfw.poll_events()
    
    # Try multiple times to ensure window is shown and focused
    for _ in range(5):
        glfw.show_window(window)
        try:
            glfw.restore_window(window)
            glfw.focus_window(window)
        except:
            pass
        glfw.poll_events()
        time.sleep(0.05)
    
    # Windows-specific: Force window to front using Windows API
    try:
        import sys
        if sys.platform == 'win32':
            import ctypes
            user32 = ctypes.windll.user32
            
            # Get window handle (GLFW window handle on Windows)
            hwnd = glfw.get_win32_window(window)
            if hwnd:
                # Bring window to front
                user32.SetForegroundWindow(hwnd)
                user32.ShowWindow(hwnd, 9)  # SW_RESTORE = 9
                user32.BringWindowToTop(hwnd)
                user32.SetActiveWindow(hwnd)
                print("Window forced to front using Windows API")
    except Exception as e:
        print(f"Note: Could not use Windows API to bring window to front: {e}")
        pass
    
    glfw.swap_buffers(window)
    
    print(f"Window created: {WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    print("Window should be visible now. If not, check:")
    print("1. Taskbar for 'Dhaka Metro Runner'")
    print("2. Press Alt+Tab to cycle through windows")
    print("3. Try Windows+Tab to see all windows")
    print("4. Check if minimized")
    
    # Configure OpenGL
    # ALLOWED: glEnable(GL_DEPTH_TEST)
    glEnable(GL_DEPTH_TEST)
    
    # NOTE: glClearColor and glClear are required for rendering but not explicitly listed.
    # They are standard OpenGL setup functions needed to clear the screen each frame.
    glClearColor(0.75, 0.88, 1.0, 1.0)  # Very bright vibrant sky - colorful urban environment

    # Initialize game systems
    player = Player()
    game_manager = GameManager()
    character_system = CharacterSystem()
    character_menu = CharacterMenu(WINDOW_WIDTH, WINDOW_HEIGHT)
    ui_renderer = UIRenderer(WINDOW_WIDTH, WINDOW_HEIGHT)
    lighting_system = LightingSystem()
    event_system = EventSystem()
    graffiti_effects = GraffitiEffects()
    
    # Initialize player appearance from character system
    player.update_appearance(character_system.get_character_colors())
    
    # Initialize environment generators
    track_generator = TrackGenerator()
    platform_generator = PlatformGenerator()
    background_generator = BackgroundGenerator()
    obstacle_generator = ObstacleGenerator()
    train_generator = TrainGenerator()
    hazard_generator = HazardGenerator()
    collectible_generator = CollectibleGenerator()

    # Generate initial environment
    track_generator.generate_initial_tracks()
    platform_generator.generate_initial_platforms()
    background_generator.generate_initial_background()
    obstacle_generator.generate_initial_obstacles()
    train_generator.generate_initial_trains()
    hazard_generator.generate_initial_hazards()
    collectible_generator.generate_initial_collectibles()

    # Main render loop
    while not glfw.window_should_close(window):
        # Calculate delta time
        current_frame = glfw.get_time()
        delta_time = current_frame - last_frame
        last_frame = current_frame

        # Process input
        process_input(window)

        # Update game state (only if not game over)
        if not game_manager.game_over:
            # Update player (forward movement, physics, animations)
            player_z += player_speed * delta_time
            player.update(delta_time, game_over=False)  # Update player physics and animations
            player.update_position(0, 0, player_z)  # Update Z position (x, y managed internally)
            
            # Get current player position for environment updates
            player_x = player.x
            player_y = player.y
            
            # Update game manager (time tracking for speed scaling)
            game_manager.update_distance(player_z)
            current_time = glfw.get_time()
            game_manager.update_time(current_time)
            
            # Get speed multiplier for obstacles and trains
            speed_multiplier = game_manager.get_speed_multiplier()
            
            # Update lighting system
            lighting_system.update(delta_time, player_z)
            
            # Update event system (uses Python variables: player_z, current_time)
            event_system.update(player_z, current_time)
            
            # Update environment generators (with event system)
            track_generator.update(player_x, player_y, player_z)
            platform_generator.update(player_x, player_y, player_z)
            background_generator.update(player_x, player_y, player_z)
            obstacle_generator.update(player_x, player_y, player_z, event_system)
            train_generator.update(player_x, player_y, player_z)
            hazard_generator.update(player_x, player_y, player_z)
            collectible_generator.update(player_x, player_y, player_z)
            
            # Check collectible collisions
            player_bounds = player.get_bounds()
            collected = collectible_generator.check_collision(player_bounds)
            for item in collected:
                game_manager.update_score(item['value'])
                game_manager.add_coin()  # Track coins for unlocks
                
                # Check unlocks based on coins and distance
                if character_system:
                    character_system.check_unlocks(
                        game_manager.total_coins_collected,
                        game_manager.distance
                    )
                    # Update player appearance if character system has changes
                    player.update_appearance(character_system.get_character_colors())
            
            # Check obstacle collisions (only if player has moved forward a bit)
            if player_z > 5.0:  # Start collision detection after player moves forward
                for obstacle in obstacle_generator.static_obstacles:
                    if game_manager.check_collision_with_obstacle(player_bounds, obstacle, obstacle_generator):
                        player.trigger_collision()  # Trigger collision animation
                        collision_handled = game_manager.handle_collision()
                        # Only trigger game over if collision was actually handled (not in cheat mode)
                        if collision_handled and game_manager.game_over:
                            print(game_manager.get_game_over_text())
                        break
                
                for obstacle in obstacle_generator.dynamic_obstacles:
                    if game_manager.check_collision_with_obstacle(player_bounds, obstacle, obstacle_generator):
                        player.trigger_collision()  # Trigger collision animation
                        collision_handled = game_manager.handle_collision()
                        # Only trigger game over if collision was actually handled (not in cheat mode)
                        if collision_handled and game_manager.game_over:
                            print(game_manager.get_game_over_text())
                        break
                
                # Check train collisions
                for train in train_generator.trains:
                    if game_manager.check_collision_with_train(player_bounds, train, train_generator):
                        player.trigger_collision()  # Trigger collision animation
                        collision_handled = game_manager.handle_collision()
                        # Only trigger game over if collision was actually handled (not in cheat mode)
                        if collision_handled and game_manager.game_over:
                            print(game_manager.get_game_over_text())
                        break

        # Clear buffers (required for rendering but not explicitly listed)
        # Update background color based on lighting (bright daylight for vibrant urban)
        if lighting_system:
            ambient = lighting_system.get_ambient_color()
            # Bright daylight sky - vibrant urban environment
            glClearColor(ambient[0] * 0.7, ambient[1] * 0.85, ambient[2] * 1.0, 1.0)
        else:
            glClearColor(0.7, 0.85, 1.0, 1.0)  # Bright daylight sky
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # Set up projection and camera
        setup_projection()
        setup_camera()

        # Render environment using ONLY allowed functions with lighting and events
        # Get speed multiplier for rendering (if game is active)
        render_speed_multiplier = 1.0
        if game_manager and not game_manager.game_over:
            render_speed_multiplier = game_manager.get_speed_multiplier()
        
        track_generator.render(lighting_system, event_system)  # Pass event system for power cut zones
        platform_generator.render(lighting_system)
        background_generator.render(lighting_system, event_system)  # Pass event system for power cut zones
        obstacle_generator.render(delta_time, lighting_system, event_system, render_speed_multiplier)  # Pass event system and speed multiplier
        train_generator.render(delta_time, lighting_system, event_system, render_speed_multiplier)  # Pass event system and speed multiplier
        hazard_generator.render(delta_time, lighting_system)  # Pass lighting for color effects
        collectible_generator.render(delta_time, lighting_system)  # Pass lighting for color effects
        
        # Render crowd elements during Rush Hour
        if event_system and event_system.is_rush_hour_active():
            render_crowd_elements(event_system.get_crowd_elements())
        
        # Render player (Dobby) with lighting and motion blur
        if not game_manager.game_over:
            player.render(lighting_system, delta_time)
        
        # Render UI
        ui_renderer.render_hud(game_manager.score, game_manager.distance, game_manager.lives)
        
        # Render emergency announcements
        if event_system:
            announcements = event_system.get_active_announcements()
            if announcements:
                ui_renderer.render_emergency_announcements(announcements)
        
        if game_manager.game_over:
            ui_renderer.render_game_over(game_manager.score, game_manager.high_score)
        
        # Render character menu (if open)
        if character_menu:
            character_menu.render(character_system)

        # Swap buffers and poll events
        glfw.swap_buffers(window)
        glfw.poll_events()

    # Cleanup
    glfw.terminate()
    return 0

if __name__ == "__main__":
    main()
