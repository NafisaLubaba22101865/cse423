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
        
    def update_score(self, points):
        """Add points to score."""
        self.score += points
        if self.score > self.high_score:
            self.high_score = self.score
    
    def update_distance(self, player_z):
        """Update distance traveled."""
        self.distance = max(self.distance, player_z)
    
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
        """Check collision between player and train."""
        # Use train generator's dimensions
        train_width = train_generator.train_width
        train_height = train_generator.train_height
        train_length = train_generator.train_length
        
        train_min_x = -train_width / 2.0
        train_max_x = train_width / 2.0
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
        """Handle player collision with obstacle."""
        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
    
    def reset_game(self):
        """Reset game state."""
        self.score = 0
        self.distance = 0.0
        self.game_over = False
        self.lives = 3
    
    def get_score_text(self):
        """Get formatted score text for display."""
        return f"Score: {self.score} | Distance: {int(self.distance)}m | Lives: {self.lives}"
    
    def get_game_over_text(self):
        """Get game over text."""
        return f"GAME OVER - Final Score: {self.score} | High Score: {self.high_score} | Press R to Restart"

