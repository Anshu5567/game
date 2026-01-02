import pygame


class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font_small = pygame.font.Font(None, 24)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_large = pygame.font.Font(None, 48)

        # Dialogue box
        self.dialogue_active = False
        self.dialogue_speaker = ""
        self.dialogue_text = ""

    def draw(self, game_manager):
        """Draw all UI elements"""
        self.draw_time(game_manager)
        self.draw_day_counter(game_manager)
        self.draw_controls()
        self.draw_student_list(game_manager)

        if self.dialogue_active:
            self.draw_dialogue()

    def draw_time(self, game_manager):
        """Draw current time"""
        time_str = game_manager.current_time.strftime("%H:%M")
        color = (255, 255, 100) if game_manager.state == "NIGHT" else (200, 200, 200)

        text = self.font_medium.render(f"Time: {time_str}", True, color)
        self.screen.blit(text, (20, 660))

    def draw_day_counter(self, game_manager):
        """Draw day number"""
        text = self.font_medium.render(
            f"Day {game_manager.day_number}", True, (200, 200, 200)
        )
        self.screen.blit(text, (20, 620))

    def draw_controls(self):
        """Draw control hints"""
        controls = ["WASD/Arrows: Move", "E: Interact", "N: Notebook", "M: Map"]

        y = 80
        for control in controls:
            text = self.font_small.render(control, True, (150, 150, 150))
            self.screen.blit(text, (1050, y))
            y += 25

    def draw_student_list(self, game_manager):
        """Draw list of alive students"""
        text = self.font_medium.render("Students:", True, (200, 200, 200))
        self.screen.blit(text, (1050, 250))

        y = 290
        for student in game_manager.students:
            if not student.is_erased:
                color = (100, 255, 100)
            else:
                color = (100, 100, 100)

            name_text = self.font_small.render(
                student.name if not student.is_erased else "???", True, color
            )
            self.screen.blit(name_text, (1070, y))
            y += 30

    def show_dialogue(self, speaker, text):
        """Show dialogue box"""
        self.dialogue_active = True
        self.dialogue_speaker = speaker
        self.dialogue_text = text

    def draw_dialogue(self):
        """Draw dialogue box"""
        # Background box
        dialogue_rect = pygame.Rect(150, 500, 980, 150)
        pygame.draw.rect(self.screen, (30, 30, 40), dialogue_rect)
        pygame.draw.rect(self.screen, (100, 100, 120), dialogue_rect, 3)

        # Speaker name
        speaker_text = self.font_medium.render(
            self.dialogue_speaker, True, (255, 255, 100)
        )
        self.screen.blit(speaker_text, (170, 515))

        # Dialogue text (word wrap)
        words = self.dialogue_text.split(" ")
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + word + " "
            if self.font_small.size(test_line)[0] < 920:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word + " "
        lines.append(current_line)

        y = 555
        for line in lines[:3]:  # Max 3 lines
            line_text = self.font_small.render(line, True, (220, 220, 220))
            self.screen.blit(line_text, (170, y))
            y += 30

        # Continue prompt
        prompt = self.font_small.render(
            "Press SPACE to continue", True, (150, 150, 150)
        )
        self.screen.blit(prompt, (850, 615))

    def handle_event(self, event, game_manager):
        """Handle UI-related events"""
        if event.type == pygame.KEYDOWN:
            # Close dialogue
            if event.key == pygame.K_SPACE and self.dialogue_active:
                self.dialogue_active = False

            # Notebook input
            if game_manager.notebook.is_open:
                game_manager.notebook.handle_input(event)

            # Roll call voting
            if game_manager.state == "VOTING":
                if event.key == pygame.K_1:
                    game_manager.roll_call.vote("PLAYER", game_manager.students[0].name)
                elif event.key == pygame.K_2:
                    game_manager.roll_call.vote("PLAYER", game_manager.students[1].name)
                # Add more number keys for other students
