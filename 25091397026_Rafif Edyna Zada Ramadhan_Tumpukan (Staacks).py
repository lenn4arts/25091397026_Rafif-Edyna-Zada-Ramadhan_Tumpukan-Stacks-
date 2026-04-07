import random

class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        return self.data.pop()

    def peek(self):
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0


def generate_maze(rows, cols):
    maze = [['#' for _ in range(cols)] for _ in range(rows)]

    def carve(r, c):
        directions = [(2,0), (-2,0), (0,2), (0,-2)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 < nr < rows and 0 < nc < cols and maze[nr][nc] == '#':
                maze[nr][nc] = '.'
                maze[r + dr//2][c + dc//2] = '.'
                carve(nr, nc)

    start_r, start_c = 1, 1
    maze[start_r][start_c] = '.'
    carve(start_r, start_c)

    return maze


def set_start_exit(maze):
    rows, cols = len(maze), len(maze[0])

    start = (1, 1)
    exit = (rows-2, cols-2)

    maze[start[0]][start[1]] = 'S'
    maze[exit[0]][exit[1]] = 'E'

    return start, exit


def solve_maze(maze, start, exit):
    stack = Stack()
    stack.push(start)

    visited = set()
    visited.add(start)

    while not stack.is_empty():
        r, c = stack.peek()

        if (r, c) == exit:
            return True

        # 4 arah
        moves = [(0,1),(1,0),(0,-1),(-1,0)]
        moved = False

        for dr, dc in moves:
            nr, nc = r + dr, c + dc

            if (0 <= nr < len(maze) and 
                0 <= nc < len(maze[0]) and
                (nr, nc) not in visited and
                maze[nr][nc] in ['.', 'E']):

                stack.push((nr, nc))
                visited.add((nr, nc))

                if maze[nr][nc] != 'E':
                    maze[nr][nc] = 'x'

                moved = True
                break

        if not moved:
            r, c = stack.pop()
            if maze[r][c] != 'S':
                maze[r][c] = 'o'

    return False


def print_maze(maze):
    for row in maze:
        print(' '.join(row))


if __name__ == "__main__":
    rows, cols = 21, 21   

    maze = generate_maze(rows, cols)
    start, exit = set_start_exit(maze)

    print("=== LABIRIN AWAL ===")
    print_maze(maze)

    print("\nMENCARI JALAN...\n")

    found = solve_maze(maze, start, exit)

    print("=== HASIL ===")
    print_maze(maze)

    if found:
        print("\nJalur ditemukan!")
    else:
        print("\nTidak ada jalur!")