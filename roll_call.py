import pygame
import random


class RollCall:
    def __init__(self, students):
        self.students = students
        self.active = False
        self.phase = "CALLING"  # CALLING, DISCUSSION, VOTING, RESULT

        self.names_called = []
        self.current_name_index = 0
        self.pause_after = None  # Student who will be erased

        # Voting
        self.votes = {}
        self.voted_players = []

    def start(self):
        """Start roll call event"""
        self.active = True
        self.phase = "CALLING"
        self.names_called = []
        self.current_name_index = 0

        # Randomly select one student to be at risk
        alive_students = [s for s in self.students if not s.is_erased]
        if alive_students:
            self.pause_after = random.choice(alive_students)

        # Reset votes
        self.votes = {s.name: 0 for s in alive_students}
        self.voted_players = []

    def update(self):
        """Update roll call logic"""
        if self.phase == "CALLING":
            # Call names one by one
            if self.current_name_index < len(self.students):
                student = self.students[self.current_name_index]
                if not student.is_erased:
                    self.names_called.append(student.name)

                self.current_name_index += 1

                # Pause after target student
                if student == self.pause_after:
                    pygame.time.delay(2000)  # 2 second pause
                    self.phase = "DISCUSSION"
            else:
                self.phase = "DISCUSSION"

    def vote(self, voter_name, target_name):
        """Register a vote"""
        if voter_name not in self.voted_players:
            self.votes[target_name] += 1
            self.voted_players.append(voter_name)

    def get_vote_result(self):
        """Determine voting outcome"""
        if not self.votes:
            return None

        max_votes = max(self.votes.values())

        # Check for tie
        winners = [name for name, votes in self.votes.items() if votes == max_votes]

        if len(winners) == 1:
            return winners[0]
        else:
            return None  # Tie - no one sent

    def is_complete(self):
        """Check if roll call is finished"""
        return self.phase == "RESULT"

    def draw(self, screen):
        """Draw roll call UI"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface((1280, 720), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))

        # Title
        font_title = pygame.font.Font(None, 72)
        title = font_title.render("ROLL CALL - 12:47 AM", True, (255, 50, 50))
        screen.blit(title, (350, 50))

        # Phase-specific UI
        if self.phase == "CALLING":
            self.draw_calling_phase(screen)
        elif self.phase == "DISCUSSION":
            self.draw_discussion_phase(screen)
        elif self.phase == "VOTING":
            self.draw_voting_phase(screen)
        elif self.phase == "RESULT":
            self.draw_result_phase(screen)

    def draw_calling_phase(self, screen):
        """Draw name calling"""
        font = pygame.font.Font(None, 48)
        y = 200

        for name in self.names_called:
            text = font.render(f"{name}... present", True, (200, 200, 200))
            screen.blit(text, (500, y))
            y += 60

    def draw_discussion_phase(self, screen):
        """Draw discussion timer"""
        font = pygame.font.Font(None, 36)
        text = font.render("Something feels wrong...", True, (255, 100, 100))
        screen.blit(text, (450, 300))

        prompt = font.render("Press SPACE to begin voting", True, (200, 200, 200))
        screen.blit(prompt, (400, 400))

    def draw_voting_phase(self, screen):
        """Draw voting UI"""
        font = pygame.font.Font(None, 32)
        y = 200

        text = font.render("Who should be sent to Room 47?", True, (255, 255, 100))
        screen.blit(text, (400, 150))

        # Voting options
        index = 1
        for student in self.students:
            if not student.is_erased:
                option = font.render(
                    f"{index}. {student.name} ({self.votes[student.name]} votes)",
                    True,
                    (200, 200, 200),
                )
                screen.blit(option, (450, y))
                y += 50
                index += 1

        skip = font.render("0. Skip (No one sent)", True, (150, 150, 150))
        screen.blit(skip, (450, y))

    def draw_result_phase(self, screen):
        """Draw voting result"""
        winner = self.get_vote_result()

        font = pygame.font.Font(None, 48)
        if winner:
            text = font.render(
                f"{winner} has been sent to Room 47...", True, (255, 50, 50)
            )
        else:
            text = font.render("No consensus. Everyone stays...", True, (200, 200, 200))

        screen.blit(text, (350, 350))
