#!/usr/bin/env python3

'''
Reference URL : https://github.com/exa-cliff
'''

from sortedcontainers import SortedDict # keys, values, items, bisect_left, bisect_right
from sortedcontainers import SortedList # add, bisect_left, bisect_right, count, extend, index, insert(index, value). Note 'del sl[index]' is O(log(n)).
from sortedcontainers import SortedSet # add, remove
from collections import defaultdict # dd = defaultdict(list)
from collections import deque # append, appendleft, extend, extendleft, index, pop, popleft
from collections import Counter # c = Counter('abcdeabc') # ''.join(sorted(c.elements()))) == 'aabbccde'
from itertools import \
    permutations, combinations # permutations(range(A, B)), combinations(range(A, B), C)
from itertools import \
    product, groupby, accumulate # product(range(A, B), range(C, D)), groupby(list(S)), accumulate(A)
import math # math.pow()
import re # for m in re.finditer(r"(aa+)|(bb+)|(cc+)", S): print("Index=", m.start(0), "&", m.end(0), ", String : ", S[ m.start(0) : m.end(0) ])
import sys # sys.setrecursionlimit(10 ** 6)
# from atcoder.segtree import SegTree # seg = SegTree(max, -(10**9), [2, 3, 5, 1, 6]) # set, prod
# from atcoder.dsu import DSU # uf = DSU(int value); # groups, leader, merge, same, size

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
    N = int(input())
    A = list(map(int, input().split()))

    to_used = set(list(range(1, N + 1))) - set(A) - set([-1])
    possible = True

    for i in range(1, N + 1):
        if A.count(i) >= 2:
            possible = False

    if not possible:
        print("No")
    else:
        ans = []
        for a in A:
            if a == -1:
                ans.append(to_used.pop())
            else:
                ans.append(a)

        print("Yes")
        print(*ans)
