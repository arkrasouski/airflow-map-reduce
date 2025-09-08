#!/usr/bin/env python3
'''mapper.py'''

import sys
from typing import List

def perfom_map():
    for line in sys.stdin:
        row_data: List = line.split(',')
        MOVIE_ID = 2
        RATING = 3
        print('%s\t%s' % (row_data[MOVIE_ID], row_data[RATING]))


if __name__ == '__main__':
    perfom_map()