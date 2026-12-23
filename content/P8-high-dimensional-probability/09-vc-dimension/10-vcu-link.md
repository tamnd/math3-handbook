---
title: The empirical distribution function in P2
---

## Half-lines, with the best constant {#sec:vcu-p2-link link=P2}

P2 Chapter 1 studies the [[empirical-distribution-function|empirical distribution function]] $F_n$ of a sample from a law on the line. In the language of this chapter $F_n(x) - F(x)$ is the error of the [[empirical-measure|empirical measure]] on the half-line $(-\infty, x]$. So @thm:desc-glivenko-cantelli is the uniform law for a class of [[vc-dimension|VC dimension]] $1$, and P2 uses $n$ for the size $N$ of the sample.

For this class P2 states more: the largest error is above $t$ with a probability of at most $2e^{-2Nt^2}$ (@thm:desc-dkw). The integral of this tail over $t > 0$ gives
$$ \mathbb{E} \sup_{x} \lvert F_N(x) - F(x) \rvert \le \int_0^\infty 2 e^{-2Nt^2} \, dt = \sqrt{\frac{\pi}{2N}} . $$ {#eq:vcu-dkw-mean}
For $N = 100$ this is $0.125$, and @thm:vcu-uniform with $\Pi(N) = N + 1$ gives $0.652$. The factor $\sqrt{\log N}$ is the price of a method that knows only the number of the sets. In return it works for half-spaces and rectangles too, where the order of the real line is missing.
