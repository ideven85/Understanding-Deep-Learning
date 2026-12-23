def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    total = []
    if mode == "row":
        for row in matrix:
            total.append(sum(el for el in row) / len(row))
        return total
    else:
        n = len(matrix)
        for i in range(len(matrix)):
            col_sum = 0
            count = 1
            m = len(matrix[i])
            for j in range(len(matrix[i])):
                if j < n - 1 and i < n - 1:
                    col_sum += matrix[j][i]
                    count += 1
            total.append(col_sum / count)
            print(total)
        return total


print(calculate_matrix_mean([[1, 2, 3, 4], [5, 6, 7, 8]], "column"))
