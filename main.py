import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player



def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print("Screen width: " +f"{SCREEN_WIDTH}")
    print("Screen height: " +f"{SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0    
    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return                          # closes the window when pressing "X"
        screen.fill("black")                    # fills the window in black
        for item in drawable:
            item.draw(screen)
        updatable.update(dt)
        pygame.display.flip()              
        dt = clock.tick(60) / 1000              # limits framerate to 60 FPS and returns the value in seconds
        




if __name__ == "__main__":
    main()
