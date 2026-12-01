import random
import pygame


class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((36, 36), pygame.SRCALPHA)
        self.position = pygame.Vector2(random.randint(0, 764), random.randint(0, 564))
        self.rect = self.image.get_rect(topleft=self.position)
        self.radius = 18
        self.velocity = pygame.Vector2(random.choice([-180, 180]), random.choice([-180, 180]))
        self.timer = 0

    def update(self, dt):
        self.timer -= dt
        if self.timer <= 0:
            self.velocity.update(random.choice([-180, 180]), random.choice([-180, 180]))
            self.timer = random.uniform(0.5, 1.5)

        self.position += self.velocity * dt
        if self.position.x < 0 or self.position.x > 800 - self.rect.width:
            self.velocity.x *= -1
        if self.position.y < 0 or self.position.y > 600 - self.rect.height:
            self.velocity.y *= -1
        self.position.x = max(0, min(self.position.x, 800 - self.rect.width))
        self.position.y = max(0, min(self.position.y, 600 - self.rect.height))
        self.rect.topleft = (int(self.position.x), int(self.position.y))

    def set_collision(self, touching):
        self.image.fill((0, 0, 0, 0))
        color = "red" if touching else "skyblue"
        pygame.draw.circle(self.image, color, (18, 18), 18)


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Collisions | R: restart | Esc: exit")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)
    balls = pygame.sprite.Group(Ball() for _ in range(12))
    running = True

    try:
        while running:
            dt = min(clock.tick(60) / 1000, 0.05)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        balls = pygame.sprite.Group(Ball() for _ in range(12))
            if not running:
                break

            balls.update(dt)  # Вызывает update(dt) у каждого объекта.
            touching_count = 0
            for ball in balls:
                # Для кругов проверяем расстояние между центрами.
                hits = pygame.sprite.spritecollide(ball, balls, False, pygame.sprite.collide_circle)
                touching = any(other is not ball for other in hits)
                ball.set_collision(touching)
                touching_count += touching

            screen.fill((25, 30, 40))
            balls.draw(screen)  # Рисует image каждого объекта в его rect.
            text = font.render(f"Colliding objects: {touching_count}", True, "white")
            screen.blit(text, (20, 20))
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()