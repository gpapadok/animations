import numpy as np
import pygame

DT = .15
SPAWN_RATE = 1.6  # average number of new drops per frame
SIZE = (1024 * 2 // 3, 640 * 2 // 3)

class PurpleDrop(object):
    purple = 0x800080
    min_length = 10
    max_length = 30
    min_speed = 4
    max_speed = 10

    def __init__(self, rng):
        self.xpos = rng.uniform(0, SIZE[0])
        self.len = rng.uniform(self.min_length, self.max_length)
        self.ypos = -self.len
        self.thick = int(
            (self.len - self.min_length) * 4 / (self.max_length - self.min_length) + 1
        )
        self.gravity = \
            (self.len - self.min_length) * 15 / (self.max_length + 10) + 1
        # longer (closer) drops start faster
        self.speed = self.min_speed + (
            (self.len - self.min_length) / (self.max_length - self.min_length)
            * (self.max_speed - self.min_speed)
        )

    def render(self, screen):
        pygame.draw.line(
            screen,
            self.purple,
            [self.xpos, self.ypos],
            [self.xpos, self.ypos+self.len],
            self.thick
        )
        return self

    def fall(self, screen):
        self.speed += self.gravity * DT ** 2
        self.ypos += self.speed
        self.render(screen)

class PurpleRain(object):
    def __init__(self, screen):
        self.display = screen
        self.rng = np.random.default_rng()
        self.drops = [PurpleDrop(self.rng).render(self.display)]

    def fall(self):
        for i in range(len(self.drops))[::-1]:
            self.drops[i].fall(self.display)
            if self.drops[i].ypos > SIZE[1]:
                del self.drops[i]
        for _ in range(self.rng.poisson(SPAWN_RATE)):
            self.drops.append(PurpleDrop(self.rng).render(self.display))
