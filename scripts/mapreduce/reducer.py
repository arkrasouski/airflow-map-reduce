#!/usr/bin/env python3
'''reducer.py'''

import sys
from typing import List


def perform_reduce():
    current_movie = None
    sum_rate = 0
    current_count = 0

    movie = None

    for line in sys.stdin:
        movie, rate = line.split('\t', 1)

        try:
            movie, rate = int(movie), int(rate)
        except ValueError:
            continue

        if current_movie == movie:
            sum_rate += rate
            current_count += 1
        else:
            if current_movie:
                print('%s\t%s' % (current_movie, round(sum_rate / current_count, 2)))
            current_count = 1
            sum_rate = 0
            current_movie = movie

    if current_movie == movie: #именно последнее слово чтобы было, а не просто непустое слово!
        print('%s\t%s' % (current_movie, round(sum_rate / current_count, 2)))

if __name__ == '__main__':
    perform_reduce()