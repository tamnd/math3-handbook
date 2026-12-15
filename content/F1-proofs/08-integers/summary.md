---
title: Summary
---

- The integers $\mathbb{Z}$ obey the rules of arithmetic (@def:integers) and of order (@def:int-order), with the well-ordering principle. From these rules follow $a \cdot 0 = 0$, $(-a)(-b) = ab$, the cancellation of a nonzero factor and the rules of inequalities.
- The integer $a$ divides $b$, written $a \mid b$, if $b = ak$ for an integer $k$ (@def:divides). A common divisor of $b$ and $c$ divides each integer combination $bx + cy$ (@prop:divides-rules).
- For $b > 0$ each integer $a$ is $a = qb + r$ with unique $q$ and $0 \leq r < b$ (@thm:division-algorithm). The well-ordering principle proves the existence, and the bound on $r$ gives the uniqueness.
- The gcd of $a$ and $b$ is their largest common divisor (@def:gcd). Since $\gcd(a, b) = \gcd(b, a \bmod b)$ (@lem:gcd-step), Euclid's algorithm finds it (@thm:euclid-algorithm), and two rounds halve the numbers (@prop:div-euclid-halving).
- Bézout's identity: there are integers $x$ and $y$ with $ax + by = \gcd(a, b)$, and the gcd is the least positive integer combination (@thm:bezout). The extended algorithm finds $x$ and $y$ (@alg:extended-euclid).
- The equation $ax + by = c$ has integer solutions if and only if $\gcd(a, b) \mid c$ (@prop:div-linear-solvable).
- Coprime integers have gcd 1 (@def:coprime). If $a \mid bc$ and $\gcd(a, b) = 1$, then $a \mid c$ (@lem:div-coprime-divides).
- Each common multiple is a multiple of the lcm (@prop:div-lcm-divides), and $\gcd(a, b) \operatorname{lcm}(a, b) = ab$ for $a, b > 0$ (@prop:gcd-times-lcm).
- For a base $b \geq 2$, each $n \geq 1$ has exactly one base representation $n = (d_k \dots d_0)_b$ (@prop:base-representation-unique). Repeated division finds the digits from the right, and Horner's rule turns digits into the number.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Z}$ | the set of the integers | @sec:integer-rules |
| $a \mid b$ | $a$ divides $b$ | @sec:divisibility |
| $a \nmid b$ | $a$ does not divide $b$ | @sec:divisibility |
| $a \bmod b$ | the remainder of $a$ on division by $b$ | @sec:division-algorithm |
| $\gcd(a, b)$ | the greatest common divisor of $a$ and $b$ | @sec:gcd |
| $\operatorname{lcm}(a, b)$ | the least common multiple of $a$ and $b$ | @sec:bezout |
| $(d_k \dots d_0)_b$ | the number with the digits $d_k, \dots, d_0$ in base $b$ | @sec:base-representation |
