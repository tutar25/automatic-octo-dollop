import pygame, random, sys

WIDTH, HEIGHT = 480, 640
PLAYER_W, PLAYER_H = 60, 20
OBJ_SIZE = 32

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)

class Player:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH//2-PLAYER_W//2, HEIGHT-40, PLAYER_W, PLAYER_H)
    def move(self, dx):
        self.rect.x += dx * 7
        self.rect.x = max(0, min(WIDTH-PLAYER_W, self.rect.x))
    def draw(self):
        pygame.draw.rect(screen, (20,200,50), self.rect)

class FallingObject:
    def __init__(self):
        self.rect = pygame.Rect(random.randint(0, WIDTH-OBJ_SIZE), -OBJ_SIZE, OBJ_SIZE, OBJ_SIZE)
        self.speed = random.randint(4, 7)
    def update(self):
        self.rect.y += self.speed
    def draw(self):
        pygame.draw.rect(screen, (220,80,70), self.rect)

def main():
    player = Player()
    objects = []
    score = 0
    missed = 0
    running = True
    spawn_timer = 0

    while running:
        screen.fill((30,30,40))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]: player.move(-1)
        if keys[pygame.K_RIGHT]: player.move(1)

        spawn_timer += 1
        if spawn_timer > 30:
            objects.append(FallingObject())
            spawn_timer = 0

        for obj in objects[:]:
            obj.update()
            if obj.rect.colliderect(player.rect):
                score += 1
                objects.remove(obj)
            elif obj.rect.top > HEIGHT:
                missed += 1
                objects.remove(obj)

        player.draw()
        for obj in objects: obj.draw()
        screen.blit(font.render(f"Score: {score}", 1, (255,255,255)), (10,10))
        screen.blit(font.render(f"Missed: {missed}", 1, (255,160,160)), (10,40))
        if missed >= 10:
            screen.blit(font.render("Game Over", 1, (255,0,0)), (WIDTH//2-80, HEIGHT//2))
            pygame.display.flip()
            pygame.time.wait(2000)
            return
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
    pygame.quit()
    sys.exit()