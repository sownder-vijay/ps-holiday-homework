"""
Problem-Source: https://www.hackerrank.com/challenges/mini-max-sum/problem?isFullScreen=true
"""

import math
import os
import random
import re
import sys

#
# Complete the 'miniMaxSum' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def miniMaxSum(arr):
    temp = []
    for i in range(len(arr)):
        value = 0
        for j in range(len(arr)):
            if j ==i:
                continue
            else:
                value += arr[j]
        temp.append(value)
    min = temp[0]
    max = temp[0]
    for k in range(len(temp)):
        if min > temp[k]:
            min = temp[k]        
        if max < temp[k]:
            max = temp[k]
    print(min, max)

if __name__ == '__main__':

    arr = list(map(int, input().rstrip().split()))

    miniMaxSum(arr)
