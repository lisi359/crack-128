# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/lisi359/crack-128/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/lisi359/crack-128/reward.svg)

Entry for [Crack 128 Big Numbers: Fastest Python Factorer on make.fun](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).

`main.py` (Python 3.13, standard library only) reads `/input/<id>.in` and
writes `/output/<id>.out`: the prime factors of each of up to 128 integers
below 2^62, in non-decreasing order with multiplicity, one line per number.
Small factors are stripped with a single gcd against the primorial of the
odd primes up to 47; primality is the deterministic seven-base Miller-Rabin
test for n < 2^64; composites are split with Pollard's rho (Brent cycle
search, gcd batched every 128 steps), with a square check for prime powers.
Local check: `python3 -P -s main.py < sample.txt`.
