"""
Problem-source: https://www.hackerrank.com/challenges/diagonal-difference/problem?isFullScreen=true
"""

import math
import os
import random
import re
import sys

#
# Complete the 'diagonalDifference' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY arr as parameter.
#

def diagonalDifference(arr):
    d1 = 0
    d2 = 0
    p = 0
    for i in range(len(arr)):
        d1 += arr[i][i]
    for j in range(len(arr)-1, -1, -1):
        d2 += arr[j][p]
        p += 1
    result = abs(d1-d2)
    return result
        

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
