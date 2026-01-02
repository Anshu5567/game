# assets_generator.py - Run this to create basic graphics

import pygame

pygame.init()


def create_hostel_bg():
    """Create simple hostel background"""
    surface = pygame.Surface((1280, 720))

    # Floor
    surface.fill((40, 35, 30))

    # Walls
    pygame.draw.rect(surface, (60, 55, 50), (0, 0, 1280, 100))
    pygame.draw.rect(surface, (60, 55, 50), (0, 0, 100, 720))
    pygame.draw.rect(surface, (60, 55, 50), (1180, 0, 100, 720))

    # Beds
    for i in range(3):
        pygame.draw.rect(surface, (80, 60, 40), (200 + i * 300, 200, 150, 200))

    pygame.image.save(surface, "assets/images/hostel_bg.png")
    print("Created hostel_bg.png")


def create_student_sprites():
    """Create simple student sprites"""
    colors = {
        "arjun": (100, 255, 100),
        "riya": (255, 100, 255),
        "sameer": (255, 100, 100),
        "priya": (100, 200, 255),
        "rahul": (255, 255, 100),
    }

    for name, color in colors.items():
        surface = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.circle(surface, color, (25, 25), 25)
        pygame.draw.circle(surface, (0, 0, 0), (25, 25), 25, 2)

        pygame.image.save(surface, f"assets/images/student_sprites/{name}.png")

    print("Created student sprites")


if __name__ == "__main__":
    import os

    os.makedirs("assets/images/student_sprites", exist_ok=True)
    os.makedirs("assets/sounds", exist_ok=True)

    create_hostel_bg()
    create_student_sprites()
    print("Assets created!")
