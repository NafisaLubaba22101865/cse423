"""
Character System - Manages playable characters, customization, and unlock system
Uses ONLY Python data structures (no external libraries)

Features:
- Multiple playable characters (Metro Commuter, Metro Staff, Security Officer)
- Character customization (outfit colors, shoes, backpacks)
- Unlock system (coins, distance milestones, achievements)
"""

# Character types
CHARACTER_METRO_COMMUTER = 0
CHARACTER_METRO_STAFF = 1
CHARACTER_SECURITY_OFFICER = 2

# Customization categories
CUSTOM_OUTFIT_COLOR = "outfit_color"
CUSTOM_SHOES = "shoes"
CUSTOM_BACKPACK = "backpack"

class CharacterSystem:
    def __init__(self):
        # Available characters with their properties
        self.characters = {
            CHARACTER_METRO_COMMUTER: {
                'name': 'Metro Commuter',
                'base_colors': {
                    'body': (0.8, 0.7, 0.6),  # Skin tone
                    'outfit': (0.2, 0.4, 0.8),  # Blue outfit (default)
                    'hair': (0.3, 0.2, 0.1),  # Brown hair
                },
                'unlock_condition': {'type': 'distance', 'value': 0},  # Starts unlocked
                'unlocked': True
            },
            CHARACTER_METRO_STAFF: {
                'name': 'Metro Staff',
                'base_colors': {
                    'body': (0.8, 0.7, 0.6),
                    'outfit': (0.9, 0.6, 0.1),  # Orange/yellow uniform
                    'hair': (0.2, 0.2, 0.2),  # Dark hair
                },
                'unlock_condition': {'type': 'coins', 'value': 50},  # Unlock at 50 coins
                'unlocked': False
            },
            CHARACTER_SECURITY_OFFICER: {
                'name': 'Security Officer',
                'base_colors': {
                    'body': (0.8, 0.7, 0.6),
                    'outfit': (0.1, 0.1, 0.1),  # Dark uniform
                    'hair': (0.3, 0.2, 0.1),
                },
                'unlock_condition': {'type': 'distance', 'value': 500},  # Unlock at 500m
                'unlocked': False
            }
        }
        
        # Current selected character
        self.current_character = CHARACTER_METRO_COMMUTER
        
        # Customization options
        self.customizations = {
            'outfit_colors': [
                {'name': 'Blue', 'color': (0.2, 0.4, 0.8), 'unlocked': True},
                {'name': 'Red', 'color': (0.8, 0.2, 0.2), 'unlocked': True},
                {'name': 'Green', 'color': (0.2, 0.8, 0.3), 'unlock_condition': {'type': 'coins', 'value': 20}, 'unlocked': False},
                {'name': 'Purple', 'color': (0.7, 0.2, 0.9), 'unlock_condition': {'type': 'distance', 'value': 200}, 'unlocked': False},
            ],
            'shoes': [
                {'name': 'Sneakers', 'color': (0.9, 0.9, 0.9), 'unlocked': True},
                {'name': 'Boots', 'color': (0.3, 0.2, 0.1), 'unlock_condition': {'type': 'coins', 'value': 30}, 'unlocked': False},
                {'name': 'Sport Shoes', 'color': (0.9, 0.1, 0.1), 'unlock_condition': {'type': 'distance', 'value': 300}, 'unlocked': False},
            ],
            'backpacks': [
                {'name': 'None', 'color': None, 'unlocked': True},
                {'name': 'Black Backpack', 'color': (0.1, 0.1, 0.1), 'unlock_condition': {'type': 'coins', 'value': 25}, 'unlocked': False},
                {'name': 'Blue Backpack', 'color': (0.2, 0.5, 0.9), 'unlock_condition': {'type': 'distance', 'value': 250}, 'unlocked': False},
                {'name': 'Red Backpack', 'color': (0.9, 0.2, 0.2), 'unlock_condition': {'type': 'coins', 'value': 75}, 'unlocked': False},
            ]
        }
        
        # Current customizations for selected character
        self.current_customizations = {
            'outfit_color': 0,  # Index into outfit_colors
            'shoes': 0,  # Index into shoes
            'backpack': 0  # Index into backpacks
        }
        
        # Achievement tracking for unlocks
        self.total_coins_collected = 0
        self.max_distance_reached = 0.0
        
    def check_unlocks(self, coins_collected, distance_reached):
        """
        Check and unlock characters/items based on achievements.
        
        Args:
            coins_collected: Total coins collected
            distance_reached: Maximum distance reached
        """
        self.total_coins_collected = coins_collected
        self.max_distance_reached = distance_reached
        
        # Check character unlocks
        for char_id, char_data in self.characters.items():
            if not char_data['unlocked']:
                condition = char_data['unlock_condition']
                if condition['type'] == 'coins' and coins_collected >= condition['value']:
                    char_data['unlocked'] = True
                    print(f"Character unlocked: {char_data['name']}!")
                elif condition['type'] == 'distance' and distance_reached >= condition['value']:
                    char_data['unlocked'] = True
                    print(f"Character unlocked: {char_data['name']}!")
        
        # Check customization unlocks
        for category in ['outfit_colors', 'shoes', 'backpacks']:
            for item in self.customizations[category]:
                if not item.get('unlocked', False) and 'unlock_condition' in item:
                    condition = item['unlock_condition']
                    if condition['type'] == 'coins' and coins_collected >= condition['value']:
                        item['unlocked'] = True
                        print(f"Unlocked {category}: {item['name']}!")
                    elif condition['type'] == 'distance' and distance_reached >= condition['value']:
                        item['unlocked'] = True
                        print(f"Unlocked {category}: {item['name']}!")
    
    def select_character(self, character_id):
        """
        Select a character (only if unlocked).
        
        Args:
            character_id: ID of character to select
            
        Returns:
            True if successful, False if character is locked
        """
        if character_id in self.characters and self.characters[character_id]['unlocked']:
            self.current_character = character_id
            return True
        return False
    
    def get_available_characters(self):
        """Get list of unlocked characters."""
        return [char_id for char_id, char_data in self.characters.items() if char_data['unlocked']]
    
    def get_current_character_data(self):
        """Get data for currently selected character."""
        return self.characters[self.current_character]
    
    def set_customization(self, category, index):
        """
        Set customization for current character.
        
        Args:
            category: 'outfit_color', 'shoes', or 'backpack'
            index: Index into the customization list
        """
        category_map = {
            'outfit_color': 'outfit_colors',
            'shoes': 'shoes',
            'backpack': 'backpacks'
        }
        
        actual_category = category_map.get(category, category + 's')
        
        if actual_category in self.customizations:
            items = self.customizations[actual_category]
            if 0 <= index < len(items) and items[index].get('unlocked', False):
                if category == 'outfit_color':
                    self.current_customizations['outfit_color'] = index
                elif category == 'shoes':
                    self.current_customizations['shoes'] = index
                elif category == 'backpack':
                    self.current_customizations['backpack'] = index
                return True
        return False
    
    def get_current_customizations(self):
        """Get current customization selections."""
        outfit_color = self.customizations['outfit_colors'][self.current_customizations['outfit_color']]['color']
        shoes_color = self.customizations['shoes'][self.current_customizations['shoes']]['color']
        backpack_item = self.customizations['backpacks'][self.current_customizations['backpack']]
        backpack_color = backpack_item['color'] if backpack_item['color'] else None
        
        return {
            'outfit_color': outfit_color,
            'shoes_color': shoes_color,
            'backpack_color': backpack_color,
            'has_backpack': backpack_color is not None
        }
    
    def get_character_colors(self):
        """
        Get final colors for current character with customizations applied.
        
        Returns:
            Dictionary with body, outfit, hair, shoes, backpack colors
        """
        char_data = self.get_current_character_data()
        customizations = self.get_current_customizations()
        
        return {
            'body': char_data['base_colors']['body'],
            'outfit': customizations['outfit_color'],
            'hair': char_data['base_colors']['hair'],
            'shoes': customizations['shoes_color'],
            'backpack': customizations['backpack_color'],
            'has_backpack': customizations['has_backpack']
        }

