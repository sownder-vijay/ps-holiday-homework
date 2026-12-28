"""
problem-source: https://www.hackerrank.com/challenges/time-conversion/problem?isFullScreen=true
"""
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeConversion' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def timeConversion(s):
    hours = s[0]+s[1]
    minutes = s[3]+s[4]
    seconds = s[6]+s[7]
    ap = s[-2]+s[-1]
    if ap == "PM" and hours == "12":
        return hours+":"+minutes+":"+seconds
    elif ap == "AM" and int(hours)>= 1 and int(hours) <= 11:
        return hours+":"+minutes+":"+seconds
    elif ap == "PM" and int(hours)>= 1 and int(hours) <= 11:
        hours = int(hours)
        hours += 12
        return str(hours)+":"+minutes+":"+seconds
    elif ap == "AM" and hours == "12":
        return "00"+":"+minutes+":"+seconds
     

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = timeConversion(s)

    fptr.write(result + '\n')

    fptr.close()
