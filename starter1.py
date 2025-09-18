def shortest_path(grid):
    # TODO: implement BFS or A* considering moving obstacles
    pass

if __name__ == '__main__':
    N, M = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(N)]
    print(shortest_path(grid))