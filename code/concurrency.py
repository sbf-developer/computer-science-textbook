from concurrent.futures import ThreadPoolExecutor


def double(value):
    return value * 2


with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(double, [1, 2, 3, 4]))

print(results)
