import pygame

CELL=20

def draw_grid(grid,path,start,goal):
    pygame.init()

    size = grid.size*CELL

    screen = pygame.display.set_mode((size,size))

    running=True

    while running:

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False

        screen.fill((255,255,255))

        for x in range(grid.size):
            for y in range(grid.size):

                rect=(y*CELL,x*CELL,CELL,CELL)

                if grid.grid[x][y]==1:
                    pygame.draw.rect(screen,(0,0,0),rect)

                pygame.draw.rect(screen,(200,200,200),rect,1)

        for node in path:
            x,y=node
            pygame.draw.rect(screen,(0,255,0),(y*CELL,x*CELL,CELL,CELL))

        pygame.display.flip()

    pygame.quit()