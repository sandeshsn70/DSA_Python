## Leetcode - 48

## Bruteforce SOlution

def rotate(matrix):
    rows = len(matrix)
    result = [[0 for _ in range(rows)] for _ in range(rows)]
    for i in range(rows):
        for j in range(rows):
            result[j][rows - 1 - i] = matrix[i][j]
    # copy result back into matrix (in-place modification)
    for i in range(rows):
        for j in range(rows):
            matrix[i][j] = result[i][j]
    return result
            
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(rotate(matrix))

## Optimal Solution
def rotate(matrix):
    n = len(matrix)
    for i in range(0,n-1):
        for j in range(i+1,n):
            matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
            
    for i in range(0,n):
        matrix[i].reverse()
    return matrix
        
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(rotate(matrix))