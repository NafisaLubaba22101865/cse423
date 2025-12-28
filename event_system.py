"""
Dynamic Event System - Random in-game events for variety and engagement

Events:
- Rush Hour Mode: More obstacles, faster trains, crowd elements
- Power Cut Zones: Reduced visibility with darker colors (glColor3f)
- Emergency Announcements: Visual cues for warnings

All events triggered using Python variables (player position, progress, random).
Uses ONLY allowed OpenGL functions (glColor3f for visual changes).
"""
import random
import math

class EventSystem:
    def __init__(self):
        # Active events
        self.active_events = []
        
        # Event types
        self.event_types = ['rush_hour', 'power_cut', 'emergency']
        
        # Rush Hour Mode
        self.rush_hour_active = False
        self.rush_hour_duration = 30.0  # seconds
        self.rush_hour_start_time = 0.0
        self.rush_hour_obstacle_multiplier = 2.0  # Double obstacles
        self.rush_hour_train_speed_multiplier = 1.5  # 50% faster trains
        
        # Power Cut Zones
        self.power_cut_zones = []  # List of zone positions
        self.power_cut_zone_length = 50.0  # Length of each zone
        self.power_cut_darkness = 0.3  # Darkness factor (0.0 = black, 1.0 = normal)
        
        # Emergency Announcements
        self.active_announcements = []  # List of active announcements
        self.announcement_duration = 3.0  # seconds
        self.last_announcement_time = 0.0
        
        # Event triggering
        self.event_trigger_distance = 100.0  # Trigger event every 100 units
        self.last_event_trigger_position = 0.0
        self.event_probability = 0.3  # 30% chance per trigger point
        
        # Crowd elements for Rush Hour
        self.crowd_elements = []
        
    def update(self, player_z, current_time):
        """
        Update event system based on player position and time.
        Uses Python variables for triggering.
        """
        # Check for event triggers based on player position
        if player_z - self.last_event_trigger_position >= self.event_trigger_distance:
            self.last_event_trigger_position = player_z
            
            # Random chance to trigger event
            if random.random() < self.event_probability:
                self.trigger_random_event(player_z, current_time)
        
        # Update active events
        self.update_rush_hour(current_time)
        self.update_power_cut_zones(player_z)
        self.update_announcements(current_time)
        self.update_crowd_elements(player_z)
    
    def trigger_random_event(self, player_z, current_time):
        """Trigger a random event based on player position."""
        event_type = random.choice(self.event_types)
        
        if event_type == 'rush_hour' and not self.rush_hour_active:
            self.activate_rush_hour(current_time)
        elif event_type == 'power_cut':
            self.activate_power_cut_zone(player_z)
        elif event_type == 'emergency':
            self.trigger_emergency_announcement(current_time, player_z)
    
    def activate_rush_hour(self, current_time):
        """Activate Rush Hour Mode."""
        self.rush_hour_active = True
        self.rush_hour_start_time = current_time
        print("RUSH HOUR MODE ACTIVATED! More obstacles and faster trains!")
    
    def update_rush_hour(self, current_time):
        """Update Rush Hour Mode duration."""
        if self.rush_hour_active:
            elapsed = current_time - self.rush_hour_start_time
            if elapsed >= self.rush_hour_duration:
                self.rush_hour_active = False
                print("Rush Hour Mode ended.")
    
    def activate_power_cut_zone(self, player_z):
        """Activate a Power Cut Zone at current position."""
        zone_start = player_z + 20.0  # Start ahead of player
        zone = {
            'start_z': zone_start,
            'end_z': zone_start + self.power_cut_zone_length,
            'darkness': self.power_cut_darkness
        }
        self.power_cut_zones.append(zone)
        print(f"POWER CUT ZONE ahead! Reduced visibility from Z={zone_start:.1f} to Z={zone['end_z']:.1f}")
    
    def update_power_cut_zones(self, player_z):
        """Update Power Cut Zones - remove old ones."""
        self.power_cut_zones = [
            zone for zone in self.power_cut_zones
            if zone['end_z'] > player_z - 50.0
        ]
    
    def trigger_emergency_announcement(self, current_time, player_z):
        """Trigger an emergency announcement."""
        announcement_types = [
            "WARNING: Fast train approaching!",
            "CAUTION: High obstacle density ahead!",
            "ALERT: Hazard zone detected!",
            "NOTICE: Rush hour conditions ahead!"
        ]
        
        message = random.choice(announcement_types)
        announcement = {
            'message': message,
            'start_time': current_time,
            'duration': self.announcement_duration
        }
        self.active_announcements.append(announcement)
        print(f"EMERGENCY: {message}")
    
    def update_announcements(self, current_time):
        """Update active announcements - remove expired ones."""
        self.active_announcements = [
            ann for ann in self.active_announcements
            if current_time - ann['start_time'] < ann['duration']
        ]
    
    def is_in_power_cut_zone(self, z_position):
        """Check if position is in a power cut zone."""
        for zone in self.power_cut_zones:
            if zone['start_z'] <= z_position <= zone['end_z']:
                return zone['darkness']
        return 1.0  # Normal brightness
    
    def get_color_modifier(self, base_color, z_position):
        """
        Get color modifier for power cut zones.
        Uses glColor3f() compatible color values.
        Returns modified color tuple.
        """
        darkness = self.is_in_power_cut_zone(z_position)
        if darkness < 1.0:
            # Apply darkness factor
            return (
                base_color[0] * darkness,
                base_color[1] * darkness,
                base_color[2] * darkness
            )
        return base_color
    
    def generate_crowd_elements(self, player_z):
        """Generate crowd elements for Rush Hour Mode."""
        if not self.rush_hour_active:
            return []
        
        # Generate crowd elements ahead of player
        num_elements = 5
        elements = []
        for i in range(num_elements):
            z_pos = player_z + 20.0 + (i * 10.0)
            x_pos = random.choice([-2.0, -1.0, 0.0, 1.0, 2.0])
            element = {
                'x': x_pos,
                'z': z_pos,
                'type': random.choice(['person', 'group'])
            }
            elements.append(element)
        
        return elements
    
    def update_crowd_elements(self, player_z):
        """Update crowd elements for Rush Hour Mode."""
        if self.rush_hour_active:
            self.crowd_elements = self.generate_crowd_elements(player_z)
        else:
            self.crowd_elements = []
    
    def get_rush_hour_multipliers(self):
        """Get multipliers for Rush Hour Mode."""
        if self.rush_hour_active:
            return {
                'obstacle_multiplier': self.rush_hour_obstacle_multiplier,
                'train_speed_multiplier': self.rush_hour_train_speed_multiplier
            }
        return {
            'obstacle_multiplier': 1.0,
            'train_speed_multiplier': 1.0
        }
    
    def get_active_announcements(self):
        """Get currently active announcements."""
        return self.active_announcements
    
    def is_rush_hour_active(self):
        """Check if Rush Hour Mode is active."""
        return self.rush_hour_active
    
    def get_crowd_elements(self):
        """Get crowd elements for rendering."""
        return self.crowd_elements
