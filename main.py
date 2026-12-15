import os
from math import gcd

s = [1] * 1000
for i in range(2, 32):
    if s[i]:
        for j in range(i * i, 1000, i):
            s[j] = 0
P = [i for i in range(2, 1000) if s[i]]


def is_prime(n):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, g = 2, 1, 1
        while g == 1 and r <= 1 << 20:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys, q = y, 1
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if 1 < g < n:
            return g
        c += 1


def factor(n, f):
    if n == 1:
        return
    if is_prime(n):
        f[n] = f.get(n, 0) + 1
        return
    d = rho(n)
    factor(d, f)
    factor(n // d, f)


def sigma(x):
    n, f = x, {}
    for p in P:
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        if n == 1:
            break
    if n > 1:
        factor(n, f)
    t = 1
    for p, e in f.items():
        t *= (p ** (e + 1) - 1) // (p - 1)
    return t


name = [f for f in os.listdir('/input') if f.endswith('.in')][0]
data = open('/input/' + name).read().split()
cache = {}
lines = []
for tok in data[1:1 + int(data[0])]:
    x = int(tok)
    if x not in cache:
        cache[x] = sigma(x)
    lines.append(str(cache[x]))
os.makedirs('/output', exist_ok=True)
with open('/output/' + name[:-3] + '.out', 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
