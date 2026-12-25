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

# The main logic is to save the current "consumed" calories in a deque
# and check the 1st index of the deque every iteration and control
# the total sum of the calories.
if __name__ == "__main__":
    N, M, K = map(int, input().split())
    A = list(map(int, input().split()))

    cur_scope = deque([])
    cur_sum = 0
    cur_pointer = 0

    while cur_pointer<= N - 1:
        v = A[cur_pointer]

        if len(cur_scope) >= 1 and (cur_pointer -  cur_scope[0][0] >= M):
            pair = cur_scope.popleft()
            p("cur_sum=", cur_sum, "before drop.")

            cur_sum -= pair[1]
            p("cur_pointer=", cur_pointer, "dropped", pair[0], "'s value =", pair[1], ". cur_sum =", cur_sum)

        eat = True
        p(cur_sum, "+", v, "<=", K)
        if cur_sum + v <= K:
            cur_scope.append([cur_pointer, v])
            cur_sum += v
            p(cur_scope)
        else:
            eat = False

        if eat:
            print("Yes")
        else:
            print("No")

        cur_pointer += 1
