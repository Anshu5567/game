import pygame
from datetime import datetime, timedelta
from student import Student
from roll_call import RollCall
from ui import UI


class Notebook:
    """Simple notebook class for tracking game notes"""

    def __init__(self):
        self.is_open = False
        self.notes = []

    def toggle(self):
        self.is_open = not self.is_open

    def add_note(self, note):
        self.notes.append(note)

    def draw(self, screen):
        pass


class GameManager:
    def __init__(self, screen):
        self.screen = screen
        self.state = "DAY"  # DAY, NIGHT, ROLL_CALL, DISCUSSION, VOTING

        # Time system
        self.current_time = datetime.strptime("06:00", "%H:%M")
        self.time_speed = 60  # 1 minute passes every second
        self.day_number = 1

        # Students
        self.students = self.create_students()
        self.erased_students = []

        # Player
        self.player_pos = [640, 360]
        self.player_speed = 5

        # Systems
        self.notebook = Notebook()
        self.roll_call = RollCall(self.students)
        self.ui = UI(screen)

        # Current room
        self.current_room = "YOUR_ROOM"
        self.rooms = self.create_rooms()

        # Interaction
        self.nearby_student = None
        self.can_interact = False

    def create_students(self):
        """Create all students with roles"""
        students_data = [
            {
                "name": "Arjun",
                "role": "STUDENT",
                "personality": "joker",
                "pos": [300, 200],
            },
            {
                "name": "Riya",
                "role": "STUDENT",
                "personality": "studious",
                "pos": [500, 200],
            },
            {
                "name": "Sameer",
                "role": "CURSED",
                "personality": "suspicious",
                "pos": [700, 200],
            },
            {
                "name": "Priya",
                "role": "STUDENT",
                "personality": "quiet",
                "pos": [400, 400],
            },
            {
                "name": "Rahul",
                "role": "FORGOTTEN",
                "personality": "anxious",
                "pos": [600, 400],
            },
        ]

        return [Student(data) for data in students_data]

    def create_rooms(self):
        """Define all rooms in hostel"""
        return {
            "YOUR_ROOM": {
                "name": "Your Room (Room 12)",
                "connections": ["HALLWAY"],
                "objects": ["bed", "desk", "notebook"],
                "dark": False,
            },
            "HALLWAY": {
                "name": "First Floor Hallway",
                "connections": ["YOUR_ROOM", "BATHROOM", "COMMON_ROOM", "STAIRS"],
                "objects": ["notice_board"],
                "dark": False,
            },
            "COMMON_ROOM": {
                "name": "Common Room",
                "connections": ["HALLWAY"],
                "objects": ["tables", "chairs"],
                "dark": False,
            },
            "BATHROOM": {
                "name": "Bathroom",
                "connections": ["HALLWAY"],
                "objects": ["mirrors", "sinks"],
                "dark": True,
            },
            "ROOM_47": {
                "name": "Room 47 (Locked)",
                "connections": ["STAIRS"],
                "objects": ["old_records", "strange_marks"],
                "dark": True,
                "locked": True,
            },
        }

    def update(self):
        """Update game state every frame"""

        # Update time
        self.update_time()

        # Check for state transitions
        self.check_state_changes()

        # Update based on current state
        if self.state == "DAY":
            self.update_day()
        elif self.state == "NIGHT":
            self.update_night()
        elif self.state == "ROLL_CALL":
            self.update_roll_call()
        elif self.state == "DISCUSSION":
            self.update_discussion()
        elif self.state == "VOTING":
            self.update_voting()

        # Update students
        for student in self.students:
            if not student.is_erased:
                student.update(self.current_time, self.state)

        # Check for nearby students
        self.check_nearby_students()

    def update_time(self):
        """Progress game time"""
        self.current_time += timedelta(minutes=1 * self.time_speed / 60)

        # Reset day at 6 AM
        if self.current_time.hour == 6 and self.current_time.minute == 0:
            self.day_number += 1
            self.apply_reality_changes()

    def check_state_changes(self):
        """Check if game state should change"""
        hour = self.current_time.hour
        minute = self.current_time.minute

        # Day phase: 6 AM to 11 PM
        if 6 <= hour < 23:
            if self.state != "DAY":
                self.state = "DAY"

        # Night phase: 11 PM to 12:47 AM
        elif (23 <= hour or hour < 1) and not (hour == 0 and minute == 47):
            if self.state not in ["NIGHT", "ROLL_CALL", "DISCUSSION", "VOTING"]:
                self.state = "NIGHT"

        # Roll call time
        if hour == 0 and minute == 47 and self.state != "ROLL_CALL":
            self.trigger_roll_call()

    def trigger_roll_call(self):
        """Start roll call event"""
        self.state = "ROLL_CALL"
        self.roll_call.start()

        # Teleport all students to common room
        for student in self.students:
            if not student.is_erased:
                student.teleport_to_roll_call()

        # Play bell sound
        # pygame.mixer.Sound('assets/sounds/bell.wav').play()

    def update_day(self):
        """Update during day phase"""
        # Handle player movement
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.player_pos[1] -= self.player_speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.player_pos[1] += self.player_speed
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.player_pos[0] -= self.player_speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.player_pos[0] += self.player_speed

        # Keep player in bounds
        self.player_pos[0] = max(50, min(self.player_pos[0], 1230))
        self.player_pos[1] = max(50, min(self.player_pos[1], 670))

    def update_night(self):
        """Update during night phase"""
        # Similar to day but with restrictions
        # Some rooms become locked
        # Lights flicker
        # Students act strange
        self.update_day()  # For now, same movement

    def update_roll_call(self):
        """Update during roll call"""
        if self.roll_call.is_complete():
            self.state = "DISCUSSION"

    def update_discussion(self):
        """Discussion phase before voting"""
        # Timer for discussion (would add UI countdown)
        pass

    def update_voting(self):
        """Voting phase"""
        # Handle voting mechanics
        pass

    def check_nearby_students(self):
        """Check if player is near any student for interaction"""
        self.nearby_student = None
        self.can_interact = False

        player_rect = pygame.Rect(
            self.player_pos[0] - 25, self.player_pos[1] - 25, 50, 50
        )

        for student in self.students:
            if student.is_erased:
                continue

            student_rect = pygame.Rect(student.pos[0] - 25, student.pos[1] - 25, 50, 50)

            if player_rect.colliderect(student_rect):
                self.nearby_student = student
                self.can_interact = True
                break

    def apply_reality_changes(self):
        """Apply reality changes after someone is erased"""
        for student in self.erased_students:
            # Remove from photos
            # Change dialogue
            # Update records
            student.apply_erasure()

    def handle_event(self, event):
        """Handle input events"""
        if event.type == pygame.KEYDOWN:
            # Open notebook
            if event.key == pygame.K_n:
                self.notebook.toggle()

            # Interact with nearby student
            if event.key == pygame.K_e and self.can_interact:
                self.talk_to_student(self.nearby_student)

            # Open map
            if event.key == pygame.K_m:
                self.show_map()

        # Pass events to UI
        self.ui.handle_event(event, self)

    def talk_to_student(self, student):
        """Start dialogue with student"""
        dialogue = student.get_dialogue(self.state, self.day_number)
        self.ui.show_dialogue(student.name, dialogue)

    def draw(self):
        """Draw everything"""
        # Draw room background
        self.draw_room()

        # Draw students
        for student in self.students:
            if not student.is_erased:
                student.draw(self.screen)

        # Draw player
        pygame.draw.circle(
            self.screen,
            (100, 150, 255),  # Blue for player
            self.player_pos,
            25,
        )

        # Draw UI
        self.ui.draw(self)

        # Draw notebook if open
        if self.notebook.is_open:
            self.notebook.draw(self.screen)

        # Draw interaction prompt
        if self.can_interact:
            self.draw_interaction_prompt()

    def draw_room(self):
        """Draw current room"""
        room = self.rooms[self.current_room]

        # Room background
        color = (30, 30, 40) if not room.get("dark") else (15, 15, 20)
        pygame.draw.rect(self.screen, color, (0, 0, 1280, 720))

        # Room name
        font = pygame.font.Font(None, 36)
        text = font.render(room["name"], True, (200, 200, 200))
        self.screen.blit(text, (20, 20))

    def draw_interaction_prompt(self):
        """Show 'Press E to talk' prompt"""
        font = pygame.font.Font(None, 24)
        text = font.render(
            f"Press E to talk to {self.nearby_student.name}", True, (255, 255, 100)
        )
        self.screen.blit(text, (self.player_pos[0] - 100, self.player_pos[1] - 60))
