# Add to game_manager.py

import pygame
import random
from datetime import timedelta


class GameManager:
    def __init__(self, screen):
        # ... existing code ...
        self.glitch_timer = 0
        self.glitch_active = False
        self.glitch_data = {}  # Store glitch effect data for restoration

    def update(self):
        # ... existing code ...

        # Random reality glitches
        if random.random() < 0.001:  # 0.1% chance per frame
            self.trigger_glitch()

        if self.glitch_active:
            self.glitch_timer -= 1
            if self.glitch_timer <= 0:
                self.glitch_active = False
                self.restore_glitch()
                self.glitch_active = False

    def trigger_glitch(self):
        """Trigger a reality glitch"""
        self.glitch_active = True
        self.glitch_timer = 60  # 1 second

        glitch_types = ["name_scramble", "position_shift", "color_invert", "time_skip"]
        glitch = random.choice(glitch_types)

        if glitch == "name_scramble":
            # Temporarily scramble a student's name
            student = random.choice(self.students)
            self.glitch_data["student"] = student
            self.glitch_data["original_name"] = student.name
            student.name = "".join(random.sample(student.name, len(student.name)))
            student.name = "".join(random.sample(student.name, len(student.name)))
            # Reset after glitch_timer

        elif glitch == "position_shift":
            # Students teleport briefly
            for student in self.students:
                if not student.is_erased:
                    student.pos[0] += random.randint(-100, 100)
                    student.pos[1] += random.randint(-100, 100)

        elif glitch == "color_invert":
            # Screen color inversion
            pass  # Implement with shader or color manipulation

        elif glitch == "time_skip":
            # Time jumps forward
            self.current_time += timedelta(minutes=random.randint(5, 30))

    def draw(self):
        # ... existing code ...

        # Apply glitch effects
        if self.glitch_active:
            self.draw_glitch_effect()

    def restore_glitch(self):
        """Restore state after glitch effect ends"""
        if "original_name" in self.glitch_data:
            self.glitch_data["student"].name = self.glitch_data["original_name"]
            self.glitch_data.clear()

    def draw_glitch_effect(self):
        """Draw glitch visual effect"""
        # Static overlay
        for _ in range(100):
            x = random.randint(0, 1280)
            y = random.randint(0, 720)
            color = random.choice([(255, 0, 0), (0, 255, 0), (0, 0, 255)])
            pygame.draw.circle(self.screen, color, (x, y), 2)

        # Scanlines
        for y in range(0, 720, 4):
            pygame.draw.line(self.screen, (50, 50, 50), (0, y), (1280, y), 1)
        for y in range(0, 720, 4):
            pygame.draw.line(self.screen, (50, 50, 50), (0, y), (1280, y), 1)
