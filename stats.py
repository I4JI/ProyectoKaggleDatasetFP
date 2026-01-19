from functools import reduce
import math
from tipos import Stats

def computeStats(numbers):
    n = len(numbers)

    total = reduce(lambda acc, x: acc + x, numbers, 0)
    mean = total / n

    min_val = reduce(lambda a, b: a if a < b else b, numbers)
    max_val = reduce(lambda a, b: a if a > b else b, numbers)

    sorted_nums = sorted(numbers)
    if n % 2 == 0:
        median = (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
    else:
        median = sorted_nums[n//2]

    variance = reduce(lambda acc, x: acc + (x - mean) ** 2, numbers, 0) / n
    std = math.sqrt(variance)

    return Stats(
        sum=total,
        mean=mean,
        std=std,
        median=median,
        min=min_val,
        max=max_val
    )
