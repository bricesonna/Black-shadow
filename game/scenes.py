import pygame
from game.config import *
from game.player import Player
from game.world import World
from game.ui import HUD, Button

class Scene:
    """Base scene class"""
    
    def __init__(self, engine):
        self.engine = engine
    
    def on_enter(self):
        """Called when scene is entered"""
        pass
    
    def on_exit(self):
        """Called when scene is exited"""
        pass
    
    def handle_input(self, event):
        """Handle input events"""
        pass
    
    def update(self, dt, input_handler):
        """Update scene logic"""
        pass
    
    def render(self, surface):
        """Render scene"""
        pass


class MenuScene(Scene):
    """Main menu scene"""
    
    def __init__(self, engine):
        super().__init__(engine)
        self.buttons = []
        self.create_buttons()
    
    def create_buttons(self):
        """Create menu buttons"""
        center_x = self.engine.width // 2
        center_y = self.engine.height // 2
        
        play_btn = Button(
            center_x - 100, center_y - 50, 200, 50,
            "PLAY", COLOR_GOLD, COLOR_BLACK
        )
        play_btn.on_click = lambda: self.engine.change_scene('game')
        self.buttons.append(play_btn)
        
        settings_btn = Button(
            center_x - 100, center_y + 20, 200, 50,
            "SETTINGS", COLOR_GOLD, COLOR_BLACK
        )
        self.buttons.append(settings_btn)
        
        quit_btn = Button(
            center_x - 100, center_y + 90, 200, 50,
            "QUIT", COLOR_GOLD, COLOR_BLACK
        )
        quit_btn.on_click = lambda: setattr(self.engine, 'running', False)
        self.buttons.append(quit_btn)
    
    def handle_input(self, event):
        """Handle menu input"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            for button in self.buttons:
                button.check_click(event.pos)
    
    def render(self, surface):
        """Render menu"""
        font = pygame.font.Font(None, 72)
        title = font.render("BLACK SHADOW", True, COLOR_GOLD)
        title_rect = title.get_rect(center=(self.engine.width // 2, 100))
        surface.blit(title, title_rect)
        
        font_sub = pygame.font.Font(None, 32)
        subtitle = font_sub.render("MMORPG", True, COLOR_GOLD)
        subtitle_rect = subtitle.get_rect(center=(self.engine.width // 2, 170))
        surface.blit(subtitle, subtitle_rect)
        
        for button in self.buttons:
            button.render(surface)


class GameScene(Scene):
    """Main gameplay scene"""
    
    def __init__(self, engine):
        super().__init__(engine)
        self.world = None
        self.player = None
        self.hud = None
        self.paused = False
    
    def on_enter(self):
        """Initialize game when scene enters"""
        self.world = World(self.engine.width, self.engine.height)
        self.player = Player(100, 100)
        self.hud = HUD(self.player)
    
    def handle_input(self, event):
        """Handle game input"""
        if event.key == pygame.K_ESCAPE:
            self.paused = not self.paused
        elif event.key == pygame.K_i:
            print("Inventory opened")
        elif event.key == pygame.K_q:
            print("Quest log opened")
    
    def update(self, dt, input_handler):
        """Update game logic"""
        if not self.paused:
            self.player.update(dt, input_handler)
            self.world.update(dt)
            self.world.camera.follow(self.player.x, self.player.y)
    
    def render(self, surface):
        """Render game"""
        self.world.render(surface)
        self.player.render(surface, self.world.camera)
        self.hud.render(surface)
        
        if self.paused:
            self.render_pause_menu(surface)
    
    def render_pause_menu(self, surface):
        """Render pause menu overlay"""
        overlay = pygame.Surface((self.engine.width, self.engine.height))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        surface.blit(overlay, (0, 0))
        
        font = pygame.font.Font(None, 72)
        pause_text = font.render("PAUSED", True, COLOR_GOLD)
        text_rect = pause_text.get_rect(center=(self.engine.width // 2, self.engine.height // 2))
        surface.blit(pause_text, text_rect)
        
        font_small = pygame.font.Font(None, 32)
        instr = font_small.render("Press ESC to resume", True, COLOR_WHITE)
        instr_rect = instr.get_rect(center=(self.engine.width // 2, self.engine.height // 2 + 80))
        surface.blit(instr, instr_rect)
