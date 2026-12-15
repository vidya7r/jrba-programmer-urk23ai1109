"""Compare 500 identical lookups per method, excluding setup."""
import random
from time import perf_counter

from algorithms import binary_search


# AI-assisted (ChatGPT): repeatable benchmark.
def main():
    rng = random.Random(1109)
    print("         n    list (ms)   binary (ms)    set (ms)")
    for n in (1000, 10000, 100000, 1000000):
        values = list(range(n))
        lookup = set(values)
        targets = rng.sample(values, 500)
        start = perf_counter()
        linear = [x in values for x in targets]
        first = perf_counter()
        binary = [binary_search(values, x) >= 0 for x in targets]
        second = perf_counter()
        hashed = [x in lookup for x in targets]
        finish = perf_counter()
        assert linear == binary == hashed and all(linear)
        print(f"{n:10,} {(first-start)*1000:12.3f} "
              f"{(second-first)*1000:13.3f} {(finish-second)*1000:11.3f}")


if __name__ == "__main__":
    main()
