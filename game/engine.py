import pygame
import sys
from game.config import *
from game.scenes import MenuScene, GameScene
from game.input_handler import InputHandler

class GameEngine:
    """Main game engine"""
    
    def __init__(self, width, height, title):
        self.width = width
        self.height = height
        self.title = title
        
        # Create display
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        
        # Clock for FPS
        self.clock = pygame.time.Clock()
        self.running = True
        self.fps = SCREEN_FPS
        
        # Scenes
        self.current_scene = None
        self.scenes = {}
        
        # Input handler
        self.input_handler = InputHandler()
        
        # Initialize scenes
        self.init_scenes()
    
    def init_scenes(self):
        """Initialize all game scenes"""
        self.scenes['menu'] = MenuScene(self)
        self.scenes['game'] = GameScene(self)
        self.current_scene = self.scenes['menu']
    
    def change_scene(self, scene_name):
        """Change to a different scene"""
        if scene_name in self.scenes:
            self.current_scene = self.scenes[scene_name]
            self.current_scene.on_enter()
    
    def handle_events(self):
        """Handle all events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.input_handler.key_down(event.key)
                self.current_scene.handle_input(event)
            elif event.type == pygame.KEYUP:
                self.input_handler.key_up(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.input_handler.mouse_down(event.button, event.pos)
            elif event.type == pygame.MOUSEMOTION:
                self.input_handler.mouse_motion(event.pos, event.rel)
    
    def update(self, dt):
        """Update game state"""
        self.current_scene.update(dt, self.input_handler)
    
    def render(self):
        """Render frame"""
        self.screen.fill(COLOR_DARK_BG)
        self.current_scene.render(self.screen)
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(self.fps) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.render()
        
        print("Game closed.")
