import pygame
from game.config import *
import math

class Player:
    """Player character"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 48
        self.speed = PLAYER_SPEED
        self.velocity_x = 0
        self.velocity_y = 0
        
        self.stats = {
            'health': PLAYER_HEALTH,
            'max_health': PLAYER_HEALTH,
            'mana': PLAYER_MANA,
            'max_mana': PLAYER_MANA,
            'level': 1,
            'experience': 0,
            'experience_for_level': 100,
            'damage': 10,
            'armor': 5
        }
        
        self.direction = 0
        
        self.surface = pygame.Surface((self.width, self.height))
        self.surface.fill(COLOR_BLUE)
        self.rect = self.surface.get_rect(topleft=(x, y))
    
    def update(self, dt, input_handler):
        """Update player state"""
        move_x, move_y = input_handler.get_movement_vector()
        
        if move_x != 0 or move_y != 0:
            magnitude = math.sqrt(move_x**2 + move_y**2)
            move_x /= magnitude
            move_y /= magnitude
            self.direction = math.degrees(math.atan2(-move_y, move_x))
        
        self.velocity_x = move_x * self.speed
        self.velocity_y = move_y * self.speed
        
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        
        self.x = max(0, min(self.x, WORLD_WIDTH - self.width))
        self.y = max(0, min(self.y, WORLD_HEIGHT - self.height))
        
        self.rect.topleft = (self.x, self.y)
    
    def render(self, surface, camera):
        """Render player"""
        screen_x = self.rect.x - camera.x
        screen_y = self.rect.y - camera.y
        
        if -self.width < screen_x < surface.get_width() and \
           -self.height < screen_y < surface.get_height():
            surface.blit(self.surface, (screen_x, screen_y))
    
    def take_damage(self, damage):
        """Take damage"""
        self.stats['health'] = max(0, self.stats['health'] - damage)
    
    def heal(self, amount):
        """Heal player"""
        self.stats['health'] = min(self.stats['max_health'], self.stats['health'] + amount)
    
    def gain_experience(self, amount):
        """Gain experience points"""
        self.stats['experience'] += amount
        
        if self.stats['experience'] >= self.stats['experience_for_level']:
            self.level_up()
    
    def level_up(self):
        """Level up player"""
        self.stats['level'] += 1
        self.stats['experience'] = 0
        self.stats['experience_for_level'] = int(self.stats['experience_for_level'] * 1.5)
        
        self.stats['max_health'] += 20
        self.stats['health'] = self.stats['max_health']
        self.stats['max_mana'] += 10
        self.stats['mana'] = self.stats['max_mana']
        self.stats['damage'] += 2
        self.stats['armor'] += 1
        
        print(f"Level up! Now level {self.stats['level']}")
