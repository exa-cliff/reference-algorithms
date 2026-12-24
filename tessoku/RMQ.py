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
from atcoder.segtree import SegTree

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
    N, Q = map(int, input().split())
    seg = SegTree(max, -1 * (10 ** 9), [0] * N)
    for i in range(Q):
        s = input()
        if s[0] == '1':
            q, pos, x = map(int, s.split())
            seg.set(pos - 1, x)
        elif s[0] == '2':
            q, l, r = map(int, s.split())
            print(seg.prod(l - 1, r - 1))
