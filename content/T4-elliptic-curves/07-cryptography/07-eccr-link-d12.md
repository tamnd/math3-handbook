---
title: "Link: running times in algorithms"
---

D12 measures algorithms by their running time on a model machine. This section places the methods of this chapter on its scale; later chapters do not use it.

## Polynomial, subexponential and exponential time {#sec:eccr-link-running-time link=D12}

D12 counts the steps of a program on the [[word-ram|word RAM]] (@def:amz-word-ram), whose words hold integers of $w$ bits. The [[worst-case-cost|worst-case cost]] $T(n)$ is the largest number of steps over the inputs of size $n$ (@def:amz-worst-case). A method runs in [[polynomial-time|polynomial time]] if $T(n) = O(n^k)$ for a constant $k$ (@def:npc-class-p).

For arithmetic the size of the input is the number of bits, not the number itself. An integer $n$ has size $\ell = \log_2 n$. Trial division up to $\sqrt{n}$ takes about $2^{\ell/2}$ steps, which is exponential in $\ell$. Addition modulo $n$ takes $O(\ell)$ word steps when $w$ is fixed. Multiplication by the school method takes $O(\ell^2)$, and Karatsuba's method takes $\Theta(\ell^{\log_2 3})$ (@thm:dac-karatsuba, the [[karatsuba-algorithm|Karatsuba algorithm]]). An inversion by Euclid's algorithm takes $O(\ell^2)$. So one group operation on a curve over $\mathbb{F}_p$ costs $O(\ell^2)$, and double-and-add computes $nP$ in $O(\ell^3)$ steps: polynomial time.

The function $L_x[\alpha, c]$ of @eq:eccr-subexp interpolates between the two ends. With $\alpha = 0$ it is $(\ln x)^c$, a polynomial in $\ell$. With $\alpha = 1$ it is $x^c = 2^{c\ell}$, exponential in $\ell$. A method with $0 < \alpha < 1$ is called subexponential. The table puts the methods of this chapter on this scale, as functions of the group order $n$ or of the factor $p$ they find.

| Method | Problem | Running time |
|---|---|---|
| Double-and-add | $nP$ for $n$ of $\ell$ bits | $O(\ell)$ group operations |
| Baby-step giant-step, rho | discrete logarithm in a group of order $n$ | $\sqrt{n} = L_n[1, 1/2]$ |
| Pohlig-Hellman | the same, $q$ the largest prime of $n$ | about $\sqrt{q}$ |
| Elliptic curve method | a prime factor $p$ of $n$ | $L_p[1/2, \sqrt{2}]$ |
| Number field sieve | the factors of $n$ | $L_n[1/3, (64/9)^{1/3}]$ |

The times of the last two lines hold with $c + o(1)$ in place of $c$, and $(64/9)^{1/3} \approx 1.923$. The time of ECM rests on an unproved hypothesis on smooth numbers in short intervals (@sec:eccr-ecm). The time of the number field sieve is heuristic. The $\sqrt{n}$ of rho assumes that its walk behaves like a random map. Only the bounds for double-and-add, for baby steps and giant steps, and for Pohlig-Hellman with baby steps are proved.

The scale explains the key sizes of @fig:eccr-key-sizes. For a modulus $n$ of 3072 bits, dropping the $o(1)$, the number field sieve needs about $2^{139}$ steps. Rho on a curve of 256 bits needs about $2^{128}$. ECM on the same modulus, with $p$ of 1536 bits, would need about $2^{176}$, so it loses to the sieve for RSA. It wins when $n$ has a small factor: for $p$ of 128 bits it needs about $2^{41}$ steps, whatever the size of $n$.

The two costs cross. For a modulus of 1024 bits the sieve needs about $2^{87}$ steps, and ECM needs as many when $p$ has about 454 bits. ECM is faster for smaller $p$, and the sieve for larger $p$. For 3072 bits the crossing is near 1018 bits. These figures drop the $o(1)$ and the cost of one step, so they show the shape of the comparison, not exact limits.

The cost of one curve in ECM is also a count of D12 type. The steps $Q \leftarrow kQ$ for $k \leq B$ cost $O(\log k)$ group operations each, so $O(\log_2 B!)$ in all. By @prop:amz-log-factorial this is $O(B \log B)$ group operations.

::: check chk:eccr-link-d12
1. Show that $L_x[1/2, c]$ grows faster than every power of $\ln x$ and slower than $x^\epsilon$ for every $\epsilon > 0$.
2. A factoring method needs $\sqrt[4]{n}$ steps. Is it polynomial, subexponential or exponential in the size of $n$?
:::
