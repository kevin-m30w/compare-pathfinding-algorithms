import numpy as np
import random


def generate_maze(size=25):
    maze = np.ones((size, size))

    stack = []
    start = (1,1)

    maze[start] = 0
    stack.append(start)

    directions = [
        (2,0),(-2,0),(0,2),(0,-2)
    ]

    while stack:
        x,y = stack[-1]

        neighbors = []

        for dx,dy in directions:

            nx = x+dx
            ny = y+dy

            if 0 < nx < size-1 and 0 < ny < size-1:
                if maze[nx][ny] == 1:
                    neighbors.append((nx,ny,dx,dy))

        if neighbors:

            nx,ny,dx,dy = random.choice(neighbors)

            maze[nx][ny] = 0
            maze[x+dx//2][y+dy//2] = 0

            stack.append((nx,ny))

        else:
            stack.pop()

    return maze