import pygame
from game.config import *

class HUD:
    """Heads-up display showing player stats"""
    
    def __init__(self, player):
        self.player = player
        self.font = pygame.font.Font(None, HUD_FONT_SIZE)
    
    def render(self, surface):
        """Render HUD"""
        self.render_bar(
            surface,
            UI_PADDING, UI_PADDING,
            "HP",
            self.player.stats['health'],
            self.player.stats['max_health'],
            COLOR_RED
        )
        
        self.render_bar(
            surface,
            UI_PADDING, UI_PADDING + 50,
            "MP",
            self.player.stats['mana'],
            self.player.stats['max_mana'],
            COLOR_BLUE
        )
        
        level_text = self.font.render(
            f"Level: {self.player.stats['level']}",
            True,
            COLOR_GOLD
        )
        surface.blit(level_text, (UI_PADDING, UI_PADDING + 100))
        
        self.render_bar(
            surface,
            UI_PADDING, UI_PADDING + 150,
            "EXP",
            self.player.stats['experience'],
            self.player.stats['experience_for_level'],
            (255, 165, 0)
        )
        
        font_small = pygame.font.Font(None, 20)
        controls = [
            "WASD - Move",
            "E - Interact",
            "I - Inventory",
            "Q - Quests",
            "ESC - Pause"
        ]
        
        for i, control in enumerate(controls):
            text = font_small.render(control, True, COLOR_WHITE)
            surface.blit(text, (surface.get_width() - 200, UI_PADDING + i * 25))
    
    def render_bar(self, surface, x, y, label, current, maximum, color):
        """Render a stat bar"""
        bar_width = 200
        bar_height = 30
        
        pygame.draw.rect(surface, COLOR_GRID, (x, y, bar_width, bar_height))
        
        fill_width = int((current / maximum) * bar_width)
        pygame.draw.rect(surface, color, (x, y, fill_width, bar_height))
        
        pygame.draw.rect(surface, COLOR_GOLD, (x, y, bar_width, bar_height), 2)
        
        text = self.font.render(f"{label}: {int(current)}/{int(maximum)}", True, COLOR_GOLD)
        text_rect = text.get_rect(center=(x + bar_width // 2, y + bar_height // 2))
        surface.blit(text, text_rect)


class Button:
    """UI Button"""
    
    def __init__(self, x, y, width, height, text, color, text_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hovered = False
        self.on_click = None
        self.font = pygame.font.Font(None, 32)
    
    def check_click(self, pos):
        """Check if button was clicked"""
        if self.rect.collidepoint(pos):
            if self.on_click:
                self.on_click()
    
    def render(self, surface):
        """Render button"""
        mouse_pos = pygame.mouse.get_pos()
        self.hovered = self.rect.collidepoint(mouse_pos)
        
        color = self.color if not self.hovered else tuple(min(c + 50, 255) for c in self.color)
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, COLOR_WHITE, self.rect, 2)
        
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
