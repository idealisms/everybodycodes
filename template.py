import collections
import functools
import heapq
import itertools
import math
import os
import re


def read_notes(part):
    quest = int(re.search(r'quest(\d+)', os.path.basename(__file__))[1])
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'quest{quest:02d}notes{part}.txt')
    if not os.path.exists(path):
        return None
    return open(path).read().rstrip('\n')


notes1 = read_notes(1)
notes2 = read_notes(2)
notes3 = read_notes(3)
