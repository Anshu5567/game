import pygame
import random


class Student:
    def __init__(self, data):
        self.name = data["name"]
        self.role = data["role"]  # STUDENT, CURSED, FORGOTTEN
        self.personality = data["personality"]
        self.pos = data["pos"]

        # State
        self.is_erased = False
        self.is_suspicious = False
        self.trust_level = 50  # 0-100

        # Behavior
        self.schedule = self.create_schedule()
        self.dialogue_tree = self.create_dialogue()

        # Visual
        self.color = self.get_color()
        self.opacity = 255

    def get_color(self):
        """Get student color based on role"""
        colors = {
            "STUDENT": (100, 255, 100),
            "CURSED": (255, 100, 100),
            "FORGOTTEN": (150, 150, 150),
        }
        return colors.get(self.role, (200, 200, 200))

    def create_schedule(self):
        """Create daily schedule"""
        return {
            6: "wake_up",
            7: "breakfast",
            9: "class",
            13: "lunch",
            15: "study",
            19: "dinner",
            22: "free_time",
            23: "sleep",
        }

    def create_dialogue(self):
        """Create dialogue options"""
        dialogues = {
            "Arjun": {
                "DAY": [
                    "Hey! Did you sleep well? I had the weirdest dream...",
                    "Something feels off today. Can't put my finger on it.",
                    "Have you noticed the notice board? It keeps changing.",
                ],
                "NIGHT": [
                    "Why are you still awake? You should be in bed.",
                    "I heard footsteps upstairs. Room 47 area...",
                    "Don't trust everyone here. That's all I'll say.",
                ],
                "DISCUSSION": [
                    "We need to figure out who's behind this!",
                    "I was in my room all night, I swear!",
                ],
            },
            "Riya": {
                "DAY": [
                    "I've been keeping notes. Something's wrong with the attendance.",
                    "My textbook... it had different names in it yesterday.",
                    "Do you remember someone named... never mind.",
                ],
                "NIGHT": [
                    "I'm studying. What else would I be doing?",
                    "The library records don't match my memory.",
                ],
            },
            "Sameer": {
                "DAY": [
                    "What? I wasn't doing anything suspicious!",
                    "Why does everyone keep staring at me?",
                    "Fine, I was near Room 47. So what?",
                ],
                "NIGHT": [
                    "Can't sleep. This place gives me the creeps at night.",
                    "I saw someone go into the basement. Wasn't me though.",
                ],
            },
        }

        return dialogues.get(self.name, {"DAY": ["..."], "NIGHT": ["..."]})

    def get_dialogue(self, state, day):
        """Get appropriate dialogue"""
        options = self.dialogue_tree.get(state, ["..."])

        # Add personality-based modifications
        dialogue = random.choice(options)

        # If erasing, dialogue becomes strange
        if self.opacity < 200:
            dialogue = "..." + dialogue[:10] + "..."

        return dialogue

    def update(self, current_time, game_state):
        """Update student behavior"""
        hour = current_time.hour

        # Update position based on schedule
        if game_state == "DAY":
            activity = self.schedule.get(hour, "free_time")
            self.move_based_on_activity(activity)

        # Cursed behavior
        if self.role == "CURSED" and game_state == "NIGHT":
            self.suspicious_behavior()

        # Forgotten slowly fades
        if self.role == "FORGOTTEN":
            self.opacity = max(100, self.opacity - 0.1)

    def move_based_on_activity(self, activity):
        """Move to appropriate location"""
        # Simple random movement for now
        if random.random() < 0.01:  # 1% chance to move each frame
            self.pos[0] += random.randint(-50, 50)
            self.pos[1] += random.randint(-50, 50)

            # Keep in bounds
            self.pos[0] = max(100, min(self.pos[0], 1180))
            self.pos[1] = max(100, min(self.pos[1], 620))

    def suspicious_behavior(self):
        """Special behavior for cursed student"""
        # Move towards restricted areas
        # Manipulate evidence
        pass

    def teleport_to_roll_call(self):
        """Move to common room for roll call"""
        # Arrange in circle
        index = 0  # Would calculate based on student list
        angle = (index * 360 / 5) * (3.14159 / 180)

        self.pos[0] = 640 + int(200 * pygame.math.Vector2(1, 0).rotate(angle).x)
        self.pos[1] = 360 + int(200 * pygame.math.Vector2(1, 0).rotate(angle).y)

    def erase(self):
        """Mark student as erased"""
        self.is_erased = True
        self.opacity = 0

    def apply_erasure(self):
        """Apply reality changes after erasure"""
        # Photos change
        # Dialogue references removed
        # Bed disappears
        pass

    def draw(self, screen):
        """Draw student"""
        if self.is_erased:
            return

        # Draw as circle (replace with sprites later)
        color_with_alpha = (*self.color, self.opacity)

        # Create surface for transparency
        surface = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.circle(surface, color_with_alpha, (25, 25), 25)
        screen.blit(surface, (self.pos[0] - 25, self.pos[1] - 25))

        # Draw name
        font = pygame.font.Font(None, 20)
        text = font.render(self.name, True, (255, 255, 255))
        screen.blit(text, (self.pos[0] - 30, self.pos[1] - 45))

        # Draw role indicator (DEBUG - remove later)
        if self.role == "CURSED":
            pygame.draw.circle(screen, (255, 0, 0), self.pos, 30, 2)
        elif self.role == "FORGOTTEN":
            pygame.draw.circle(screen, (150, 150, 150), self.pos, 30, 2)
