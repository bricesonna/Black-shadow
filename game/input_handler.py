import pygame

class InputHandler:
    """Handles all input from keyboard and mouse"""
    
    def __init__(self):
        self.keys_pressed = set()
        self.mouse_pos = (0, 0)
        self.mouse_buttons = set()
    
    def key_down(self, key):
        """Handle key press"""
        self.keys_pressed.add(key)
    
    def key_up(self, key):
        """Handle key release"""
        self.keys_pressed.discard(key)
    
    def is_key_pressed(self, key):
        """Check if key is currently pressed"""
        return key in self.keys_pressed
    
    def mouse_down(self, button, pos):
        """Handle mouse button press"""
        self.mouse_buttons.add(button)
    
    def mouse_motion(self, pos, rel):
        """Handle mouse movement"""
        self.mouse_pos = pos
    
    def is_mouse_button_pressed(self, button):
        """Check if mouse button is pressed"""
        return button in self.mouse_buttons
    
    def get_movement_vector(self):
        """Get movement input as vector (x, y)"""
        x = 0
        y = 0
        
        if self.is_key_pressed(pygame.K_w) or self.is_key_pressed(pygame.K_UP):
            y -= 1
        if self.is_key_pressed(pygame.K_s) or self.is_key_pressed(pygame.K_DOWN):
            y += 1
        if self.is_key_pressed(pygame.K_a) or self.is_key_pressed(pygame.K_LEFT):
            x -= 1
        if self.is_key_pressed(pygame.K_d) or self.is_key_pressed(pygame.K_RIGHT):
            x += 1
        
        return (x, y)
