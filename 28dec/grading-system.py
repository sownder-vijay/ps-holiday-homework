"""
Problem-source: "https://www.hackerrank.com/challenges/grading/problem?isFullScreen=true" 
"""
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'gradingStudents' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY grades as parameter.
#

def gradingStudents(grades):
    k = []
    for x in grades:
        if x < 40:
            k.append(x)
        else:
            m = x
            while m % 5 != 0:
                m += 1
            if m - x < 3:
                k.append(m)
            else:
                k.append(x)
    return k
print(gradingStudents([73, 67, 38, 33]))
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    grades_count = int(input().strip())

    grades = []

    for _ in range(grades_count):
        grades_item = int(input().strip())
        grades.append(grades_item)

    result = gradingStudents(grades)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
