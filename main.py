import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids!\nScreen width: {SCREEN_WIDTH} Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (drawable, updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    player_main = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    field = AsteroidField()

    font = pygame.font.Font(None, 36)
    score = 0

    score_sound = pygame.mixer.Sound("Wav/Collect_Point_01.wav")


    while True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        screen.blit(font.render(f"Score: {score}", True, "white"), (10, 10))
        screen.blit(font.render(f"Lives: {player_main.lives}", True, "white"), (SCREEN_WIDTH - 120, 10))

        for thing in drawable:
            thing.draw(screen)

        for thing in updatable:
            thing.update(dt)
        
        for asteroid in asteroids:
            if asteroid.check_collisions(player_main):
                player_main.hit()
                for asteroid in asteroids:
                    asteroid.kill()
                if player_main.lives <= 0:
                    print("Game Over!\nFinal Score:", score)
                    return
            for shot in shots:
                if asteroid.check_collisions(shot):
                    shot.kill()
                    score += 100
                    if score % 1000 == 0:
                        player_main.lives += 1
                        score_sound.play()
                    asteroid.split()

        pygame.display.flip()
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
