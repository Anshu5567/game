# main.py - Complete version

import pygame
import sys
from game_manager import GameManager

pygame.init()

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Roll Call: 12:47 AM")
        self.clock = pygame.time.Clock()
        self.running = True

        # Splash screen
        self.show_splash_screen()

        # Game Manager
        self.game_manager = GameManager(self.screen)

    def show_splash_screen(self):
        """Show intro screen"""
        self.screen.fill((10, 10, 15))

        font_title = pygame.font.Font(None, 72)
        font_subtitle = pygame.font.Font(None, 36)

        title = font_title.render("ROLL CALL", True, (255, 50, 50))
        subtitle = font_subtitle.render("12:47 AM", True, (200, 200, 200))
        prompt = font_subtitle.render("Press SPACE to begin", True, (150, 150, 150))

        self.screen.blit(title, (450, 250))
        self.screen.blit(subtitle, (540, 330))
        self.screen.blit(prompt, (430, 500))

        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        waiting = False

    def run(self):
        """Main game loop"""
        while self.running:
            # Event handling
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

                # ESC to quit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False

                self.game_manager.handle_event(event)

            # Update
            self.game_manager.update()

            # Draw
            self.screen.fill((20, 20, 30))
            self.game_manager.draw()

            # FPS counter (optional)
            fps_text = pygame.font.Font(None, 24).render(
                f"FPS: {int(self.clock.get_fps())}", True, (100, 100, 100)
            )
            self.screen.blit(fps_text, (10, 10))

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()


## 📦 COMPLETE FILE STRUCTURE

pygame.init()

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Roll Call: 12:47 AM")
        self.clock = pygame.time.Clock()
        self.running = True

        # Splash screen
        self.show_splash_screen()

        # Game Manager
        self.game_manager = GameManager(self.screen)

    def show_splash_screen(self):
        """Show intro screen"""
        self.screen.fill((10, 10, 15))

        font_title = pygame.font.Font(None, 72)
        font_subtitle = pygame.font.Font(None, 36)

        title = font_title.render("ROLL CALL", True, (255, 50, 50))
        subtitle = font_subtitle.render("12:47 AM", True, (200, 200, 200))
        prompt = font_subtitle.render("Press SPACE to begin", True, (150, 150, 150))

        self.screen.blit(title, (450, 250))
        self.screen.blit(subtitle, (540, 330))
        self.screen.blit(prompt, (430, 500))

        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        waiting = False

    def run(self):
        """Main game loop"""
        while self.running:
            # Event handling
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

                # ESC to quit
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False

                self.game_manager.handle_event(event)

            # Update
            self.game_manager.update()

            # Draw
            self.screen.fill((20, 20, 30))
            self.game_manager.draw()

            # FPS counter (optional)
            fps_text = pygame.font.Font(None, 24).render(
                f"FPS: {int(self.clock.get_fps())}", True, (100, 100, 100)
            )
            self.screen.blit(fps_text, (10, 10))

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
## 📦 COMPLETE FILE STRUCTURE
"""
RollCall_Game/
│
├── main.py                    # ✅ Main entry point
├── game_manager.py            # ✅ Core game logic
├── student.py                 # ✅ Student class
├── notebook.py                # ✅ Notebook system
├── roll_call.py               # ✅ Roll call event
├── ui.py                      # ✅ User interface
├── sound_manager.py           # ✅ Sound effects
├── investigation.py           # ✅ Clue system
├── assets_generator.py        # ✅ Generate placeholder art
│
├── assets/
│   ├── images/
│   │   ├── hostel_bg.png
│   │   └── student_sprites/
│   │       ├── arjun.png
│   │       ├── riya.png
│   │       ├── sameer.png
│   │       ├── priya.png
│   │       └── rahul.png
│   │
│   ├── sounds/
│   │   ├── bell.wav
│   │   ├── ambient.wav
│   │   └── footsteps.wav
│   │
│   └── fonts/
│       └── game_font.ttf
│
└── README.md
"""
