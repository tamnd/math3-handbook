---
title: Characters
---

The points $\frac aq$ belong to classes modulo $q$, and so do characters. A Gauss sum moves the inequality from one side to the other.

## From fractions to characters

::: theorem thm:anls-multiplicative (Large sieve for characters)
For every integer $Q \ge 1$ and all complex $a_n$ we have
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, \Big| \sum_{n = M + 1}^{M + N} a_n \chi(n) \Big|^2 \le (N + Q^2) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$ {#eq:anls-multiplicative}
:::

This is the **large sieve for characters**. For $q = 1$ the only character is $\chi = 1$. It is primitive, and its term is $|\sum a_n|^2$. For $q = 2$ there is no primitive character.

::: proof
Let $\chi$ be a primitive character modulo $q$, and $g(\overline\chi)$ the Gauss sum. By @eq:anch-chi-expansion we have
$$ \chi(n) = \frac1{g(\overline\chi)} \sum_{a \bmod q} \overline\chi(a) \, e\Big(\frac{an}q\Big) \quad\text{for all integers } n . $$
This holds also for $\gcd(n, q) > 1$, when both sides are 0. Here we need that $\chi$ is primitive. Multiply by $a_n$ and sum:
$$ \sum_n a_n \chi(n) = \frac1{g(\overline\chi)} \sum_{a \bmod q} \overline\chi(a) \, S\Big(\frac aq\Big) . $$
Since $|g(\overline\chi)|^2 = q$ (@thm:anch-gauss-sum), it follows that
$$ q \, {\sum_{\chi \bmod q}}^{\!\!*} \, \Big| \sum_n a_n \chi(n) \Big|^2 \le \sum_{\chi \bmod q} \Big| \sum_{a \bmod q} \overline\chi(a) \, S\Big(\frac aq\Big) \Big|^2 = \varphi(q) {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 . $$
In the middle we added the terms of the other characters, which are not negative. The last step multiplies out the square and uses the orthogonality of all characters modulo $q$ (@thm:anch-orthogonality). Divide by $\varphi(q)$, sum over $q \le Q$, and use @cor:anls-farey.
:::

::: example
Take $Q = 3$ and $1 \le n \le 3$. The primitive characters are 1 and $\chi_3$, with $\chi_3(1) = 1$, $\chi_3(2) = -1$ and $\chi_3(3) = 0$. The theorem says
$$ |a_1 + a_2 + a_3|^2 + \tfrac32 |a_1 - a_2|^2 \le 12 \big(|a_1|^2 + |a_2|^2 + |a_3|^2\big) . $$
For $a_1 = a_2 = a_3 = 1$ the left side is 9, and for $a_1 = 1$, $a_2 = -1$, $a_3 = 0$ it is 6. The right sides are 36 and 24.
:::

## What the inequality says

There are about a constant times $Q^2$ primitive characters with moduli up to $Q$. The sum over $q$ therefore has about $Q^2$ squares. If $N \le Q^2$, then the theorem says that the mean of $\big|\sum a_n \chi(n)\big|^2$ is at most a constant times $\sum |a_n|^2$. This is the size of a sum with random signs. For a single character we can prove much less.

Here is the case of primes. Let $a_n = \Lambda(n)$ for $n \le x$, and let $\psi(x, \chi) = \sum_{n \le x} \Lambda(n) \chi(n)$. Since $\sum_{n \le x} \Lambda(n)^2 \le \log x \sum_{n \le x} \Lambda(n) = O(x \log x)$, the theorem gives for $Q \ge \sqrt x$
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, |\psi(x, \chi)|^2 = O(Q^2 x \log x) $$
with an absolute constant. So for most characters $\psi(x, \chi)$ has at most the size $\sqrt{x \log x}$, up to a constant. The generalized Riemann hypothesis gives a bound of the shape $\sqrt x \, \log^2(qx)$ for each character. The large sieve gives such a bound on the average, without a hypothesis. For $Q$ much smaller than $\sqrt x$ this direct use is too weak, and Chapter 11 needs the bilinear form of Section 10.8.

The numbers of @sec:anls-opening behave in the same way. For $N = 100$, $Q = 10$ and the random signs of the table there, the left side of @eq:anls-multiplicative is $20.1 \sum |a_n|^2$, and the theorem permits $200 \sum |a_n|^2$.

The weight $\frac q{\varphi(q)} \ge 1$ may be left out. It is small on the average, but the proof gives it for nothing, and in Chapter 11 it is useful.

*Why primitive characters?* A character modulo $q$ that is induced by $\chi$ modulo $d$ gives almost the same sum as $\chi$. Take $a_n = 1$ for the $K$ primes in $(\sqrt N, N]$ and $a_n = 0$ otherwise, and $Q = \sqrt N$. Each principal character modulo $q \le Q$ gives the term $K^2$, so together they give at least $QK^2$. The right side of @eq:anls-multiplicative is $2NK$. This is smaller for large $N$, because $K$ is about $\frac N{\log N}$. So the inequality is false for all characters together. For one modulus $q$ and all its characters there is another inequality (@exr:anls-one-modulus).

::: check chk:anls-characters
1. Write the left side of @eq:anls-multiplicative for $Q = 4$.
2. Where does the proof fail for a principal character modulo $q > 1$?
:::
