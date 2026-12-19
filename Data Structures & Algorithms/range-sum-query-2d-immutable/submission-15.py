class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0])
        self.prefixSum = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r in range(rows):
            for c in range(cols):
                current = matrix[r][c]
                above = self.prefixSum[r][c + 1]
                left = self.prefixSum[r + 1][c]
                topLeft = self.prefixSum[r][c]

                # Subtract topLeft because it was added twice
                self.prefixSum[r + 1][c + 1] = current + above + left - topLeft

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1

        btmRight = self.prefixSum[row2][col2]
        above = self.prefixSum[row1 - 1][col2]
        left = self.prefixSum[row2][col1 - 1]
        topLeft = self.prefixSum[row1 - 1][col1 - 1]

        # Add topLeft back because it was subtracted twice
        return btmRight - above - left + topLeft