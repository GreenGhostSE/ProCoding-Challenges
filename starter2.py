def max_submatrix_sum(matrix):
    # TODO: implement efficient algorithm (e.g., Kadane's 2D)
    pass

if __name__ == '__main__':
    N, M = map(int, input().split())
    matrix = [list(map(int, input().split())) for _ in range(N)]
    print(max_submatrix_sum(matrix))