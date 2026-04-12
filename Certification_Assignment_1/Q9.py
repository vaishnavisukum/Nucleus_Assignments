def add_mul_matrix():
    print("Enter size of matrix (n x n): ")
    n = int(input())

    matrix_A = []
    matrix_B = []

    print("Enter first matrix:")
    for i in range(n):
        row = []
        for j in range(n):
            row.append(int(input()))
        matrix_A.append(row)

    print("Enter second matrix:")
    for i in range(n):
        row = []
        for j in range(n):
            row.append(int(input()))
        matrix_B.append(row)

    
    result = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(matrix_A[i][j] + matrix_B[i][j])
        result.append(row)

    print("Result of addition:")
    for r in result:
        print(r)

    
    result2 = []
    for i in range(n):
        row = []
        for j in range(n):
            sum_val = 0
            for k in range(n):
                sum_val =sum_val +  matrix_A[i][k] * matrix_B[k][j]
            row.append(sum_val)
        result2.append(row)

    print("Result of multiplication:")
    for r in result2:
        print(r)


def main():
    add_mul_matrix()

if __name__ == "__main__":
    main()