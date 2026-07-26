import pygame
from game.config import *
import random

class Camera:
    """Camera for following player"""
    
    def __init__(self, width, height):
        self.x = 0
        self.y = 0
        self.width = width
        self.height = height
    
    def follow(self, target_x, target_y):
        """Follow player"""
        self.x = target_x - self.width // 2 + 16
        self.y = target_y - self.height // 2 + 24
        
        self.x = max(0, min(self.x, WORLD_WIDTH - self.width))
        self.y = max(0, min(self.y, WORLD_HEIGHT - self.height))


class World:
    """Game world"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.camera = Camera(width, height)
        self.enemies = []
        self.npcs = []
        self.objects = []
        
        self.generate_world()
    
    def generate_world(self):
        """Generate world map"""
        self.background = pygame.Surface((WORLD_WIDTH, WORLD_HEIGHT))
        self.background.fill(COLOR_GRID)
        
        for x in range(0, WORLD_WIDTH, TILE_SIZE):
            pygame.draw.line(self.background, (40, 40, 40), (x, 0), (x, WORLD_HEIGHT))
        for y in range(0, WORLD_HEIGHT, TILE_SIZE):
            pygame.draw.line(self.background, (40, 40, 40), (0, y), (WORLD_WIDTH, y))
        
        self.spawn_npcs()
    
    def spawn_npcs(self):
        """Spawn NPCs in world"""
        npc_names = ['Guard', 'Merchant', 'Innkeeper', 'Blacksmith', 'Mage']
        
        for i, name in enumerate(npc_names):
            x = random.randint(200, WORLD_WIDTH - 200)
            y = random.randint(200, WORLD_HEIGHT - 200)
            npc = NPC(x, y, name)
            self.npcs.append(npc)
    
    def update(self, dt):
        """Update world"""
        for npc in self.npcs:
            npc.update(dt)
    
    def render(self, surface):
        """Render world"""
        surface.blit(self.background, (-self.camera.x, -self.camera.y))
        
        for npc in self.npcs:
            npc.render(surface, self.camera)


class NPC:
    """Non-player character"""
    
    def __init__(self, x, y, name):
        self.x = x
        self.y = y
        self.name = name
        self.width = 32
        self.height = 32
        self.velocity_x = 0
        self.velocity_y = 0
        self.speed = 50
        
        self.target_x = x + random.randint(-100, 100)
        self.target_y = y + random.randint(-100, 100)
        
        colors = [(255, 0, 0), (0, 0, 255), (0, 255, 0), (255, 255, 0), (255, 0, 255)]
        self.color = colors[hash(name) % len(colors)]
        self.surface = pygame.Surface((self.width, self.height))
        self.surface.fill(self.color)
        self.rect = self.surface.get_rect(topleft=(x, y))
        
        self.dialogue = [
            "Hello, adventurer!",
            f"I am {name}",
            "How can I help you today?"
        ]
    
    def update(self, dt):
        """Update NPC"""
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        distance = (dx**2 + dy**2)**0.5
        
        if distance < 5:
            self.target_x = self.x + random.randint(-200, 200)
            self.target_y = self.y + random.randint(-200, 200)
        else:
            self.velocity_x = (dx / distance) * self.speed
            self.velocity_y = (dy / distance) * self.speed
        
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        self.rect.topleft = (self.x, self.y)
    
    def render(self, surface, camera):
        """Render NPC"""
        screen_x = self.rect.x - camera.x
        screen_y = self.rect.y - camera.y
        
        if -self.width < screen_x < surface.get_width() and \
           -self.height < screen_y < surface.get_height():
            surface.blit(self.surface, (screen_x, screen_y))
