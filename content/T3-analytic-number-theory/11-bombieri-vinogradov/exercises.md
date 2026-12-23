---
title: Exercises
---

::: exercise exr:anbv-trivial {level=1}
Let $x \ge 3$ and $Q \le \sqrt x$.

1. Count the terms in each class, and show that $\sum_{q \le Q} E^*(x, q) = O(x \log^2 x)$.
2. Use @thm:anls-brun-titchmarsh, and show that the sum is $O(x \log x)$. How much must @thm:anbv-bombieri-vinogradov save?
:::

::: exercise exr:anbv-from-grh {level=1}
Show that the generalized Riemann hypothesis implies @eq:anbv-bombieri-vinogradov with $B = A + 2$ and an absolute constant.
:::

::: exercise exr:anbv-totient-sum {level=1}
Show that $\sum_{q \le Q} \frac{1}{\varphi(q)} = O(\log Q)$ for $Q \ge 2$ by an Euler product over the primes $p \le Q$ and Mertens' formula. Do not use @lem:anbv-phi-sum.
:::

::: exercise exr:anbv-zeta-product {level=1}
Show that $\prod_p \big( 1 + \frac{1}{p(p - 1)} \big) = \frac{\zeta(2) \zeta(3)}{\zeta(6)}$, and compute the product over $p \le 7$.
:::

::: exercise exr:anbv-theta-cost {level=2}
1. Count the prime powers, and show that $0 \le \psi(y; q, a) - \theta(y; q, a) = O(\sqrt x \log x)$ for $2 \le y \le x$ and all $q$ and $a$. Where can you save the logarithm?
2. Why is this difference for $q = 8$ and $a = 1$ almost as large as for $q = 1$? What is it approximately for $q = 8$ and $a = 3$?
:::

::: exercise exr:anbv-abel {level=2}
Let $f(q) \ge 0$ and $F(t) = \sum_{q \le t} \frac{q}{\varphi(q)} f(q)$. Write $\sum_{R < q \le Q} \frac{f(q)}{\varphi(q)}$ with $F$ and an integral. Deduce @eq:anbv-large-conductors from @thm:anbv-vaughan-mean without blocks.
:::

::: exercise exr:anbv-sieve-weight {level=2}
1. Let $q$ be squarefree. How many pairs $(d, d')$ of positive integers have the least common multiple $q$?
2. Let $A > 0$ and $B = 2A + 15$. Show that $\sum_{q \le Q} \mu(q)^2 3^{\omega(q)} E^*(x, q) = O_A\big( x (\log x)^{-A} \big)$ for $x \ge 3$ and $Q \le \sqrt x \, (\log x)^{-B}$.
:::

::: exercise exr:anbv-squarefree-shift {level=2}
Show by @thm:anbv-bombieri-vinogradov that the number of primes $p \le x$ with squarefree $p - 1$ is $\operatorname{li}(x) \prod_p \big( 1 - \frac{1}{p(p - 1)} \big) + O_A\big( x (\log x)^{-A} \big)$. Which moduli occur?
:::

::: exercise exr:anbv-omega-shift {level=2}
Show that $\sum_{p \le x} \omega(p - 1) = \pi(x) \log\log x + O(\pi(x))$ for $x \ge 3$. Prime factors above $x^{1/3}$ need no theorem.
:::

::: exercise exr:anbv-phi-shift {level=2}
Show that for every $A > 0$ and $x \ge 3$
$$ \sum_{p \le x} \frac{\varphi(p - 1)}{p - 1} = \operatorname{li}(x) \prod_p \Big( 1 - \frac{1}{p(p - 1)} \Big) + O_A\Big( \frac{x}{(\log x)^A} \Big) . $$
:::

::: exercise exr:anbv-almost-all {level=2}
Let $A \ge 1$, $x \ge 3$ and $Q \le \sqrt x \, (\log x)^{-2A - 5}$. Show that $E^*(x, q) \le \frac{x}{\varphi(q) (\log x)^A}$ for all $q \le Q$ with at most $O_A\big( Q (\log x)^{-A} \big)$ exceptions.
:::

::: exercise exr:anbv-fixed-class {level=2}
Suppose that you need the sum in @thm:anbv-bombieri-vinogradov only for $a = 1$. Go through the proof. Which step gets easier? Where does the maximum over $a$ disappear, and why does it cost nothing there?
:::

::: exercise exr:anbv-least-prime {level=3}
Let $P(q)$ be the least number such that each class prime to $q$ contains a prime $p \le P(q)$. Show that there is a $B$ with $P(q) \le q^2 (\log q)^B$ for all $q \le Q$ with at most $O\big( \frac{Q}{\log^2 Q} \big)$ exceptions. Use @exr:anbv-almost-all with $A = 2$ for $q$ between $Q_1$ and $2Q_1$.
:::

::: exercise exr:anbv-prime-plus-product {level=3}
Let $R(n)$ be the number of ways to write $n = p + ab$ with a prime $p$ and integers $a, b \ge 1$. Show that for $n \ge 16$
$$ R(n) = C(n) \, n + O\Big( \frac{n (\log\log n)^2}{\log n} \Big) , \qquad C(n) = \prod_{p \nmid n} \Big( 1 + \frac{1}{p(p - 1)} \Big) \prod_{p \mid n} \Big( 1 - \frac1p \Big) . $$
Where does the proof use the maximum over $y$ in @cor:anbv-pi-form?
:::

::: exercise exr:anbv-bdh-asymptotic {level=3}
Let $V(x)$ be the left side of @eq:anbv-bdh for $Q = x$. Show that $V(x) = x^2 \log x + O(x^2 \log\log x)$ for $x \ge 10$ in these steps.

1. Multiply out the square. Show that $V(x)$ is $\sum \Lambda(m) \Lambda(n)$ over $q \le x$ and $m, n \le x$ with $m \equiv n \pmod q$ and $\gcd(mn, q) = 1$, minus $C x^2 \log x$, up to $O(x^2)$.
2. Show that the terms with $m = n$ give $x^2 \log x + O(x^2)$.
3. Show that the terms with $m \ne n$ give $2 \sum_{m < n} \Lambda(m) \Lambda(n) \tau(n - m)$, up to $O(x)$.
4. Evaluate this sum by the method of @thm:anbv-titchmarsh for each $m$.
:::

::: exercise exr:anbv-gallagher {level=4 source=gallagher1968}
Gallagher's note proves the theorem without zeros and without Vaughan's identity.

1. Let $L = L(s, \chi)$, and let $G$ be any function. Check that $\frac{L'}{L} = \frac{L'}{L} (1 - LG)^2 + 2L'G - L' L G^2$.
2. Let $x \ge 3$, $1 \le z \le x$ and $G(s, \chi) = \sum_{n \le z} \mu(n) \chi(n) n^{-s}$. Show that for $\operatorname{Re} s = 1 + \frac{1}{\log x}$ and $R \ge 1$
$$ \sum_{r \le R} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, |1 - L(s, \chi) G(s, \chi)|^2 = O\Big( \Big( 1 + \frac{R^2}{z} \Big) \log^5 x \Big) . $$
3. Read the note. On which line does he integrate each of the three parts, and which mean values does he need there? Compare with the four sums of Section 11.3.
:::

::: exercise exr:anbv-compute {level=2 compute=true}
Make the table of Section 11.1 for $x = 10^7$ and $Q = 10, 100, 1000, 3162$. Compare the shares with those for $x = 10^6$.
:::

::: exercise exr:anbv-lean {level=2 lean=true}
State and prove the first bound of @lem:anbv-reduction in Lean. Let $\chi$ be a Dirichlet character modulo $q \ge 1$. The sums $\sum_{n \le N} \Lambda(n) \chi(n)$ and $\sum_{n \le N} \Lambda(n) \chi^*(n)$ differ by at most the sum of $\Lambda(n)$ over the $n \le N$ that are not prime to $q$.
:::

## Talk about it

- "On average over $q$" can hide one bad modulus. Which applications would a bad modulus disturb, and which not?
- The generalized Riemann hypothesis and the theorem reach the same exponent $\frac12$ for the sum of the errors. What does each of them say that the other does not?
- Project: compute the errors for $a = 1$ only, for moduli beyond $\sqrt x$. How does the sum grow in comparison with the sum of the largest errors?
