import pygame


class Notebook:
    def __init__(self):
        self.is_open = False
        self.entries = []
        self.current_page = 0
        self.entries_per_page = 10

        # Input
        self.typing = False
        self.current_input = ""

    def toggle(self):
        """Open/close notebook"""
        self.is_open = not self.is_open
        self.typing = False
        self.current_input = ""

    def add_entry(self, text, day, time):
        """Add new notebook entry"""
        entry = {
            "text": text,
            "day": day,
            "time": time.strftime("%H:%M"),
            "timestamp": f"Day {day}, {time.strftime('%H:%M')}",
        }
        self.entries.append(entry)

    def draw(self, screen):
        """Draw notebook UI"""
        # Notebook background
        notebook_rect = pygame.Rect(200, 100, 880, 520)
        pygame.draw.rect(screen, (240, 220, 180), notebook_rect)
        pygame.draw.rect(screen, (100, 80, 60), notebook_rect, 3)

        # Title
        font_title = pygame.font.Font(None, 48)
        title = font_title.render("YOUR NOTEBOOK", True, (50, 30, 20))
        screen.blit(title, (450, 130))

        # Instructions
        font_small = pygame.font.Font(None, 24)
        instructions = font_small.render(
            "Press N to close | Press ENTER to add entry", True, (100, 80, 60)
        )
        screen.blit(instructions, (350, 180))

        # Entries
        font_entry = pygame.font.Font(None, 28)
        y_offset = 220

        start_idx = self.current_page * self.entries_per_page
        end_idx = start_idx + self.entries_per_page

        for entry in self.entries[start_idx:end_idx]:
            # Timestamp
            timestamp_text = font_small.render(entry["timestamp"], True, (150, 100, 70))
            screen.blit(timestamp_text, (220, y_offset))

            # Entry text
            entry_text = font_entry.render(entry["text"], True, (50, 30, 20))
            screen.blit(entry_text, (220, y_offset + 25))

            y_offset += 60

            if y_offset > 550:
                break

        # Input box if typing
        if self.typing:
            input_rect = pygame.Rect(220, 560, 840, 40)
            pygame.draw.rect(screen, (255, 255, 255), input_rect)
            pygame.draw.rect(screen, (100, 80, 60), input_rect, 2)

            input_text = font_entry.render(self.current_input, True, (0, 0, 0))
            screen.blit(input_text, (230, 565))
        else:
            prompt = font_small.render("Press ENTER to write...", True, (150, 100, 70))
            screen.blit(prompt, (450, 570))

        # Page indicator
        total_pages = (len(self.entries) // self.entries_per_page) + 1
        page_text = font_small.render(
            f"Page {self.current_page + 1} / {total_pages}", True, (100, 80, 60)
        )
        screen.blit(page_text, (900, 580))

    def handle_input(self, event):
        """Handle keyboard input for notebook"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if self.typing and self.current_input:
                    # Save entry (would pass game state here)
                    self.add_entry(self.current_input, 1, pygame.time.Clock())
                    self.current_input = ""
                    self.typing = False
                else:
                    self.typing = True

            elif event.key == pygame.K_BACKSPACE and self.typing:
                self.current_input = self.current_input[:-1]

            elif self.typing and len(self.current_input) < 80:
                self.current_input += event.unicode
