"""
Problem-source: https://www.hackerrank.com/challenges/staircase/problem?isFullScreen=true
"""

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'staircase' function below.
#
# The function accepts INTEGER n as parameter.
#

def staircase(n):
    r = ""
    for i in range(n, 0, -1):
        s = ""
        for j in range(i-1):
            s += " "
        r += "#"
        print(s+r)
if __name__ == '__main__':
    n = int(input().strip())

    staircase(n)
