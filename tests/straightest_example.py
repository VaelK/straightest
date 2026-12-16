
def inc(x):
    return x + 1
def dec(x):
    return x - 1
def mul(x):
    return x * 2

from straightest.core import scan, flush_cache
flush_cache()
scan()
assert inc(3) == 4
assert dec(3) == 2
assert mul(3) == 8