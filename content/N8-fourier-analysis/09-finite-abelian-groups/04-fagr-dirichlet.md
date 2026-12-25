---
title: Dirichlet characters
---

Do infinitely many primes end in the digit $7$? Dirichlet needed a way to select the primes in one residue class from a sum over all primes.

Let $q \ge 1$. The classes $a$ modulo $q$ with $\gcd(a, q) = 1$ form the group $(\mathbb{Z}/q\mathbb{Z})^\times$ under multiplication. It has $\varphi(q)$ elements (@def:euler-phi). For $q = 1$ it is the group with one element.

::: definition def:fagr-dirichlet-character (Dirichlet character)
Let $\chi$ be a character of $(\mathbb{Z}/q\mathbb{Z})^\times$. The function on $\mathbb{Z}$, again written $\chi$, with
$$ \chi(n) = \begin{cases} \chi(n \bmod q) & \text{if } \gcd(n, q) = 1 , \\ 0 & \text{otherwise} \end{cases} $$ {#eq:fagr-dirichlet-character}
is a **Dirichlet character** modulo $q$.
:::

::: lean def:fagr-dirichlet-character
:::

A [[dirichlet-character|Dirichlet character]] has the period $q$, and $\chi(mn) = \chi(m)\chi(n)$ for all integers $m, n$: if one of them has a common factor greater than $1$ with $q$, then so does $mn$, and both sides are $0$. By @eq:fagr-dual-size there are $\varphi(q)$ Dirichlet characters modulo $q$. The one that comes from the trivial character is $\chi_0$. It has the value $1$ at the $n$ with $\gcd(n, q) = 1$ and $0$ at the others.

::: example ex:fagr-mod-five (The characters modulo 5)
The powers of $2$ modulo $5$ are $2^0 = 1$, $2^1 = 2$, $2^2 = 4$, $2^3 = 3$, and $2^4 = 1$ again. So $m \mapsto 2^m$ is an isomorphism from $\mathbb{Z}/4\mathbb{Z}$ to $(\mathbb{Z}/5\mathbb{Z})^\times$. By @prop:fagr-cyclic-characters the characters are given by $\chi_k(2^m) = i^{km}$ for $k = 0, 1, 2, 3$:

| $n \bmod 5$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $\chi_0(n)$ | $0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_1(n)$ | $0$ | $1$ | $i$ | $-i$ | $-1$ |
| $\chi_2(n)$ | $0$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_3(n)$ | $0$ | $1$ | $-i$ | $i$ | $-1$ |

The character $\chi_2$ has the value $1$ at the squares $1$ and $4$, and $-1$ at $2$ and $3$. @fig:fagr-dirichlet shows two periods.
:::

::: figure fig:fagr-dirichlet {fig=n8-fagr-dirichlet width=0.9}
The four Dirichlet characters modulo $5$ at $n = 0, \dots, 9$, built from the generator $2$ of $(\mathbb{Z}/5\mathbb{Z})^\times$, whose powers are all the units. Equal values have equal colors, and the values at the multiples of $5$ are $0$. The pattern repeats after five columns.
:::

::: proposition prop:fagr-progression (A residue class as a linear combination of characters)
Let $\gcd(a, q) = 1$. For every integer $n$
$$ \frac{1}{\varphi(q)} \sum_{\chi} \overline{\chi(a)} \, \chi(n) = \begin{cases} 1 & \text{if } n \equiv a \pmod q , \\ 0 & \text{otherwise,} \end{cases} $$ {#eq:fagr-progression}
where $\chi$ runs through the $\varphi(q)$ Dirichlet characters modulo $q$.
:::

::: proof
If $\gcd(n, q) = 1$, this is @eq:fagr-dual-orthogonality on the group $G = (\mathbb{Z}/q\mathbb{Z})^\times$, for the classes of $a$ and $n$. If $\gcd(n, q) > 1$, then all $\chi(n) = 0$, and $n \equiv a$ is impossible because $\gcd(a, q) = 1$.
:::

::: lean prop:fagr-progression
:::

For $q = 5$ and $a = 2$ the values $\overline{\chi_k(2)}$ are $1, -i, -1, i$. At $n = 2$ the sum is $\frac14(1 + 1 + 1 + 1) = 1$, and at $n = 3$ it is $\frac14(1 - 1 + 1 - 1) = 0$.

## Primes in progressions

Dirichlet's theorem says that for $\gcd(a, q) = 1$ there are infinitely many primes $p \equiv a \pmod q$ [@dirichlet1837]. We describe how the characters enter, and leave the hard step open. For real $s > 1$ the series $\sum_p p^{-s}$ over the primes converges. Multiply @eq:fagr-progression at $n = p$ by $p^{-s}$ and add over all primes. All series converge absolutely, so
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_p \frac{\chi(p)}{p^s} . $$ {#eq:fagr-prime-sum}
The term with $\chi_0$ is $\frac{1}{\varphi(q)} \sum_{p \nmid q} p^{-s}$. It tends to infinity as $s \to 1$, because $\sum_p \frac1p$ diverges by a theorem of Euler. If all other terms stay bounded, the left side tends to infinity too, and then it cannot have only finitely many terms.

For $\chi \ne \chi_0$ Dirichlet compared the inner sum with the logarithm of
$$ L(s, \chi) = \sum_{n=1}^\infty \frac{\chi(n)}{n^s} . $$ {#eq:fagr-l-series}
By orthogonality the values of $\chi$ over one period add up to $0$. So the partial sums of $\chi(n)$ are bounded, and by partial summation the series converges for all $s > 0$ to a continuous function. The sum over primes in @eq:fagr-prime-sum differs from a logarithm of $L(s, \chi)$ by a bounded amount. So it stays bounded as $s \to 1$ provided that
$$ L(1, \chi) \ne 0 \quad \text{for every } \chi \ne \chi_0 . $$ {#eq:fagr-nonvanishing}
This is the hard step. For the character $\chi_2$ modulo $5$ the value is $1 - \frac12 - \frac13 + \frac14 + \cdots = 0.4304\ldots$. The volume T1 on elementary number theory proves the case $a = 1$ of the theorem without characters, and the volume T3 on analytic number theory is the place for the proof of @eq:fagr-nonvanishing.

The $168$ primes up to $1000$ are $5$ itself and $40$, $47$, $42$, $38$ primes in the classes $1, 2, 3, 4$ modulo $5$. Up to $10^6$ the four numbers are $19617$, $19622$, $19665$ and $19593$, so the classes get nearly equal shares. For the last digit $7$ use $q = 10$ and $a = 7$.

::: check chk:fagr-dirichlet
1. How many Dirichlet characters are there modulo $12$?
2. For which $n$ is $\chi_1(n) = -1$, where $\chi_1$ is the character modulo $5$ of the table?
3. Why does @eq:fagr-progression fail when $\gcd(a, q) > 1$ and $n = a$?
:::
