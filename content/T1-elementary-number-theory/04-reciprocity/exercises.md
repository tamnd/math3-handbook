---
title: Exercises
---

::: exercise exr:rcp-compute {level=1}
Use quadratic reciprocity and the supplements to compute $\left(\frac{17}{101}\right)$, $\left(\frac{71}{73}\right)$ and $\left(\frac{-21}{31}\right)$. All three moduli are prime.
:::

::: exercise exr:rcp-minus-three {level=1}
Show that $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$ for each prime $p > 3$. List the primes below 50 for which $-3$ is a square.
:::

::: exercise exr:rcp-gauss-five {level=1}
Let $\zeta = e^{2\pi i/5}$. Show that $g = \zeta - \zeta^2 - \zeta^3 + \zeta^4 = 2\cos 72^\circ - 2\cos 144^\circ$, and use $\cos 72^\circ = (\sqrt 5 - 1)/4$ to show that $g = \sqrt 5$.
:::

::: exercise exr:rcp-eisenstein-compute {level=1}
Use Eisenstein's lemma to compute $\left(\frac{5}{11}\right)$ and $\left(\frac{3}{13}\right)$. Check each answer with a square root.
:::

::: exercise exr:rcp-seven {level=2}
Show that $\left(\frac{7}{p}\right) = 1$ for an odd prime $p \neq 7$ if and only if $p \equiv \pm 1, \pm 3, \pm 9 \pmod{28}$.
:::

::: exercise exr:rcp-ten {level=2}
Find the classes of $p$ modulo 40 for which 10 is a square modulo the prime $p$.
:::

::: exercise exr:rcp-jacobi-compute {level=2}
The number 10007 is prime. Compute $\left(\frac{2024}{10007}\right)$ with @alg:rcp-jacobi, and list the pairs $(a, n)$ of each round. Is 2024 a square modulo 10007?
:::

::: exercise exr:rcp-jacobi-21 {level=2}
List the units $a$ modulo 21 with $\left(\frac{a}{21}\right) = 1$, and the units that are squares modulo 21. Which units are in the first list but not in the second?
:::

::: exercise exr:rcp-8k3 {level=2}
Let $p_1, \dots, p_r$ be primes $\equiv 3 \pmod 8$ and let $N = (p_1 \cdots p_r)^2 + 2$. Show that each prime factor $q$ of $N$ has $\left(\frac{-2}{q}\right) = 1$, so $q \equiv 1$ or $3 \pmod 8$. Deduce that there are infinitely many primes $\equiv 3 \pmod 8$.
:::

::: exercise exr:rcp-5k4 {level=2}
Let $n \geq 2$ and $N = 5 (n!)^2 - 1$. Show that each prime factor $q$ of $N$ has $\left(\frac{5}{q}\right) = 1$, so $q \equiv \pm 1 \pmod 5$. Deduce that some prime factor of $N$ is $\equiv 4 \pmod 5$ and exceeds $n$, and that there are infinitely many primes $\equiv 4 \pmod 5$.
:::

::: exercise exr:rcp-test-pairs {level=2 compute=true}
Write a program that checks quadratic reciprocity for all pairs of distinct odd primes below 1000, with Euler's criterion for each symbol. How many pairs have $p \equiv q \equiv 3 \pmod 4$? Compare your program with the test in `examples/T1/qres/jacobi_test.go`.
:::

::: exercise exr:rcp-gauss-square-direct {level=3}
This exercise proves $g^2 = \left(\frac{-1}{p}\right) p$ with complex numbers. Let $g_b = \sum_a \left(\frac{a}{p}\right) \zeta^{ab}$, so $g_b = \left(\frac{b}{p}\right) g$ by @prop:rcp-shift.

1. Show that $g_b g_{-b} = \left(\frac{-1}{p}\right) g^2$ for $1 \leq b \leq p - 1$.
2. Expand $\sum_{b=1}^{p-1} g_b g_{-b}$ as a sum over $a$, $c$ and $b$, and sum over $b$ first.
3. Deduce that $(p - 1) \left(\frac{-1}{p}\right) g^2 = p (p - 1)$.
:::

::: exercise exr:rcp-squares-count {level=3}
Let $p$ and $q$ be distinct odd primes, and let $N$ be the number of solutions $(x_1, \dots, x_q)$ modulo $p$ of $x_1^2 + \dots + x_q^2 \equiv 1 \pmod p$. Take as given that $N = p^{q-1} + p^{(q-1)/2} \left(\frac{(-1)^{(q-1)/2}}{p}\right)$.

1. A cyclic shift of the coordinates takes solutions to solutions. Show that $N \equiv 1 + \left(\frac{q}{p}\right) \pmod q$.
2. Reduce the formula for $N$ modulo $q$ with Euler's criterion, and deduce quadratic reciprocity.
:::

::: exercise exr:rcp-fermat-divisors {level=3}
Let $m \geq 2$ and let $q$ be a prime factor of $F_m = 2^{2^m} + 1$. Show that $q \equiv 1 \pmod{2^{m+2}}$. Check this for $641 \mid F_5$, and say which trial divisors of $F_5$ are left below 700.
:::

::: exercise exr:rcp-composite-test {level=3}
Let $n > 1$ be odd and not a square. Show that some unit $a$ modulo $n$ has $\left(\frac{a}{n}\right) = -1$. Hint: a prime $p$ divides $n$ to an odd power.
:::

::: exercise exr:rcp-eisenstein-even {level=4 source=eisenstein1844}
Eisenstein's note uses the even numbers $u = 2, 4, \dots, p - 1$. Let $p$ be an odd prime and $p \nmid a$, where $a$ may be even. Write $au = p \lfloor au/p \rfloor + r_u$.

1. Show that the numbers $(-1)^{r_u} r_u$ are congruent modulo $p$ to the even numbers $2, 4, \dots, p - 1$ in some order.
2. Deduce that $\left(\frac{a}{p}\right) = (-1)^{\sum_u r_u}$, and then that $\left(\frac{a}{p}\right) = (-1)^{\sum_u \lfloor au/p \rfloor}$.
3. Check the formula for $a = 2$ and $p = 7$.
:::

::: exercise exr:rcp-rousseau {level=4 source=rousseau1991}
Rousseau's proof compares two sets of units modulo $pq$ that each hold one of $x$ and $-x$ for every unit $x$. By the Chinese remainder theorem, a unit modulo $pq$ is a pair of units modulo $p$ and $q$.

1. Let $T$ be the pairs $(a, b)$ with $1 \leq a \leq p - 1$ and $1 \leq b \leq (q - 1)/2$. Show that the product of $T$ is $\left((-1)^{(q-1)/2}, (-1)^{\frac{p-1}{2} \cdot \frac{q+1}{2}}\right)$.
2. Let $S$ be the units $x$ modulo $pq$ with $1 \leq x \leq (pq - 1)/2$. Show that the product of $S$ is $\equiv (-1)^{(q-1)/2} \left(\frac{q}{p}\right) \pmod p$ and $\equiv (-1)^{(p-1)/2} \left(\frac{p}{q}\right) \pmod q$.
3. The products of $S$ and $T$ agree up to one common sign. Deduce quadratic reciprocity.
:::

::: exercise exr:rcp-lemmermeyer {level=4 source=lemmermeyer2000}
Lemmermeyer's book lists the known proofs of quadratic reciprocity. Sort Gauss's eight proofs by method, and say which of them this chapter follows.
:::
