"""
Game Manager - Manages game state, score, collision detection, and UI

Game Features:
- Score system
- Collision detection
- Game over/restart
- Distance tracking
- Simple UI display

All logic in Python - no external libraries for game logic.
"""
import math

class GameManager:
    def __init__(self):
        self.score = 0
        self.distance = 0.0
        self.game_over = False
        self.high_score = 0
        self.lives = 3
        self.cheat_mode = False  # Cheat mode: when True, player cannot die
        self.start_time = None  # Game start time for speed scaling
        self.elapsed_time = 0.0  # Elapsed time since game start
        self.last_score_update_time = 0.0  # Last time score was updated (for +10 per second)
        self.total_coins_collected = 0  # Total coins collected (for unlocks)
        
    def update_score(self, points):
        """Add points to score."""
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
    
    def add_coin(self):
        """Increment coin count (for unlocks)."""
        self.total_coins_collected += 1
    
    def update_distance(self, player_z):
        """Update distance traveled."""
        self.distance = max(self.distance, player_z)
    
    def update_time(self, current_time):
        """Update elapsed time since game start and scoring (+10 points per second)."""
        if self.start_time is None:
            self.start_time = current_time
            self.last_score_update_time = current_time
        
        self.elapsed_time = current_time - self.start_time
        
        # Scoring system: +10 points per second of survival
        # Only update score if game is not over
        if not self.game_over:
            # Calculate how many seconds have passed since last update
            time_since_last_update = current_time - self.last_score_update_time
            
            # Add 10 points for each full second
            seconds_passed = int(time_since_last_update)
            if seconds_passed > 0:
                self.score += seconds_passed * 10
                self.last_score_update_time += seconds_passed  # Update to avoid losing fractional seconds
                
                # Update high score
                if self.score > self.high_score:
                    self.high_score = self.score
    
    def get_speed_multiplier(self):
        """
        Get speed multiplier for obstacles and trains based on elapsed time.
        - First 20 seconds: 0.7x speed (slower, easier)
        - After 20 seconds: Gradually increases from 0.7x to 1.5x over time
        """
        if self.elapsed_time < 20.0:
            # First 20 seconds: slower (70% speed)
            return 0.7
        else:
            # After 20 seconds: gradually increase speed
            # Linear increase from 0.7 to 1.5 over 60 seconds (from 20s to 80s)
            time_past_20 = self.elapsed_time - 20.0
            # Increase from 0.7 to 1.5 over 60 seconds
            speed_increase = min(time_past_20 / 60.0, 1.0)  # Clamp to 1.0
            multiplier = 0.7 + (speed_increase * 0.8)  # 0.7 + (0 to 0.8) = 0.7 to 1.5
            return min(multiplier, 1.5)  # Cap at 1.5x speed
    
    def toggle_cheat_mode(self):
        """Toggle cheat mode on/off."""
        self.cheat_mode = not self.cheat_mode
        return self.cheat_mode
    
    def check_collision_with_obstacle(self, player_bounds, obstacle, obstacle_generator=None):
        """Check collision between player and obstacle."""
        # Get obstacle bounds based on type
        if obstacle['type'] in ['pillar', 'wall', 'barrier']:
            # Static obstacle bounds
            obs_min_x = obstacle['x'] - obstacle['scale']['x'] / 2.0
            obs_max_x = obstacle['x'] + obstacle['scale']['x'] / 2.0
            obs_min_y = 0.0
            obs_max_y = obstacle['scale']['y']
            obs_min_z = obstacle['z'] - obstacle['scale']['z'] / 2.0
            obs_max_z = obstacle['z'] + obstacle['scale']['z'] / 2.0
        else:
            # Dynamic obstacle - get current position
            if obstacle['type'] == 'sliding_block' and obstacle_generator:
                obstacle_id = obstacle['id']
                current_offset = obstacle_generator.sliding_block_positions.get(obstacle_id, 0.0)
                x_pos = obstacle['base_x'] + current_offset
            else:
                x_pos = obstacle.get('x', 0.0)
            
            size = obstacle.get('size', 1.0)
            obs_min_x = x_pos - size / 2.0
            obs_max_x = x_pos + size / 2.0
            obs_min_y = 0.0
            obs_max_y = size
            obs_min_z = obstacle['z'] - size / 2.0
            obs_max_z = obstacle['z'] + size / 2.0
        
        # Check collision
        return (player_bounds['max_x'] >= obs_min_x and 
                player_bounds['min_x'] <= obs_max_x and
                player_bounds['max_y'] >= obs_min_y and 
                player_bounds['min_y'] <= obs_max_y and
                player_bounds['max_z'] >= obs_min_z and 
                player_bounds['min_z'] <= obs_max_z)
    
    def check_collision_with_train(self, player_bounds, train, train_generator):
        """Check collision between player and train. Accounts for train X position on tracks."""
        # Use train generator's dimensions
        train_width = train_generator.train_width
        train_height = train_generator.train_height
        train_length = train_generator.train_length
        
        # Train is positioned at train['x'] (lane position: -6.0, 0.0, or 6.0)
        train_center_x = train['x']
        train_min_x = train_center_x - train_width / 2.0
        train_max_x = train_center_x + train_width / 2.0
        train_min_y = 0.0
        train_max_y = train_height
        train_min_z = train['z'] - train_length / 2.0
        train_max_z = train['z'] + train_length / 2.0
        
        return (player_bounds['max_x'] >= train_min_x and 
                player_bounds['min_x'] <= train_max_x and
                player_bounds['max_y'] >= train_min_y and 
                player_bounds['min_y'] <= train_max_y and
                player_bounds['max_z'] >= train_min_z and 
                player_bounds['min_z'] <= train_max_z)
    
    def handle_collision(self):
        """Handle player collision with obstacle. Respects cheat mode."""
        if self.cheat_mode:
            # In cheat mode, player cannot die
            return False  # Return False to indicate no death occurred
        
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
        return True  # Return True to indicate collision was handled
    
    def reset_game(self):
        """Reset game state."""
        self.score = 0
        self.distance = 0.0
        self.game_over = False
        self.lives = 3
        self.start_time = None  # Reset start time
        self.elapsed_time = 0.0
        self.last_score_update_time = 0.0  # Reset score update time
        # Note: cheat_mode is NOT reset on game restart (stays as player set it)
        # Note: total_coins_collected is NOT reset (persists across games for unlocks)
    
    def get_score_text(self):
        """Get formatted score text for display."""
        cheat_text = " [CHEAT MODE]" if self.cheat_mode else ""
        return f"Score: {self.score} | Distance: {int(self.distance)}m | Lives: {self.lives}{cheat_text}"
    
    def get_game_over_text(self):
        """Get game over text."""
        return f"GAME OVER - Final Score: {self.score} | High Score: {self.high_score} | Press R to Restart"

