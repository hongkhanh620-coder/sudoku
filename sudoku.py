import pygame
import sys
import random

pygame.init()

# =========================
# SETTINGS
# =========================

GRID_SIZE = 9
CELL_SIZE = 60

BOTTOM_SPACE = 180

WIDTH = GRID_SIZE * CELL_SIZE
HEIGHT = GRID_SIZE * CELL_SIZE + BOTTOM_SPACE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Game")

# =========================
# COLORS
# =========================

BG = (240, 240, 240)

GRID_LIGHT = (180, 190, 200)
GRID_DARK = (70, 90, 120)

TEXT = (50, 60, 80)

SELECT = (180, 210, 255)

SAME_NUMBER = (210, 230, 255)

ROW_COL = (225, 235, 245)

BOX_COLOR = (215, 225, 240)

WRONG = (255, 180, 180)

BOTTOM_BAR = (230, 230, 230)

# =========================
# FONT
# =========================

font = pygame.font.SysFont("arial", 36)

# =========================
# DATA
# =========================

selected = None
selected_number = 0

wrong_cells = []

# Board hiện tại
board = [[0 for _ in range(9)] for _ in range(9)]

# Đáp án
solution = None

# Ô cố định
fixed = [[False for _ in range(9)] for _ in range(9)]

# Ô đã đúng
locked = [[False for _ in range(9)] for _ in range(9)]

# =========================
# FUNCTIONS
# =========================

def is_valid(board, num, row, col):

    # Hàng
    for x in range(9):

        if board[row][x] == num and x != col:
            return False

    # Cột
    for y in range(9):

        if board[y][col] == num and y != row:
            return False

    # Ô 3x3
    box_x = (col // 3) * 3
    box_y = (row // 3) * 3

    for y in range(box_y, box_y + 3):
        for x in range(box_x, box_x + 3):

            if board[y][x] == num and (y != row or x != col):
                return False

    return True


def find_empty(board):

    for y in range(9):
        for x in range(9):

            if board[y][x] == 0:
                return (y, x)

    return None


def solve(board):

    empty = find_empty(board)

    if not empty:
        return True

    row, col = empty

    numbers = [1,2,3,4,5,6,7,8,9]
    random.shuffle(numbers)

    for num in numbers:

        if is_valid(board, num, row, col):

            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False

# =========================
# CREATE REAL SUDOKU
# =========================

solve(board)

# Lưu đáp án
solution = [row[:] for row in board]

# Xóa ô
remove_count = 45
removed = 0

while removed < remove_count:

    x = random.randint(0, 8)
    y = random.randint(0, 8)

    if board[y][x] != 0:

        board[y][x] = 0
        removed += 1

# Đánh dấu ô cố định
for y in range(9):
    for x in range(9):

        if board[y][x] != 0:

            fixed[y][x] = True

# =========================
# GAME LOOP
# =========================

while True:

    wrong_cells.clear()

    # =========================
    # EVENTS
    # =========================

    for event in pygame.event.get():

        # QUIT
        if event.type == pygame.QUIT:

            pygame.quit()
            sys.exit()

        # CLICK
        if event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = pygame.mouse.get_pos()

            # Click grid
            if my < GRID_SIZE * CELL_SIZE:

                grid_x = mx // CELL_SIZE
                grid_y = my // CELL_SIZE

                if grid_x < 9 and grid_y < 9:

                    selected = (grid_x, grid_y)

                    selected_number = board[grid_y][grid_x]

            # Click number bar
            else:

                if selected:

                    sx, sy = selected

                    # Không sửa ô cố định
                    if fixed[sy][sx] or locked[sy][sx]:
                        continue

                    for num in range(1, 10):

                        bx = 20 + (num - 1) * 55
                        by = GRID_SIZE * CELL_SIZE + 15

                        rect = pygame.Rect(bx, by, 45, 45)

                        if rect.collidepoint(mx, my):

                            board[sy][sx] = num

                            selected_number = num

                            # Nếu đúng đáp án
                            if board[sy][sx] == solution[sy][sx]:

                                locked[sy][sx] = True

        # KEYBOARD
        if event.type == pygame.KEYDOWN and selected:

            sx, sy = selected

            # Không sửa ô cố định
            # hoặc ô đúng
            if fixed[sy][sx] or locked[sy][sx]:
                continue

            # XÓA
            if event.key == pygame.K_BACKSPACE:

                board[sy][sx] = 0

            # NHẬP SỐ
            if event.key == pygame.K_1:
                board[sy][sx] = 1

            if event.key == pygame.K_2:
                board[sy][sx] = 2

            if event.key == pygame.K_3:
                board[sy][sx] = 3

            if event.key == pygame.K_4:
                board[sy][sx] = 4

            if event.key == pygame.K_5:
                board[sy][sx] = 5

            if event.key == pygame.K_6:
                board[sy][sx] = 6

            if event.key == pygame.K_7:
                board[sy][sx] = 7

            if event.key == pygame.K_8:
                board[sy][sx] = 8

            if event.key == pygame.K_9:
                board[sy][sx] = 9

            selected_number = board[sy][sx]

            # Nếu đúng đáp án
            if board[sy][sx] == solution[sy][sx]:

                locked[sy][sx] = True

    # =========================
    # CHECK WRONG CELLS
    # =========================

    for y in range(9):
        for x in range(9):

            if board[y][x] != 0:

                if board[y][x] != solution[y][x]:

                    if not fixed[y][x]:

                        wrong_cells.append((x, y))

    # =========================
    # DRAW
    # =========================

    screen.fill(BG)

    # Thanh dưới
    pygame.draw.rect(
        screen,
        BOTTOM_BAR,
        (
            0,
            GRID_SIZE * CELL_SIZE,
            WIDTH,
            BOTTOM_SPACE
        )
    )

    # =========================
    # HIGHLIGHT
    # =========================

    if selected:

        sx, sy = selected

        # Hàng
        pygame.draw.rect(
            screen,
            ROW_COL,
            (
                0,
                sy * CELL_SIZE,
                WIDTH,
                CELL_SIZE
            )
        )

        # Cột
        pygame.draw.rect(
            screen,
            ROW_COL,
            (
                sx * CELL_SIZE,
                0,
                CELL_SIZE,
                GRID_SIZE * CELL_SIZE
            )
        )

        # Ô 3x3
        box_x = (sx // 3) * 3
        box_y = (sy // 3) * 3

        for y in range(box_y, box_y + 3):
            for x in range(box_x, box_x + 3):

                pygame.draw.rect(
                    screen,
                    BOX_COLOR,
                    (
                        x * CELL_SIZE,
                        y * CELL_SIZE,
                        CELL_SIZE,
                        CELL_SIZE
                    )
                )

        # Các số giống nhau
        if selected_number != 0:

            for y in range(9):
                for x in range(9):

                    if board[y][x] == selected_number:

                        pygame.draw.rect(
                            screen,
                            SAME_NUMBER,
                            (
                                x * CELL_SIZE,
                                y * CELL_SIZE,
                                CELL_SIZE,
                                CELL_SIZE
                            )
                        )

        # Ô đang chọn
        pygame.draw.rect(
            screen,
            SELECT,
            (
                sx * CELL_SIZE,
                sy * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
        )

    # =========================
    # Ô SAI
    # =========================

    for x, y in wrong_cells:

        pygame.draw.rect(
            screen,
            WRONG,
            (
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
        )

    # =========================
    # DRAW NUMBERS
    # =========================

    for y in range(9):
        for x in range(9):

            number = board[y][x]

            if number != 0:

                # Số gốc
                if fixed[y][x]:

                    text_color = (30, 30, 30)

                # Số đúng
                elif locked[y][x]:

                    text_color = (20, 120, 20)

                # Số thường
                else:

                    text_color = TEXT

                text = font.render(
                    str(number),
                    True,
                    text_color
                )

                text_rect = text.get_rect(
                    center=(
                        x * CELL_SIZE + CELL_SIZE // 2,
                        y * CELL_SIZE + CELL_SIZE // 2
                    )
                )

                screen.blit(text, text_rect)

    # =========================
    # DRAW GRID
    # =========================

    for i in range(GRID_SIZE + 1):

        if i % 3 == 0:

            thickness = 3
            color = GRID_DARK

        else:

            thickness = 1
            color = GRID_LIGHT

        # Dọc
        pygame.draw.line(
            screen,
            color,
            (i * CELL_SIZE, 0),
            (i * CELL_SIZE, GRID_SIZE * CELL_SIZE),
            thickness
        )

        # Ngang
        pygame.draw.line(
            screen,
            color,
            (0, i * CELL_SIZE),
            (WIDTH, i * CELL_SIZE),
            thickness
        )

    # =========================
    # NUMBER BAR
    # =========================

    for num in range(1, 10):

        x = 20 + (num - 1) * 55
        y = GRID_SIZE * CELL_SIZE + 15

        # Button
        pygame.draw.rect(
            screen,
            (250, 250, 250),
            (x, y, 45, 45),
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            (180, 190, 200),
            (x, y, 45, 45),
            2,
            border_radius=10
        )

        # Text
        text = font.render(
            str(num),
            True,
            (50, 60, 80)
        )

        text_rect = text.get_rect(
            center=(x + 22, y + 22)
        )

        screen.blit(text, text_rect)

    pygame.display.flip()