import os
import sys
from math import gcd, isqrt

# Product of the odd primes up to 47: one C-speed gcd strips every small
# factor these numbers usually carry, instead of trial-dividing by each.
_SMALL = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
_PRIMORIAL = 614889782588491410  # 3*5*...*47

# Deterministic Miller-Rabin bases for n < 2**64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Callers only pass n coprime to every prime up to 47 (factor() strips
    # those first, and every divisor it recurses on inherits that), so no
    # small-prime trial division is needed before Miller-Rabin.
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _brent(n):
    """One nontrivial factor of composite n (Pollard rho, Brent cycles)."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = (n // 2 + c) % n
        r = 1
        q = 1
        g = 1
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def _factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        _factor(r, out)
        _factor(r, out)
        return
    d = _brent(n)
    _factor(d, out)
    _factor(n // d, out)


def factor(n):
    out = []
    # Strip factors of two in one step.
    low = n & -n
    if low > 1:
        out.extend([2] * (low.bit_length() - 1))
        n //= low
        if n == 1:
            return out
    # Strip odd small primes via a single gcd against their primorial.
    g = gcd(n, _PRIMORIAL)
    if g > 1:
        for p in _SMALL:
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                if n == 1:
                    return out
    _factor(n, out)
    out.sort()
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        name = None
        data = sys.stdin.buffer.read()
    nums = data.split()
    cache = {}
    lines = []
    for tok in nums[1:]:
        n = int(tok)
        ans = cache.get(n)
        if ans is None:
            ans = " ".join(map(str, factor(n)))
            cache[n] = ans
        lines.append(ans)
    text = "\n".join(lines) + "\n"
    if name is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
