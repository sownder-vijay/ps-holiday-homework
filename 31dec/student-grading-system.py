"""
Problem-source: https://www.hackerrank.com/challenges/grading/problem?isFullScreen=true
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
    grace_marks = []
    for x in grades:
        if x < 38 and x >= 0:
            grace_marks.append(x)
        elif x >= 38 and x<=100:
            mark = x
            while mark%5 != 0:
                mark += 1
            diff = mark - x
            if diff < 3:
                grace_marks.append(mark)
            else:
                grace_marks.append(x)
    return grace_marks
            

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
