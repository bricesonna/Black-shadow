import pygame
import sys
import os
from game.engine import GameEngine
from game.config import SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TITLE

def main():
    """Main entry point for Black Shadow MMORPG"""
    # Initialize Pygame
    pygame.init()
    
    # Create game engine
    engine = GameEngine(SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TITLE)
    
    # Run the game
    engine.run()
    
    # Cleanup
    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()
