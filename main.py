import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()
    dt = 0
    print("Starting Asteroids with pygame version: "+pygame.version.ver)
    print("Screen width: "+ str(SCREEN_WIDTH))
    print("Screen height: "+ str(SCREEN_HEIGHT))

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60)/1000
        updatable.update(dt)
        #print("PLAYER START:", player.position, player.radius)
        for asteroid in asteroids:
            #print("Ast:",asteroid.position, "player", player.position, asteroid.radius, player.radius)
            #print("AST START:", asteroid.position, asteroid.radius)
            #distance = asteroid.position.distance_to(player.position)
            #print("Dist:", distance)

            if asteroid.collides_with(player):
                #print("Hit Dist:", distance)
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

if __name__ == "__main__":
    main()
