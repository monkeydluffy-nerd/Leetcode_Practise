class Solution:
    def transpose(self, matrix):
        rows = len(matrix)
        cols = len(matrix[0])

        transpose = []

        for j in range(cols):
            new_row = []
            for i in range(rows):
                new_row.append(matrix[i][j])
            transpose.append(new_row)

        return transpose
