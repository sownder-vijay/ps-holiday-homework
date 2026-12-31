"""
Problem-source: https://www.hackerrank.com/challenges/breaking-best-and-worst-records/problem?isFullScreen=true
"""

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'breakingRecords' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY scores as parameter.
#

def breakingRecords(scores):
    min = scores[0]
    max = scores[0]
    max_count = 0
    min_count = 0
    for x in scores:
        if x > max:
            max = x
            max_count += 1
        if x < min:
            min = x
            min_count += 1
    final_result = []
    final_result.append(max_count)
    final_result.append(min_count)
    
    return final_result
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    scores = list(map(int, input().rstrip().split()))

    result = breakingRecords(scores)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
