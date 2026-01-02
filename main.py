import pygame
import sys
from game_manager import GameManager

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Roll Call: 12:47 AM")
        self.clock = pygame.time.Clock()
        self.running = True

        # Game Manager handles all game logic
        self.game_manager = GameManager(self.screen)

    def run(self):
        """Main game loop"""
        while self.running:
            # Event handling
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

                # Pass events to game manager
                self.game_manager.handle_event(event)

            # Update game state
            self.game_manager.update()

            # Draw everything
            self.screen.fill((20, 20, 30))  # Dark background
            self.game_manager.draw()

            # Update display
            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
