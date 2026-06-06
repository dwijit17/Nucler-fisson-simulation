import pygame
import sys
import numpy as np
from atom import *
# 1. Initialize Pygame
pygame.init()

# 2. Set up the display window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
proton = Proton()
neutron = Neutron()
electron = Electron()
orbital = Orbital()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My First Pygame!")

# Set up a clock to control the frame rate (FPS)
clock = pygame.time.Clock()
theta = 0
rate = (np.pi)/18
# 3. The Game Loop
running = True
while running:
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Clicking the 'X' button
            running = False

    # --- Game Logic ---
    # (This is where you'll update positions, check collisions, etc.)
    x = 100*np.sin(theta)
    y = 100*np.cos(theta)
    theta+=rate

    # --- Drawing / Rendering ---
    screen.fill((50, 50, 50))  # Fill the background with a dark gray (RGB)
    pygame.draw.circle(screen,proton.color,(SCREEN_WIDTH//2,SCREEN_HEIGHT//2),proton.radius)
    pygame.draw.circle(screen,neutron.color,(SCREEN_WIDTH//2+(2*proton.radius),SCREEN_HEIGHT//2),neutron.radius)
    # pygame.draw.circle(screen,electron.color,(SCREEN_WIDTH//2+orbital.radius,SCREEN_HEIGHT//2),electron.radius)
    pygame.draw.circle(screen,electron.color,(SCREEN_WIDTH//2+x,SCREEN_HEIGHT//2+y),electron.radius)
    pygame.draw.circle(screen,orbital.color,(SCREEN_WIDTH//2,SCREEN_HEIGHT//2),orbital.radius,1)
    # Tell Pygame to actually show everything we just drew
    pygame.display.flip()

    # Limit the game to 60 frames per second
    clock.tick(60)

# Clean up and close
pygame.quit()
sys.exit()