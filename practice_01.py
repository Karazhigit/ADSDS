# 1. Оң сандар
a = [-3, 5, 0, 7, -2, 4]

def count_positive(a):
    count = 0
    for i in a:
        if i > 0:
            count += 1
    return count

for data, expected in [(a, 3), ([], 0), ([-4, -1], 0), ([-2, 0, 5, 8], 2)]:
    result = count_positive(data)
    print("Task 1", data, "expected", expected, "actual", result)
    assert result == expected

# 2. Уақыт
def algorithm_a(n):
    return n + 1

def algorithm_b(n):
    count = 0
    i = 1
    while i < n:
        i *= 2
        count += 1
    return count

def algorithm_c(n):
    count = 0
    for i in range(n):
        count += 1
    return count

def algorithm_d(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

for func, expected in [(algorithm_a, 13), (algorithm_b, 4), (algorithm_c, 12), (algorithm_d, 144)]:
    result = func(12)
    print(func.__name__, 12, result)
    assert result == expected
print("B(100)", algorithm_b(100))
assert algorithm_b(100) == 7

from timeit import repeat

def measure_time(func, n, number):
    times = repeat(
           lambda: func(n), 
           repeat=3, 
           number=number)
    return min(times) / number * 1_000_000

times_us = {}
for n in [100, 200, 400]:
    times_us[n] = [measure_time(algorithm_a, n, 1000),
                   measure_time(algorithm_b, n, 1000),
                   measure_time(algorithm_c, n, 100),
                   measure_time(algorithm_d, n, 5)]

print("Table 4 | A | B | C | D (microseconds)")
for n, row in times_us.items():
    print(n, *(round(t, 6) for t in row), sep=" | ")
print("400/200", *(round(x/y, 3) for x, y in zip(times_us[400], times_us[200])), sep=" | ")

# 3. Жад
def baseline(a):
    deviations = []
    for x in a:
        deviations.append(abs(x - 10))
    return sum(deviations)

def improved(a):
    # TODO: қосымша тізім құрмай, ауытқулар қосындысын есепте.
    pass

if improved([]) is None:
    print("TODO: improved(a) функциясын аяқтап, қайта іске қос.")
else:
    for data, expected in [([8, 13, 10, 6], 9), ([], 0), ([7, 10, 15], 8)]:
        before = data.copy()
        first = baseline(data)
        second = improved(data)
        print("Table 5", before, first, second, sep=" | ")
        assert data == before and first == second == expected

import tracemalloc

def measure_memory(func, a):
    tracemalloc.start()
    try:
        func(a)
        current, peak = tracemalloc.get_traced_memory()
        return peak
    finally:
        tracemalloc.stop()

if improved([]) is not None:
    print("Table 7 | Baseline | Improved (bytes)")
    for n in [1000, 10000]:
        a = list(range(n))
        print(n, measure_memory(baseline, a), measure_memory(improved, a), sep=" | ")
