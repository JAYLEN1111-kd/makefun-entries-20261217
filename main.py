import os
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
         53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_PRIMES = None


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 4294967296:
        bases = (2, 7, 61)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _primes():
    global _PRIMES
    if _PRIMES is None:
        limit = 50000
        bs = bytearray(b"\x01") * (limit + 1)
        bs[0:2] = b"\x00\x00"
        for i in range(2, 224):
            if bs[i]:
                bs[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
        _PRIMES = [i for i in range(2, limit + 1) if bs[i]]
    return _PRIMES


def p_minus1(n):
    """Pollard p-1: stage 1 prime powers to 6000, stage 2 primes to 50000."""
    primes = _primes()
    a = 2
    chunk = []
    exp = 1
    for p in primes:
        if p > 6000:
            break
        q = p
        while q * p <= 6000:
            q *= p
        chunk.append(q)
        exp *= q
        if exp.bit_length() >= 512:
            na = pow(a, exp, n)
            g = gcd(na - 1, n)
            if g == 1:
                a = na
            elif g < n:
                return g
            else:
                aa = a
                for qq in chunk:
                    aa = pow(aa, qq, n)
                    gg = gcd(aa - 1, n)
                    if 1 < gg < n:
                        return gg
                    if gg == n:
                        return None
                return None
            chunk = []
            exp = 1
    if exp > 1:
        na = pow(a, exp, n)
        g = gcd(na - 1, n)
        if g == 1:
            a = na
        elif g < n:
            return g
        else:
            aa = a
            for qq in chunk:
                aa = pow(aa, qq, n)
                gg = gcd(aa - 1, n)
                if 1 < gg < n:
                    return gg
                if gg == n:
                    return None
            return None
    if a == 1:
        return None
    # Stage 2: one extra prime factor of p-1 in (6000, 50000].
    stage2 = [p for p in primes if p > 6000]
    prev = stage2[0]
    cur = pow(a, prev, n)
    prod = cur - 1
    batch = [cur]
    gap_pow = {}
    for p in stage2[1:]:
        gap = p - prev
        prev = p
        gp = gap_pow.get(gap)
        if gp is None:
            gp = pow(a, gap, n)
            gap_pow[gap] = gp
        cur = cur * gp % n
        prod = prod * (cur - 1) % n
        batch.append(cur)
        if len(batch) == 64:
            g = gcd(prod, n)
            if g > 1:
                if g < n:
                    return g
                for v in batch:
                    gg = gcd(v - 1, n)
                    if 1 < gg < n:
                        return gg
                return None
            prod = 1
            batch = []
    if batch:
        g = gcd(prod, n)
        if g > 1:
            if g < n:
                return g
            for v in batch:
                gg = gcd(v - 1, n)
                if 1 < gg < n:
                    return gg
    return None


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2 + c
        r = 1
        q = 1
        g = 1
        ys = y
        x = y
        batch = 0
        tried_pm1 = False
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                batch = 64 if r - k >= 64 else r - k
                for _ in range(batch):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += batch
            r <<= 1
            if not tried_pm1 and r >= 2048 and n >= 1 << 48:
                tried_pm1 = True
                d = p_minus1(n)
                if d is not None:
                    return d
            if r > 1 << 23:
                break
        if g == n:
            # Replay the last batch to separate the factors.
            g = 1
            for _ in range(batch):
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
                if g > 1:
                    break
        if 1 < g < n:
            return g
        c += 1


def sigma(x):
    m = x
    fac = {}
    prime_rest = False
    for p in SMALL:
        if p * p > m:
            prime_rest = True
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            fac[p] = e
    if m > 1 and prime_rest:
        fac[m] = 1
        stack = []
    else:
        stack = [m] if m > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        s = isqrt(m)
        if s * s == m:
            stack.append(s)
            stack.append(s)
            continue
        d = rho(m)
        stack.append(d)
        stack.append(m // d)
    out = 1
    for p, e in fac.items():
        out *= (pow(p, e + 1) - 1) // (p - 1)
    return out


def main():
    name = next(f for f in os.listdir("/input") if f.endswith(".in"))
    with open(os.path.join("/input", name), "rb") as f:
        data = list(map(int, f.read().split()))
    n = data[0]
    cache = {}
    lines = []
    for x in data[1:1 + n]:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        lines.append(str(v))
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
