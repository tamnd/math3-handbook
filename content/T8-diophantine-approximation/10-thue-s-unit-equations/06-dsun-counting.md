---
title: Counting and finding
---

## Small sets of primes

Take $K = \mathbb{Q}$ and let $S$ be the set of the first $t$ primes. We count the ordered pairs $(x, y)$ of $S$-units of $\mathbb{Q}$ with $x + y = 1$. Without denominators and negative terms, each solution becomes an equation $a + b = c$ in coprime positive integers $a \leq b$ whose prime factors lie in $S$. If $a < b$, the equation comes from exactly six pairs: $x$ is one of $\frac ac$, $\frac bc$, $\frac ca$, $\frac cb$, $-\frac ab$, $-\frac ba$. The equation $1 + 1 = 2$ comes from the three pairs with $x \in \{\frac12, 2, -1\}$. So $k$ equations give $6(k - 1) + 3$ pairs.

| $S$ | equations | pairs | the equation with the largest $c$ |
| --- | --- | --- | --- |
| $\{2\}$ | $1$ | $3$ | $1 + 1 = 2$ |
| $\{2, 3\}$ | $4$ | $21$ | $1 + 8 = 9$ |
| $\{2, 3, 5\}$ | $17$ | $99$ | $3 + 125 = 128$ |
| $\{2, 3, 5, 7\}$ | $63$ | $375$ | $1 + 4374 = 4375$ |

The first line is @ex:unth-two and the second is @prop:unth-two-three, both with proof. For the last two lines our program lists the equations up to $c = 10^8$, and this shows only that there are at least so many. That the lists are complete is a theorem of de Weger: the primes up to $13$ give exactly $545$ equations [@deweger1987, Theorem 5.4]. Our program finds $545$ too, so it finds them all, and the lists above are the parts with fewer primes. His method goes as in Section 10.3. If $a$ is much smaller than $c$, then $\log\frac cb = \sum_{p\in S}n_p\log p$ is tiny, and a lower bound for this linear form bounds the $n_p$. If a high power of a prime $p$ divides $a$, a bound for $p$-adic logarithms takes its place. Then a reduction with lattices brings the bounds down to the size of a search.

@fig:dsun-counts shows the numbers of pairs with two bounds that hold for every $S$.

::: figure fig:dsun-counts {fig=t8-dsun-counts width=0.85}
The number of solutions of $x + y = 1$ in $S$-units for the first $t$ primes, $t = 1, \dots, 4$, on a logarithmic scale: $3$, $21$, $99$, $375$. The two lines are the bounds of @thm:dsun-bounds for $K = \mathbb{Q}$.
:::

## Bounds for the number and for the size

::: theorem thm:dsun-bounds (Evertse; Beukers and Schlickewei; Győry, stated) {lean="none: Mathlib has neither S-units nor linear forms in logarithms"}
Let $K$ have degree $d$, and let $s = \lvert M_S\rvert$ be the number of the infinite places and the primes in $S$.

1. The equation $x + y = 1$ has at most $3 \cdot 7^{d+2s}$ solutions in $S$-units of $K$.
2. Let $\Gamma$ be a subgroup of $\mathbb{C}^\times \times \mathbb{C}^\times$ of finite rank $r$. Then $x + y = 1$ has at most $2^{8(r+1)}$ solutions $(x, y) \in \Gamma$.
3. There is a number $C$, computable from $K$ and $S$, such that all solutions of $x + y = 1$ in $S$-units have $h(x), h(y) \leq C$.
:::

Part (1) is due to Evertse [@evertse1984], (2) to Beukers and Schlickewei [@beukersschlickewei1996], and (3) to Győry [@gyory1979]. The first two bounds do not depend on the primes in $S$, only on their number, and they say nothing about the size of the solutions. Part (3) is effective and rests on linear forms in logarithms. For $K = \mathbb{Q}$ and $t$ primes, (1) gives $3 \cdot 7^{2t+3}$, and (2) with $r = 2t$ gives $2^{16t+8}$.

## Equations of Thue and Mahler

::: definition def:dsun-thue-mahler (Thue-Mahler equation)
Let $F$ be a binary form of degree at least $3$ with integer coefficients that is irreducible over $\mathbb{Q}$, and let $p_1, \dots, p_t$ be primes. The equation $F(x, y) = \pm p_1^{z_1}\cdots p_t^{z_t}$ in integers $x$, $y$ with $\gcd(x, y) = 1$ and $z_1, \dots, z_t \geq 0$ is a **Thue-Mahler equation**.
:::

Mahler proved in 1933 that it has finitely many solutions [@mahler1933]. We get this from @thm:dsun-s-unit. Let $L$ be a field that contains all roots $\theta_i$ of $F(t, 1)$. For a large enough $S$ the factors $x - \theta_iy$ of a solution are $S$-units of $L$. Siegel's identity @eq:dsun-siegel-identity, divided by its right side, is an equation $u + v = 1$ in $S$-units, so finitely many coprime pairs $(x, y)$ remain. @exr:dsun-from-units asks for the details of this argument for a Thue equation. With part (3) of @thm:dsun-bounds the result is effective. For example, $x^3 - 2y^3 = \pm2^{z_1}3^{z_2}$ has the solutions $(1, 0)$, $(0, 1)$, $(1, 1)$, $(1, -1)$, $(2, 1)$ and $(5, 4)$, and up to a common sign no others with $\lvert x\rvert, \lvert y\rvert \leq 60$.

::: check chk:dsun-counting
1. Write down the six solutions of $x + y = 1$ that come from $1 + 8 = 9$.
2. Which part of @thm:dsun-bounds could turn a search into a proof that the list for $\{2, 3, 5\}$ is complete?
3. Why does @def:dsun-thue-mahler ask for $\gcd(x, y) = 1$?
:::
