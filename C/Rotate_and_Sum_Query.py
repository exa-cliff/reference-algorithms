#!/usr/bin/env python3

'''
Reference URL : https://github.com/exa-cliff
'''

from sortedcontainers import SortedDict
# keys, values, items, bisect_left, bisect_right
from sortedcontainers import SortedList
# add, bisect_left, bisect_right, count, extend, index, insert(index, value).
# Note that 'del sl[index]' is O(log(n)).
from sortedcontainers import SortedSet
# add, remove
from collections import defaultdict
# dd = defaultdict(list)
from collections import deque
# append, appendleft, extend, extendleft, index, pop, popleft
from collections import Counter
# c = Counter('abcdeabc') # ''.join(sorted(c.elements()))) == 'aabbccde'
from itertools import \
    permutations, combinations
# permutations(range(A, B)), combinations(range(A, B), C)
from itertools import \
    product, groupby, accumulate
# product(range(A, B), range(C, D)), groupby(list(S)), accumulate(A)
import math # math.pow()
import re
# for m in re.finditer(r"(aa+)|(bb+)|(cc+)", S):
#     print("Index=", m.start(0), "&", m.end(0), ", String : ", S[ m.start(0) : m.end(0) ])
import sys

debug = True # switch
def p(*var):
    if debug:
        if len(var) == 1 and type(var[0]) == type([]):
            print("debug : --dump array--")
            for i in range(len(var[0])):
                print(f"\t{i}:{var[0][i]}")
        else:
            print("debug:", *var)

if __name__ == "__main__":
    N, Q = map(int, input().split())
    A = list(map(int, input().split()))
    # The main logic is to have the cumulative sum array
    # made by two combined-A arrays (A * 2) and treat the first A
    # as a circular array whose pointer
    # named 'start_idx' goes back to the beginning when query = 1.
    #
    # The second half is used for query = 2. Expand the index until
    # the end of the cumulative sum array and calculate the difference
    # using the indexes of 'l' and 'r'.
    accum = list(accumulate(A * 2))
    # An insertion of '0' as the 0th index for cumulative sum is a good technique
    # that makes the calculation of difference of two indexes much easier.
    accum.insert(0, 0)
    start_idx = 0
    for i in range(Q):
        s = input()
        if s[0] == '1':
            q, c, = map(int, s.split())
            start_idx = (start_idx + c) % N
        elif s[0] == '2':
            q, l, r = map(int, s.split())
            left_edge = (start_idx + l - 1)
            right_edge = (start_idx + r)
            print(accum[right_edge] - accum[left_edge])
