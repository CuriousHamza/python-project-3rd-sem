# Flappy Bird type game using pygame
# Python Mini Project (2nd Year)

import pygame
import random
import sys

pygame.init()

W = 400
H = 600
win = pygame.display.set_mode((W, H))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

gravity = 0.5
flap_power = -8
pipe_gap = 150
pipe_width = 70
ground_h = 80

sky = (135, 206, 235)
green = (0, 180, 0)
brown = (210, 170, 100)
yellow = (255, 220, 0)
black = (0, 0, 0)


class Bird:
    def __init__(self):
        self.x = 100
        self.y = H // 2
        self.vel = 0
        self.r = 16

    def update(self):
        self.vel += gravity
        self.y += self.vel

    def jump(self):
        self.vel = flap_power

    def get_rect(self):
        return pygame.Rect(self.x - self.r, self.y - self.r, self.r*2, self.r*2)

    def draw(self):
        pygame.draw.circle(win, yellow, (int(self.x), int(self.y)), self.r)
        pygame.draw.circle(win, black, (int(self.x + 6), int(self.y - 6)), 3)


class Pipe:
    def __init__(self, x):
        self.x = x
        self.gapy = random.randint(120, H - 200)
        self.speed = 3
        self.passed = False

    def update(self):
        self.x -= self.speed

    def draw(self):
        pygame.draw.rect(win, green, (self.x, 0, pipe_width, self.gapy - pipe_gap // 2))
        pygame.draw.rect(win, green, (self.x, self.gapy + pipe_gap // 2,
                                      pipe_width, H - (self.gapy + pipe_gap // 2) - ground_h))

    def collide(self, rect):
        top = pygame.Rect(self.x, 0, pipe_width, self.gapy - pipe_gap // 2)
        bot = pygame.Rect(self.x, self.gapy + pipe_gap // 2, pipe_width, H)
        return rect.colliderect(top) or rect.colliderect(bot)


def text(msg, size, x, y, col=black):
    f = pygame.font.SysFont(None, size)
    t = f.render(msg, True, col)
    win.blit(t, (x - t.get_width()//2, y - t.get_height()//2))


def main():
    bird = Bird()
    pipes = []
    score = 0

    running = True
    playing = False
    over = False

    pygame.time.set_timer(pygame.USEREVENT + 1, 1500)

    while running:
        clock.tick(60)

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False

            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    running = False
                if ev.key == pygame.K_SPACE:
                    if not playing:
                        bird = Bird()
                        pipes = []
                        score = 0
                        playing = True
                        over = False
                    bird.jump()

            if ev.type == pygame.MOUSEBUTTONDOWN:
                if ev.button == 1:
                    if not playing:
                        bird = Bird()
                        pipes = []
                        score = 0
                        playing = True
                        over = False
                    bird.jump()

            if ev.type == pygame.USEREVENT + 1 and playing and not over:
                pipes.append(Pipe(W + 20))

        if playing and not over:

            bird.update()

            if bird.y + bird.r >= H - ground_h:
                over = True
                playing = False

            if bird.y - bird.r <= 0:
                bird.y = bird.r
                bird.vel = 0

            r = bird.get_rect()

            for p in pipes:
                p.update()

                if not p.passed and p.x + pipe_width < bird.x:
                    p.passed = True
                    score += 1

                if p.collide(r):
                    over = True
                    playing = False

            pipes = [p for p in pipes if p.x + pipe_width > 0]

        win.fill(sky)

        for p in pipes:
            p.draw()

        pygame.draw.rect(win, brown, (0, H - ground_h, W, ground_h))
        bird.draw()

        if not playing and not over:
            text("Flappy Bird", 50, W//2, 150)
            text("Press SPACE or Click", 25, W//2, 220)

        elif over:
            text("Game Over", 50, W//2, 170)
            text("Score: " + str(score), 35, W//2, 230)
            text("Press SPACE to Restart", 25, W//2, 290)

        else:
            text(str(score), 40, W//2, 50)

        pygame.display.update()

    pygame.quit()
    sys.exit()


main()
