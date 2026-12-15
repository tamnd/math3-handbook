---
title: Exercises
---

::: exercise exr:qres-list {level=1}
List the quadratic residues modulo 11, 19 and 23, and check that each list has $(p - 1)/2$ members. For which of these primes is $-1$ a residue?
:::

::: exercise exr:qres-euler-compute {level=1}
Use Euler's criterion to compute $\left(\frac{3}{17}\right)$, $\left(\frac{5}{19}\right)$, $\left(\frac{6}{23}\right)$ and $\left(\frac{-2}{13}\right)$. Compute each power by repeated squaring.
:::

::: exercise exr:qres-solve-11 {level=1}
Solve $x^2 \equiv 5 \pmod{11}$ with @prop:qres-root-3-mod-4. Show that $x^2 \equiv 7 \pmod{11}$ has no solution.
:::

::: exercise exr:qres-gauss-count {level=1}
Use Gauss's lemma to compute $\left(\frac{3}{13}\right)$ and $\left(\frac{7}{13}\right)$. Give the number $\mu$ in each case.
:::

::: exercise exr:qres-three-table {level=2}
From @fig:qres-pattern or from a table, find the primes $5 \leq p < 50$ with $\left(\frac{3}{p}\right) = 1$. Guess a rule in terms of $p$ modulo 12. Chapter 4 proves the rule.
:::

::: exercise exr:qres-8k7 {level=2}
Let $p_1, \dots, p_r$ be primes $\equiv 7 \pmod 8$, and let $N = (p_1 \cdots p_r)^2 - 2$. Show that every prime factor $q$ of $N$ has $q \equiv \pm 1 \pmod 8$, and that at least one has $q \equiv 7 \pmod 8$. Deduce that there are infinitely many primes $\equiv 7 \pmod 8$.
:::

::: exercise exr:qres-product {level=2}
Let $p$ be an odd prime. Show that the product of the quadratic residues among $1, \dots, p - 1$ is $\equiv (-1)^{(p+1)/2} \pmod p$. What is the product of the nonresidues? Check both for $p = 7$ and $p = 13$.
:::

::: exercise exr:qres-lift-7 {level=2}
Solve $x^2 \equiv 2 \pmod 7$, and lift the solutions to $x^2 \equiv 2 \pmod{49}$ and $x^2 \equiv 2 \pmod{343}$ as in @sec:qres-mod-n.
:::

::: exercise exr:qres-quadratic-congruence {level=2}
Solve $2x^2 + 3x + 4 \equiv 0 \pmod{13}$ by completing the square. Find the number of solutions of $x^2 \equiv 49 \pmod{120}$ with @prop:qres-mod-n-count.
:::

::: exercise exr:qres-three-by-gauss {level=3}
Let $p > 3$ be a prime. Show that the number $\mu$ of Gauss's lemma for $a = 3$ is $\lfloor p/3 \rfloor - \lfloor p/6 \rfloor$. Deduce that $\left(\frac{3}{p}\right) = 1$ exactly when $p \equiv \pm 1 \pmod{12}$.
:::

::: exercise exr:qres-minus-three {level=3}
Let $p > 3$ be a prime.

1. Show that $\left(\frac{-3}{p}\right) = 1$ exactly when there is a unit $x$ of order 3 modulo $p$. Use $(2x + 1)^2 = 4(x^2 + x + 1) - 3$.
2. Deduce that $\left(\frac{-3}{p}\right) = 1$ exactly when $p \equiv 1 \pmod 6$.
3. With $N = (2 p_1 \cdots p_r)^2 + 3$, show that there are infinitely many primes $\equiv 1 \pmod 6$.
:::

::: exercise exr:qres-consecutive {level=3}
Let $p$ be an odd prime. Show that the number of $a$ with $1 \leq a \leq p - 2$ such that $a$ and $a + 1$ are both residues is $\bigl(p - 4 - \left(\frac{-1}{p}\right)\bigr)/4$. Start from the sum of $\bigl(1 + \left(\frac{a}{p}\right)\bigr)\bigl(1 + \left(\frac{a+1}{p}\right)\bigr)$, and use @prop:qres-quadratic-sum for $\sum_a \left(\frac{a(a+1)}{p}\right)$.
:::

::: exercise exr:qres-five-mod-eight {level=3}
Let $p \equiv 5 \pmod 8$ be a prime and $a$ a residue modulo $p$. Show that $a^{(p-1)/4} \equiv \pm 1$. If it is $+1$, show that $x = a^{(p+3)/8}$ solves $x^2 \equiv a$. If it is $-1$, show that $x = 2a (4a)^{(p-5)/8}$ does, with $\left(\frac{2}{p}\right) = -1$. Solve $x^2 \equiv 10 \pmod{13}$ in this way.
:::

::: exercise exr:qres-mod-n-count {level=3}
Let $n > 2$. Show that $x^2 \equiv 1 \pmod n$ has exactly two solutions if and only if $n$ is 4, $p^k$ or $2 p^k$ with $p$ an odd prime. Compare with the list of moduli that have a primitive root in Chapter 2.
:::

::: exercise exr:qres-gauss-two {level=4 source=gauss1801}
Gauss did not have Gauss's lemma when he first proved that 2 is a nonresidue modulo the primes $p \equiv \pm 3 \pmod 8$ [@gauss1801]. He used an argument of the following kind. Suppose that $p$ is the least prime $\equiv \pm 3 \pmod 8$ for which 2 is a residue.

1. Show that $x^2 - 2 = pm$ for an odd $x$ with $0 < x < p$ and some $0 < m < p$.
2. Show that $m \equiv \pm 3 \pmod 8$ and that $m$ has a prime factor $q \equiv \pm 3 \pmod 8$ with $q < p$.
3. Conclude that 2 is a residue modulo $q$, against the choice of $p$.
:::

::: exercise exr:qres-burgess {level=4 source=burgess1957}
This exercise explains the idea behind the bounds of Vinogradov and Burgess.

1. Let $y < n_p$. Show that every number below $p$ whose prime factors are all at most $y$ is a residue.
2. For $p = 366791$, every prime up to 41 is a residue. Count the numbers below $p$ whose prime factors are all at most 41, and compare with the $(p - 1)/2$ residues.
3. Assume two facts: $\bigl| \sum_{n \leq x} \left(\frac{n}{p}\right) \bigr| < \sqrt{p} \ln p$ (the Pólya-Vinogradov inequality), and the number of $n \leq x$ with a prime factor in $(x^{1/u}, x]$ is about $x \ln u$ for $1 \leq u \leq 2$. Let $n_p > x^{1/u}$ with $u < \sqrt{e}$. Show that $\sum_{n \leq x} \left(\frac{n}{p}\right)$ is at least about $(1 - 2 \ln u) x$. Deduce Vinogradov's bound: $n_p < p^{c}$ for each $c > 1/(2\sqrt{e})$ and large $p$.
:::

::: exercise exr:qres-least-nonresidue-compute {level=2 compute=true}
With the function `LeastNonresidue` of `qres`, compute $n_p$ for each odd prime $p < 10^6$. Which prime has the largest $n_p$? List the primes at which $n_p$ sets a new record. For which fraction of the primes is $n_p = 2$, and what is the mean of $n_p$? Compare the largest value with $\sqrt{p} + 1$ and with $2 (\ln p)^2$.
:::
