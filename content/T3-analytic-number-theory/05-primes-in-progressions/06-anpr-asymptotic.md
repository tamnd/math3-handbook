---
title: The prime number theorem in progressions
---

Up to $10^6$ the four odd classes modulo 8 have 19 552, 19 653, 19 623 and 19 669 primes. A quarter of $\operatorname{li}(10^6)$ is $19\,656.6$. So the shares are nearly equal, and @fig:anpr-counts shows the small differences.

::: figure fig:anpr-counts {fig=t3-anpr-counts width=0.95}
The difference $\pi(x; 8, a) - \frac14 \pi(x)$ for $x \le 10^5$ and $a = 1$ (solid), $3$ (dashed), $5$ (dotted) and $7$ (dash-dotted). Each class has about 2 400 primes at the right end, and the differences stay below 40.
:::

In Chapter 3 the prime number theorem followed from one fact: $\zeta(s)$ has no zero on the line $\sigma = 1$. For a class modulo $q$ we need this for all $L(s, \chi)$ together.

::: theorem thm:anpr-line (No zeros on the line)
Let $\chi$ be a character modulo $q$.

1. If $\chi \ne \chi_0$, then $L(1 + it, \chi) \ne 0$ for all real $t$.
2. If $\chi = \chi_0$, then $L(1 + it, \chi_0) \ne 0$ for all real $t \ne 0$, and $L(s, \chi_0)$ has a simple pole at $s = 1$.
:::

::: proof
*The principal character.* Here $L(s, \chi_0) = \zeta(s) \prod_{p \mid q} (1 - p^{-s})$. For $\sigma = 1$ we have $|p^{-s}| = \frac1p < 1$, so no factor of the finite product is 0. By @thm:gz-no-zeros-line, $\zeta(1 + it) \ne 0$ for $t \ne 0$. The pole is part of @prop:anch-continuation.

*The case $\chi \ne \chi_0$ and $t = 0$.* This is @thm:anpr-nonvanishing.

*The case $\chi \ne \chi_0$ and $t \ne 0$.* Let $\sigma > 1$. If $p \nmid q$, write $\chi(p)^k p^{-ikt} = e^{i\alpha}$ with a real $\alpha$ that depends on $p$ and $k$. Take the real parts of @eq:anpr-log-l for $\chi_0$ at $\sigma$, for $\chi$ at $\sigma + it$ and for $\chi^2$ at $\sigma + 2it$, with the weights 3, 4 and 1:
$$ \log \big| L(\sigma, \chi_0)^3 \, L(\sigma + it, \chi)^4 \, L(\sigma + 2it, \chi^2) \big| = \sum_{p \nmid q} \sum_{k \ge 1} \frac{3 + 4 \cos \alpha + \cos 2\alpha}{k \, p^{k\sigma}} \ge 0 , $$ {#eq:anpr-three-four-one}
because $3 + 4 \cos \alpha + \cos 2\alpha = 2 (1 + \cos \alpha)^2$. So the product is at least 1 in absolute value.

Suppose that $L(1 + it, \chi) = 0$. Then $|L(\sigma + it, \chi)| \le C (\sigma - 1)$ for $1 < \sigma \le 2$. Also $L(\sigma, \chi_0) \le \zeta(\sigma) \le \frac{2}{\sigma - 1}$. The third factor stays bounded for $\sigma \to 1$: if $\chi^2 \ne \chi_0$, then $L(s, \chi^2)$ is holomorphic for $\sigma > 0$. If $\chi^2 = \chi_0$, the only pole is at $s = 1$, and $1 + 2it$ is another point because $t \ne 0$. So the product is $O\big( (\sigma - 1)^{4 - 3} \big)$ and tends to 0. This contradicts @eq:anpr-three-four-one.
:::

For $t = 0$ and a real $\chi$ the argument fails, since $\chi^2 = \chi_0$ has its pole at the point $1 + 2it = 1$. The product would then have three poles and one more against four zeros. So Section 5.4 was necessary, and the line needs nothing else.

::: theorem thm:anpr-prime-number (The prime number theorem for a class)
Let $q \ge 1$ and $\gcd(a, q) = 1$. For $x \to \infty$
$$ \psi(x; q, a) \sim \frac{x}{\varphi(q)} , \qquad \theta(x; q, a) \sim \frac{x}{\varphi(q)} , \qquad \pi(x; q, a) \sim \frac{\operatorname{li}(x)}{\varphi(q)} . $$ {#eq:anpr-prime-number}
So $\frac{\pi(x; q, a)}{\pi(x)} \to \frac{1}{\varphi(q)}$.
:::

This is the [[prime-number-theorem-progressions|**prime number theorem for arithmetic progressions**]].

::: proof
*Step 1: the series.* Let $a_n = \Lambda(n)$ if $n \equiv a \pmod q$, and $a_n = 0$ if not. Then $a_n \ge 0$, and $A(x) = \psi(x; q, a) \le \psi(x) \le 4x$ by @eq:anpt-psi-bound. For $\sigma > 1$ the derivative of @eq:anpr-log-l is $\frac{L'(s, \chi)}{L(s, \chi)} = -\sum \chi(n) \Lambda(n) n^{-s}$. By @eq:anch-class-sum
$$ F(s) = \sum_{n = 1}^\infty \frac{a_n}{n^s} = -\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \, \frac{L'(s, \chi)}{L(s, \chi)} . $$ {#eq:anpr-class-series}

*Step 2: the line $\sigma = 1$.* Let $\chi \ne \chi_0$. The set of $s$ with $\sigma > 0$ and $L(s, \chi) \ne 0$ is open, and it contains all $s$ with $\sigma \ge 1$ by @thm:anpr-line. On this set the quotient is holomorphic. For $\chi_0$ the function $g(s) = (s - 1) L(s, \chi_0)$ is holomorphic for $\sigma > 0$ and has no zero with $\sigma \ge 1$. So $-\frac{L'(s, \chi_0)}{L(s, \chi_0)} = \frac{1}{s - 1} - \frac{g'(s)}{g(s)}$, with a simple pole at 1 and the residue 1. Together, $F(s) - \frac{1}{\varphi(q)} \cdot \frac{1}{s - 1}$ is holomorphic on an open set that contains all $s$ with $\sigma \ge 1$.

*Step 3: the Tauberian theorem.* By @thm:anpt-tauberian (b) with $c = \frac{1}{\varphi(q)}$ we get $\psi(x; q, a) \sim \frac{x}{\varphi(q)}$.

*Step 4: from $\psi$ to $\pi$.* The prime powers $p^k$ with $k \ge 2$ contribute at most $\psi(x) - \theta(x) \le 8 \sqrt x$ (@eq:anpt-psi-theta). So $\theta(x; q, a) \sim \frac{x}{\varphi(q)}$. By partial summation
$$ \pi(x; q, a) = \frac{\theta(x; q, a)}{\log x} + \int_2^x \frac{\theta(t; q, a)}{t \log^2 t} \, dt . $$
Since $\theta(t; q, a) \le 4t$, the integral is at most $4 \int_2^x \frac{dt}{\log^2 t} = O\big( \frac{x}{\log^2 x} \big)$. So $\pi(x; q, a) \sim \frac{1}{\varphi(q)} \cdot \frac{x}{\log x} \sim \frac{\operatorname{li}(x)}{\varphi(q)}$.
:::

The theorem is a statement for one fixed $q$ and $x \to \infty$. It says nothing about the size of $x$ that one needs for a given $q$. For $q = 10^6$ and $x = 10^6$ each class has at most one number up to $x$, and most classes have no prime. The dependence on $q$ is the subject of Chapter 8, and it brings back the lower bound of Section 5.4.

::: example ex:anpr-half (The digits of primes)
Take $q = 10^k$. A prime $p > 5$ can end with each of the $\varphi(10^k) = 4 \cdot 10^{k - 1}$ blocks of $k$ digits whose last digit is 1, 3, 7 or 9. By the theorem all blocks have the same share in the limit. So about one prime in 400 ends with 2027. The first digits behave in another way, and @exr:anpr-first-digits treats them.
:::

::: check chk:anpr-asymptotic
1. What does @eq:anpr-three-four-one say for $\chi = \chi_0$ and $t \ne 0$?
2. Find the limit of $\frac{\psi(x; q, a)}{x}$ if $\gcd(a, q) > 1$.
3. Which share of the primes has the last digit 1 or 9?
:::
