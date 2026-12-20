---
title: Descent by 2-isogeny
---

Complete 2-descent needs all three points of order 2 to be rational. Many curves have only one, such as $y^2 = x^3 + px$ for a prime $p$. @sec:mord-weak handles such curves with a pair of maps, and this section turns that proof into a computation. The method is **descent by 2-isogeny**.

## The two maps

Move the rational point of order 2 to $T = (0, 0)$, so that
$$ E : y^2 = x^3 + ax^2 + bx , \qquad a, b \in \mathbb{Z} , \quad b(a^2 - 4b) \neq 0 . $$
@prop:mord-two-isogeny pairs $E$ with the curve $\bar{E} : y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$. Write $\Gamma = E(\mathbb{Q})$ and $\bar{\Gamma} = \bar{E}(\mathbb{Q})$. @prop:mord-alpha-hom defines the map $\alpha$ from $\Gamma$ to the square classes. It sends $O$ to 1, $T$ to $b$, and every other point $(x, y)$ to $x$, each modulo squares. The same recipe on $\bar{E}$ gives $\bar{\alpha}$, with $\bar{\alpha}(\bar{T}) = a^2 - 4b$.

Three facts about these maps carry the computation. Both are homomorphisms (@prop:mord-alpha-hom). Every value of $\alpha$ is a squarefree divisor $d$ of $b$, of either sign (@prop:mord-alpha-image). And if $r$ is the rank of $E$, then @prop:mord-index-formula gives
$$ 2^r = \frac{|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|}{4} . $$ {#eq:tdsc-isogeny-index}
A point with $\alpha = d$ and $x = dM^2/e^2$ in lowest terms (@lem:mord-shape) gives a solution of the quartic @eq:mord-quartic,
$$ N^2 = dM^4 + aM^2e^2 + \frac{b}{d}e^4 , \qquad \gcd(M, e) = 1 , \quad M \neq 0 , $$ {#eq:tdsc-quartic}
and each such solution gives back a point. So a class $d$ other than the classes 1 and $b$ of $O$ and $T$ lies in the image of $\alpha$ exactly when @eq:tdsc-quartic has an integer solution. The classes 1 and $b$ always lie in it.

The quartic plays the part of the covering $C_{d_1, d_2}$, and the tests of @sec:tdsc-local apply to it unchanged. A search finds solutions, and a real or $p$-adic test proves that there are none. There are two lists of candidates, one for $\alpha$ and one for $\bar{\alpha}$, but each has at most $2^{k+1}$ classes for $k$ primes. A complete 2-descent works with pairs, so its list is roughly the square of this.

## The curve $y^2 = x^3 + 3x$

Here $a = 0$ and $b = 3$, so the candidates for $\alpha$ are $\pm 1$ and $\pm 3$. For $d < 0$ both terms of $dM^4 + (3/d)e^4$ are negative, so @eq:tdsc-quartic has no real solution. The image is $\{1, 3\}$, where $3 = \alpha(T)$.

The partner curve is $\bar{E} : y^2 = x^3 - 12x$, with candidates $\pm 1$, $\pm 2$, $\pm 3$ and $\pm 6$. Two values come at once. First $\bar{\alpha}(\bar{T}) = -12$, which is $-3$ modulo squares. Then $(-2, 4)$ lies on $\bar{E}$, since $-8 + 24 = 16$, and $\bar{\alpha}(-2, 4) = -2$. So the image of $\bar{\alpha}$ contains the group $\{1, -2, -3, 6\}$.

The other coset is $\{2, -1, 3, -6\}$, and it is enough to rule out $d = 2$. The quartic is $N^2 = 2M^4 - 6e^4$. If 3 does not divide $M$, then $N^2 \equiv 2M^4 \equiv 2 \pmod 3$, and 2 is not a square modulo 3. If 3 divides $M$, then 3 divides $N$, so 9 divides $6e^4$ and 3 divides $e$. This contradicts $\gcd(M, e) = 1$. So the image of $\bar{\alpha}$ has 4 elements, and @eq:tdsc-isogeny-index gives $2^r = 2 \cdot 4/4$, so $r = 1$. The point $(1, 2)$ has infinite order, since $2(1, 2) = (1/4, -7/8)$ is not integral and @thm:tors-nagell-lutz applies. @fig:tdsc-isogeny-maps shows both lists of candidates.

::: figure fig:tdsc-isogeny-maps {fig=t4-tdsc-isogeny-maps width=0.95}
Descent by 2-isogeny on $E : y^2 = x^3 + 3x$ and $\bar{E} : y^2 = x^3 - 12x$. The map $\alpha$ hits the classes 1 and 3 out of $\pm 1$, $\pm 3$; the map $\bar{\alpha}$ hits 1, $-2$, $-3$ and 6 out of eight. The other classes fail the real test or the test at 3, so $2^r = 2 \cdot 4/4$.
:::

## The congruent number 6 again

The curve $E_6 : y^2 = x^3 - 36x$ has $a = 0$ and $b = -36$, so the candidates for $\alpha$ are $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$. All eight are hit:
$$ \alpha(T) = -36 \equiv -1 , \quad \alpha(-3, 9) = -3 , \quad \alpha(-2, 8) = -2 , \quad \alpha(12, 36) = 3 , $$
and these generate the whole group. The partner is $\bar{E} : y^2 = x^3 + 144x$, and $\bar{\alpha}(\bar{T}) = 144 \equiv 1$.

The candidates for $\bar{\alpha}$ are the same eight classes, and all but 1 fail. For $d < 0$ the quartic $dM^4 + (144/d)e^4$ is negative. For $d = 3$ the quartic is $N^2 = 3M^4 + 48e^4$, so $N = 3N'$ and $3N'^2 = M^4 + 16e^4$. Fourth powers are 0 or 1 modulo 3, so $M^4 + e^4 \equiv 0 \pmod 3$ forces 3 to divide both $M$ and $e$. The case $d = 6$ is the same, with $N^2 = 6M^4 + 24e^4$.

For $d = 2$ the quartic is $N^2 = 2M^4 + 72e^4$, and we follow the powers of 2.

- $N = 2N_1$ is even, so $2N_1^2 = M^4 + 36e^4$, and $M$ is even.
- With $M = 2M_1$ we get $N_1^2 = 8M_1^4 + 18e^4$, and $e$ is odd, since $\gcd(M, e) = 1$.
- Then $N_1$ is even, $N_1 = 2N_2$, and $2N_2^2 = 4M_1^4 + 9e^4$. The right side is odd, a contradiction.

So $\bar{\alpha}$ has image $\{1\}$, and $2^r = 8 \cdot 1/4 = 2$. This is again $r = 1$, as in @prop:tdsc-n6. The isogeny route tested 16 classes, where the complete descent had 64 pairs.

## Silverman and Tate's family

Silverman and Tate run this descent on $y^2 = x^3 + px$ for a prime $p$ [@silvermantate2015, Chapter 3]. The same real test as for $b = 3$ gives $\alpha(\Gamma) = \{1, p\}$. The partner is $y^2 = x^3 - 4px$, and the image of $\bar{\alpha}$ lies among the eight classes $\pm 1$, $\pm 2$, $\pm p$, $\pm 2p$. So
$$ 2^r \leq \frac{2 \cdot 8}{4} = 4 , \qquad r \leq 2 . $$
Congruences on $p$ cut this further. Silverman and Tate show that the rank is 0 when $p \equiv 7$ or $11 \pmod{16}$, and at most 1 when $p \equiv 3$, 5, 13 or $15 \pmod{16}$. The examples $p = 3$ and $p = 5$ reach this bound, with the points $(1, 2)$ and $(1/4, 9/8)$.

For $p \equiv 1$ or $9 \pmod{16}$ the local tests can leave all eight classes, and then the bound is 2. For $p = 73$ all eight lie in the image: 1 and $-73$ come from $\bar{O}$ and $\bar{T}$, and a search solves the quartics of the other six. So the rank is 2. For $p = 17$ the tests at $\infty$, 2 and 17 also leave all eight. But a search with $M, e < 60$ solves none of the quartics for the six classes other than 1 and $-17$. Such a gap may come from a point beyond the bound, or from a quartic with points over $\mathbb{R}$ and every $\mathbb{Q}_\ell$ but none over $\mathbb{Q}$. @sec:tdsc-selmer names the second kind.

::: check chk:tdsc-isogeny
1. On $y^2 = x^3 + 5x$, compute $\bar{\alpha}(\bar{T})$ on the partner curve.
2. Which candidates for $\alpha$ on $y^2 = x^3 + 7x$ fail the real test?
3. If $\alpha$ has image $\{1, b\}$ and $\bar{\alpha}$ has image $\{1, a^2 - 4b\}$ with both classes nontrivial, what is the rank?
:::
