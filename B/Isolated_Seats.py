#!/usr/bin/env python3

'''
Reference URL : https://github.com/exa-cliff
'''

from sortedcontainers import SortedDict
from sortedcontainers import SortedList
from sortedcontainers import SortedSet
from collections import defaultdict
from collections import deque
from collections import Counter
from itertools import \
    permutations, combinations
from itertools import \
    product, groupby, accumulate
import math
import re
import sys

debug = True
def p(*var):
    if debug:
        if len(var) == 1 and type(var[0]) == type([]):
            print("debug : --dump array--")
            for i in range(len(var[0])):
                print(f"\t{i}:{var[0][i]}")
        else:
            print("debug :", *var)

if __name__ == "__main__":
    N = int(input())
    S = input()
    count = 0
    for i in range(N):
        c = S[i]
        if c == 'x':
            if (i == 0 or (i - 1 >= 0 and S[i - 1] == 'x')):
                if (i == N - 1 or (i + 1 <= N - 1 and S[i + 1] == 'x')):
                    count += 1

    print(count)
