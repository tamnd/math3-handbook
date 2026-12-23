---
title: The hypothesis on average
---

We begin with $x = 100$. There are 25 primes up to 100, and $\operatorname{li}(100) = 29.08$.

| $q$ | Primes in the classes prime to $q$ | $\frac{\operatorname{li}(100)}{\varphi(q)}$ | Largest error |
| --- | --- | --- | --- |
| 1 | 25 | 29.08 | 4.08 |
| 2 | 24 | 29.08 | 5.08 |
| 3 | 11, 13 | 14.54 | 3.54 |
| 4 | 11, 13 | 14.54 | 3.54 |
| 5 | 5, 7, 7, 5 | 7.27 | 2.27 |

The largest errors of these five moduli add up to 18.51. That is most of the 25 primes, so $x = 100$ is too small to show anything.

## The same table for a million

Now let $x = 10^6$. For each $q \le Q$ we take the largest error over the classes, and we add these numbers.

| $Q$ | Sum of the largest errors for $q \le Q$ | Share of $\pi(x) = 78498$ |
| --- | --- | --- |
| 10 | 875 | 1.1 percent |
| 100 | 4612 | 5.9 percent |
| 316 | 11237 | 14.3 percent |
| 1000 | 27510 | 35.0 percent |

One thousand moduli together have an error of about a third of the number of primes. For comparison, the expected numbers $\frac{\operatorname{li}(x)}{\varphi(q)}$ of these moduli add up to $13.4 \operatorname{li}(x)$.

The marks in @fig:anbv-opening have a reason. An error in a class is a mean over $\varphi(q)$ characters, and under the hypothesis one character contributes about $\frac{\sqrt x}{\varphi(q)}$. For $q > 90$ all dots lie above the marks, because the contributions of many characters add up. If they add like random numbers, then the error in a class has a size of at most about $\sqrt{\pi(x) / \varphi(q)}$. This is 44 for $q = 100$.

## One modulus and many moduli

For $y \ge 1$ and $\gcd(a, q) = 1$ let
$$ E(y; q, a) = \psi(y; q, a) - \frac{y}{\varphi(q)} , \qquad E^*(x, q) = \max_{1 \le y \le x} \ \max_{\gcd(a, q) = 1} |E(y; q, a)| . $$ {#eq:anbv-error}
Here $y$ is real, and a maximum over $y$ means the least upper bound. We weight a prime power $p^j$ with $\log p$, as in Chapter 8, because $\psi$ fits to characters. Section 11.5 goes back to $\pi$.

What do we know about $E^*(x, q)$ for one modulus? The theorem of Siegel and Walfisz gives a good bound, but only for $q \le (\log x)^A$. For $x = 10^{20}$ and $A = 2$ this ends at $q = 2120$, and $\sqrt x$ is $10^{10}$. The generalized Riemann hypothesis gives $E(y; q, a) = O(\sqrt y \log^2 y)$ for all $q \le y$ (@cor:anxf-grh-progressions). For $q > y$ a class contains at most one $n \le y$, and $\frac{y}{\varphi(q)} \le \frac{q}{\varphi(q)} = O(\log 2q)$. Then
$$ \sum_{q \le Q} E^*(x, q) = O\big( Q \sqrt x \, \log^2 x \big) \qquad (1 \le Q \le x, \ x \ge 2) . $$ {#eq:anbv-under-grh}
This is less than $\frac{x}{(\log x)^A}$ for $Q$ up to $\sqrt x$ divided by a power of $\log x$. We quote the hypothesis only for this comparison.

**The goal** is the last conclusion without the hypothesis. For each $A > 0$ we look for a $B$ such that
$$ \sum_{q \le Q} E^*(x, q) = O_A\Big( \frac{x}{(\log x)^A} \Big) \qquad \text{for } Q = \frac{\sqrt x}{(\log x)^B} . $$ {#eq:anbv-goal}
A single modulus $q$ near $Q$ may then still have a large error, but few moduli can.

## Who needs only the sum?

How often does $d$ divide $p - 1$? For $p \le x$ the answer is $\pi(x; d, 1)$. A question about all divisors of all numbers $p - 1$ is a question about the sum of $\pi(x; d, 1)$ over $d$, and there the errors for different $d$ are added. Section 11.7 answers it in this way. A sieve for the numbers $p + 2$ removes the multiples of many $d$, and its error is again a sum over $d$. In neither case do we care which $d$ has the largest error.

::: check chk:anbv-opening
1. Find the largest error for $x = 100$ and $q = 6$.
2. Let $e(a) = \pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)}$. Show that the numbers $e(a)$ over the classes prime to $q$ add up to $\pi(x) - \operatorname{li}(x) - \#\{ p \le x : p \mid q \}$.
:::
