# 128 Big Numbers Divisor Sum

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

`main.py` reads up to 128 integers below 2^62 from `/input/<id>.in` and writes each one's divisor sum sigma(X) to `/output/<id>.out`. It factors each X by trial division with the primes below 1000, a deterministic Miller-Rabin test for 64-bit integers, and Pollard's rho with Brent's cycle search (restarting with a new constant when a cycle closes without a factor), then multiplies the prime-power divisor sums. Standard library only.
