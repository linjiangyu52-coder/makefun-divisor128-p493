# Short Fermat Probe, Long Brent Stride

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/linjiangyu52-coder/makefun-divisor128-p493/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/linjiangyu52-coder/makefun-divisor128-p493/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

An entry for [128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) on make.fun.

`main.py` reads `N` followed by `N` integers (each below 2^62) from the
single file in `/input` and writes each number's sum of positive
divisors to the matching file in `/output`. Run by hand with no
`/input`, it reads standard input and prints.

How it works:

- A sieve strip trial-divides by every prime up to 1000, which fully
  resolves smooth inputs and shrinks the rest.
- A deliberately short 48-step Fermat probe catches factor pairs that
  sit close to the square root (including perfect squares). Profiling
  showed a long probe eating half the runtime on random semiprimes,
  so the probe stays short.
- Deterministic Miller-Rabin with the seven bases exact below 2^64
  certifies primes; Brent's Pollard rho with 256-wide batched gcds
  splits whatever composite remains.
- Sigma is assembled multiplicatively from the factor exponents, and
  duplicate inputs are answered from a cache.

Verified against all four kit examples (the full 128-number case runs
in about 0.2 s locally) and a self-built stress batch of eleven
semiprimes with both factors near 2^31 plus 117 random values.

Run it with:

```sh
python3 main.py
```
