class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        cols, rows = len(matrix[0]), len(matrix)
        self.map = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            current = 0
            for c in range(cols):
                current += matrix[r][c]
                above = self.map[r][c + 1]
                self.map[r + 1][c + 1] = current + above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1
        btnRight = self.map[row2][col2]
        top = self.map[row1 - 1][col2]
        left = self.map[row2][col1 - 1]
        topLeft = self.map[row1 - 1][col1 - 1]
        return (btnRight - (top + left)) + topLeft


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)