def function_diapozon(start, end):
    if start > end:
        start, end = end, start

    return sum(range(start, end + 1))


print(function_diapozon(1, 10))