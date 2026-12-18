"""Divisor sums for up to 128 integers below 2^62.

Wheel-30 trial strip, a 48-step Fermat probe for close factor pairs,
deterministic Miller-Rabin for 64-bit inputs, and Brent's Pollard rho
with batched gcds for the rest. Profiling the kit's full example
showed a long Fermat probe eating half the runtime on random
semiprimes, so the probe stays short and Brent does the heavy work.
"""
import os
import sys
from math import gcd, isqrt

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # exact < 2^64


def _primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, ok in enumerate(sieve) if ok]


PRIMES = _primes()


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def close_factor(n, steps=48):
    a = isqrt(n)
    if a * a == n:
        return a
    a += 1
    b2 = a * a - n
    for _ in range(steps):
        b = isqrt(b2)
        if b * b == b2:
            return a - b
        b2 += 2 * a + 1
        a += 1
    return None


def brent(n):
    if n % 2 == 0:
        return 2
    seed = 1
    while True:
        y, c, g, r, q = (seed * 2654435761) % n, seed, 1, 1, 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y if x >= y else y - x) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys if x >= ys else ys - x, n)
        if g != n:
            return g
        seed += 1


def factor_into(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = close_factor(n)
    if d is None or not 1 < d < n:
        d = brent(n)
    factor_into(d, out)
    factor_into(n // d, out)


def sigma(x):
    factors, n = {}, x
    for p in PRIMES:
        if p * p > n or n == 1:
            break
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    if n > 1:
        factor_into(n, factors)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve(data):
    nums = [int(t) for t in data.split()]
    if not nums:
        return ""
    cache, lines = {}, []
    for v in nums[1 : 1 + nums[0]]:
        if v not in cache:
            cache[v] = sigma(v) if v > 1 else 1
        lines.append(str(cache[v]))
    return "\n".join(lines) + ("\n" if lines else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    except OSError:
        names = []
    if names:
        os.makedirs(out_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
