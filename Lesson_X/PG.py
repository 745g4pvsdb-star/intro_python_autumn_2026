import pygame


def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Pygame template")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)

    position = pygame.Vector2(100, 300)
    player = pygame.Rect(0, 0, 40, 40)
    area = pygame.Rect(500, 200, 150, 150)
    speed = 250
    running = True

    try:
        while running:
            dt = clock.tick(60) / 1000

            # Однократные события: закрытие окна и нажатие клавиши.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        position.update(100, 300)

            if not running:
                break

            # Удержание клавиш задаёт направление движения.
            keys = pygame.key.get_pressed()
            direction = pygame.Vector2(0, 0)
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                direction.x -= 1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                direction.x += 1
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                direction.y -= 1
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                direction.y += 1

            # Нормализация убирает ускорение по диагонали.
            if direction.length_squared() > 0:
                direction = direction.normalize()
            position += direction * speed * dt

            # Координаты храним дробными, чтобы не терять малые перемещения.
            position.x = max(0, min(position.x, screen.get_width() - player.width))
            position.y = max(0, min(position.y, screen.get_height() - player.height))
            player.topleft = (int(position.x), int(position.y))

            # Пересечение только проверяется; реакцию определяют правила игры.
            touching = player.colliderect(area)
            # Здесь добавьте логику своей игры.

            # Каждый кадр рисуем заново: фон, объекты, текст.
            screen.fill((25, 30, 40))
            pygame.draw.rect(screen, (240, 170, 70), area, width=3)
            pygame.draw.rect(screen, (80, 190, 240), player)
            controls = font.render("WASD / arrows: move | R: reset | Esc: exit", True, "white")
            screen.blit(controls, (20, 20))
            message = "Intersection: YES" if touching else "Intersection: NO"
            text = font.render(message, True, "white")
            screen.blit(text, (20, 55))

            # Показываем готовый кадр.
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()