import pygame
from pathlib import Path
from .engine import GameState

WIDTH = HEIGHT = 512
DIMENSION = 8
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15
IMAGES = {}
PACKAGE_DIR = Path(__file__).resolve().parent
IMAGES_DIR = PACKAGE_DIR / "images"


def load_images():

    image_files = list(IMAGES_DIR.iterdir())
    pieces = {
        img.stem: pygame.transform.scale(
            pygame.image.load(str(img)), (SQ_SIZE, SQ_SIZE)
        )
        for img in image_files
        if img.is_file()
    }
    return pieces


def draw_game_state(screen, game_state, pieces):
    colors = [pygame.Color("white"), pygame.Color("gray")]

    for r in range(DIMENSION):
        for c in range(DIMENSION):
            pygame.draw.rect(
                screen,
                colors[(r + c) % 2],
                pygame.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE),
            )
            if game_state.board[r][c] != "--":
                screen.blit(
                    pieces[game_state.board[r][c]],
                    pygame.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE),
                )


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    screen.fill(pygame.Color("white"))
    game_state = GameState()

    pieces = load_images()

    running = True

    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
        draw_game_state(screen, game_state, pieces)
        clock.tick(MAX_FPS)
        pygame.display.flip()


if __name__ == "__main__":
    main()
