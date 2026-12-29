"""
problem-source: https://www.hackerrank.com/challenges/apple-and-orange/problem?isFullScreen=true
"""

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'countApplesAndOranges' function below.
#
# The function accepts following parameters:
#  1. INTEGER s
#  2. INTEGER t
#  3. INTEGER a
#  4. INTEGER b
#  5. INTEGER_ARRAY apples
#  6. INTEGER_ARRAY oranges
#

def countApplesAndOranges(s, t, a, b, apples, oranges):
    result1 = []
    result2 = []
    for apple in apples:
        result1.append(apple+a)
    for orange in oranges:
        result2.append(orange+b)
    apple_count = 0
    orange_count = 0
    for j in range(len(result1)):
        if result1[j] >=s and result1[j]<=t:
            apple_count += 1
    print(apple_count)
    for k in range(len(result2)):
        if result2[k] >=s and result2[k]<=t:
            orange_count += 1
    print(orange_count)
if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    s = int(first_multiple_input[0])

    t = int(first_multiple_input[1])

    second_multiple_input = input().rstrip().split()

    a = int(second_multiple_input[0])

    b = int(second_multiple_input[1])

    third_multiple_input = input().rstrip().split()

    m = int(third_multiple_input[0])

    n = int(third_multiple_input[1])

    apples = list(map(int, input().rstrip().split()))

    oranges = list(map(int, input().rstrip().split()))

    countApplesAndOranges(s, t, a, b, apples, oranges)
