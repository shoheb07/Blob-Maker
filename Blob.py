import pygame
import math
import noise

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blob Maker")

clock = pygame.time.Clock()

# Blob settings
center_x, center_y = WIDTH // 2, HEIGHT // 2
base_radius = 100
points = 100
time_offset = 0

running = True
while running:
    screen.fill((20, 20, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    blob_points = []

    for i in range(points):
        angle = (2 * math.pi / points) * i

        # Perlin noise for smooth randomness
        noise_val = noise.pnoise1(i * 0.1 + time_offset)

        radius = base_radius + noise_val * 30

        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)

        blob_points.append((x, y))

    # Draw blob
    pygame.draw.polygon(screen, (100, 200, 255), blob_points)

    time_offset += 0.01

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
