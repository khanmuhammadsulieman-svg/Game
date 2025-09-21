import pygame import random import sys

Initialize pygame

pygame.init()

Screen setup

WIDTH, HEIGHT = 800, 600 screen = pygame.display.set_mode((WIDTH, HEIGHT)) pygame.display.set_caption("Sulieman Cricket")

Colors

WHITE = (255, 255, 255) BLACK = (0, 0, 0) GREEN = (50, 205, 50) RED = (220, 20, 60) YELLOW = (255, 215, 0) BLUE = (65, 105, 225)

Fonts

font = pygame.font.SysFont("comicsansms", 32)

Background (crowd simulation)

crowd = [] for i in range(200): x = random.randint(0, WIDTH) y = random.randint(0, 150) color = random.choice([RED, BLUE, YELLOW, WHITE]) crowd.append((x, y, color))

Game variables

score = 0 message = "Click an option!"

Button setup

buttons = { "6": pygame.Rect(100, 500, 150, 60), "4": pygame.Rect(325, 500, 150, 60), "Runs": pygame.Rect(550, 500, 150, 60) }

Function to draw crowd

def draw_crowd(): for x, y, color in crowd: pygame.draw.circle(screen, color, (x, y), 5)

Game loop

running = True while running: screen.fill(GREEN)

# Draw crowd
draw_crowd()

# Display title
title = font.render("Sulieman Cricket", True, BLACK)
screen.blit(title, (WIDTH//2 - title.get_width()//2, 20))

# Display score
score_text = font.render(f"Score: {score}", True, BLACK)
screen.blit(score_text, (20, 200))

# Display message
msg_text = font.render(message, True, BLACK)
screen.blit(msg_text, (20, 250))

# Draw buttons
for label, rect in buttons.items():
    pygame.draw.rect(screen, YELLOW, rect, border_radius=10)
    text = font.render(label, True, BLACK)
    screen.blit(text, (rect.x + 40, rect.y + 10))

# Event handling
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        running = False
    if event.type == pygame.MOUSEBUTTONDOWN:
        for label, rect in buttons.items():
            if rect.collidepoint(event.pos):
                if label == "6":
                    if random.random() > 0.3:  # 70% chance six
                        score += 6
                        message = "SIX! Crowd goes wild!"
                    else:
                        message = "Oh no! Caught on the boundary!"
                elif label == "4":
                    if random.random() > 0.3:
                        score += 4
                        message = "FOUR! Nice timing."
                    else:
                        message = "Stopped near boundary. No run!"
                elif label == "Runs":
                    runs = random.choice([1,2,3])
                    if random.random() > 0.2:
                        score += runs
                        message = f"{runs} run(s) taken cleverly."
                    else:
                        message = "Run out! Bad call!"

pygame.display.flip()

pygame.quit() sys.exit()

