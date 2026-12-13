import sys

import pygame
import numpy as np
import pyximport

pyximport.install()

from purplerain_obj import *


# PURPLE = 0x800080 # RGB  (128, 0, 128)
BG_COLOR = 0xafafaf

pygame.display.init()

screen = pygame.display.set_mode(size=SIZE)
pygame.display.set_caption("Purple Rain")
screen.fill(BG_COLOR)

rain = PurpleRain(screen)
pygame.display.flip()
clock = pygame.time.Clock()
frames_dir = sys.argv[1] if len(sys.argv) > 1 else None  # set = record PNGs
frame = 0
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    
    screen.fill(BG_COLOR)
    rain.fall()
    # skip the first 120 frames so the screen fills up
    if frames_dir and frame >= 120 and frame % 2 == 0:
        # convert(24) drops the alpha channel, which is 0 on a macOS window
        pygame.image.save(screen.convert(24), f"{frames_dir}/{frame:04}.png")
    frame += 1
    if frames_dir and frame == 360:
        done = True
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
