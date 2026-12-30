a = [
    [4, 5, 6],
    [1, 2, 3],
    [7, 8, 9]
]
result = 0

for i in range(len(a[0])):
    value = a[0][i]
    value1 = 1
    value2 = 1
    matrix = []
    for j in range(len(a)):
        temp = []
        for k in range(len(a[j])):
            if j != 0 and k != i:
                temp.append(a[j][k])
        if temp:
            matrix.append(temp)
    # print(matrix)
    for k in range(len(matrix)):
        for m in range(len(matrix[k])):
            if k == m:
                value1 = value1 * matrix[k][m]
            else:
                value2 = value2 * matrix[k][m]
    # print(value1)
    # print(value2)
    value3 = value1 - value2
    # print(value3)
    if i%2 == 0:
        result += value*value3
        # print(result)
    else:
        result += (-value)*(value3)
        # print(result)
print(result)