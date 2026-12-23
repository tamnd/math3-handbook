---
title: Where the principle fails
---

For quadratic forms zeros at all places give a rational zero. Is this true for other equations? One more step in the degree is too much. The first example was found by Lind in 1940 and by Reichardt in 1942.

::: theorem thm:lhmk-lind-reichardt (Lind and Reichardt) {lean="none: the proof is long and is left to a later pass"}
The equation
$$ 2y^2 = x^4 - 17z^4 $$ {#eq:lhmk-lind}
has a solution other than $(0, 0, 0)$ in $\mathbb{R}$ and in $\mathbb{Q}_p$ for each prime $p$. It has no such solution in $\mathbb{Q}$.
:::

We call @eq:lhmk-lind the **equation of Lind and Reichardt**. If $(x, y, z)$ is a solution, then $(\lambda x, \lambda^2y, \lambda z)$ is one too.

::: proof
*No rational solution.* Suppose that there is one. We scale it so that $x$ and $z$ are integers without a common factor. This is possible, because $x = z = 0$ would give $y = 0$. Then $2y^2$ is an integer, and so $y$ is an integer. If $y = 0$, then $17$ is a fourth power in $\mathbb{Q}$, and this is false. So we may take $y > 0$.

First, $17$ does not divide $y$. In fact if $17 \mid y$, then $17 \mid x$, so $17^2$ divides $17z^4$ and $17 \mid z$, a contradiction. Now let $p$ be an odd prime that divides $y$. Then $x^4 \equiv 17z^4 \pmod p$. If $p \mid z$, then $p \mid x$, and this is not possible. So $17$ is a square modulo $p$. By the reciprocity law $p$ is a square modulo $17$, because $17 \equiv 1 \pmod 4$. The number $2 \equiv 6^2$ is a square modulo $17$ too. So $y$ is a product of squares modulo $17$, and $y \equiv w^2 \pmod{17}$ with $17 \nmid w$. Then @eq:lhmk-lind gives
$$ 2w^4 \equiv x^4 \pmod{17} . $$
So $2$ is a fourth power modulo $17$. But the nonzero fourth powers modulo $17$ are $1$, $4$, $13$ and $16$. This is a contradiction.

*Solutions at all places.* At each place we give a solution with one coordinate $0$, or a smooth zero modulo $p$ other than $(0, 0, 0)$. The second kind lifts to $\mathbb{Z}_p$ by @prop:lhen-smooth.

- *$\mathbb{R}$, $p = 17$ and $p \equiv \pm 1 \pmod 8$.* Here $2$ is a square, $2 = c^2$, and $(c, c, 0)$ is a solution: $2c^2 = c^4$.
- *$p = 2$.* As $17 \equiv 1 \pmod 8$, there is a $u \in \mathbb{Z}_2$ with $u^2 = 17$. A square of $3 + 8k$ or $5 + 8k$ is $9$ modulo $16$. So $u \equiv \pm 1 \pmod 8$, and we choose the sign with $u \equiv 1$. Then $u = c^2$ with $c \in \mathbb{Z}_2$, and $17 = c^4$. The solution is $(c, 0, 1)$.
- *$p \equiv 5 \pmod 8$.* The group $\mathbb{F}_p^\times$ is cyclic, and its order is divisible by $4$ and not by $8$. So $-1$ is a square and not a fourth power, and $2$ is not a square. If $17$ is not a square modulo $p$, then $-17 \cdot 2$ is a square, and $2y^2 = -17$ has a solution in $\mathbb{Z}_p$. This gives $(0, y, 1)$. If $17$ is a square, then either $17$ or $-17$ is a fourth power modulo $p$, because the fourth powers have index $2$ in the squares. If $17 \equiv c^4$, then $17$ is a fourth power in $\mathbb{Z}_p$ by Hensel's lemma, and we take $y = 0$. If $-17 \equiv c^4$, then $c^4 - 17 \equiv 2c^4$, so $(c, c^2, 1)$ is a zero modulo $p$. It is smooth, because the derivative $4y = 4c^2$ is not $0$.
- *$p \equiv 3 \pmod 8$.* The conic $2Y^2 = X^2 - 17Z^2$ has a zero $(X, Y, Z) \neq 0$ over $\mathbb{F}_p$ by @prop:lqfm-finite. We may change the signs of $X$ and $Z$. As $-1$ is not a square modulo $p$, one of $X$ and $-X$ is a square $x^2$, and one of $Z$ and $-Z$ is a square $z^2$. So $(x, Y, z)$ is a zero of @eq:lhmk-lind modulo $p$. The derivatives are $4Y$, $4x^3$ and $68z^3$, up to sign, and $p$ does not divide $68$. So the zero is smooth, and it lifts.
:::

@fig:lhmk-lind-reichardt shows the curve and the places. The next example gives a solution for some small primes.

::: figure fig:lhmk-lind-reichardt {fig=t5-lhmk-lind-reichardt width=0.95}
The curve $2y^2 = x^4 - 17$ over $\mathbb{R}$, and the reason for a solution in $\mathbb{Q}_p$ for some primes. Each local field has a solution, and the types are different. No rational point is on the curve.
:::

::: example ex:lhmk-lind-local (Some places)
- $p = 3$: here $17 \equiv 2$, and $(1, 1, 1)$ is a zero modulo $3$, since $1 - 17 = -16 \equiv 2$.
- $p = 5$: $17 \equiv 2$ is not a square, and $2y^2 = -17$ has the solution $y \equiv 2 \pmod 5$, since $8 \equiv -17 \equiv 3$.
- $p = 13$: $17 \equiv 4$ is a square, and $-17 \equiv 9 \equiv 4^4$. So $(4, 16, 1)$ is a zero modulo $13$: $2 \cdot 256 = 512 \equiv 5$ and $256 - 17 = 239 \equiv 5$.
- $p = 17$: $2 \equiv 6^2$, and a square root $c \equiv 6$ of $2$ in $\mathbb{Z}_{17}$ gives $(c, c, 0)$.
:::

What goes wrong? Put $X = x^2$ and $Z = z^2$. The conic $2Y^2 = X^2 - 17Z^2$ has rational points, for example $(X, Y, Z) = (5, 2, 1)$, because $25 - 17 = 8$. So it has infinitely many. A solution of @eq:lhmk-lind asks for a point such that $XZ$ is a square. At each place some points have this property. But for each rational point the reciprocity law says no at some place. The obstruction is again a product formula, but it is hidden, and no single place shows it.

Cubic equations can fail too. In 1951 Selmer proved that
$$ 3x^3 + 4y^3 + 5z^3 = 0 $$ {#eq:lhmk-selmer}
has a zero over $\mathbb{R}$ and over each $\mathbb{Q}_p$, and none over $\mathbb{Q}$ [@selmer1951]. The proof needs the arithmetic of cubic fields. In both examples the equation describes a curve of genus $1$, and T4 studies the failure for such curves.

::: pitfall pit:lhmk-one-prime (Look at more than one prime)
If an equation has no rational solution, a proof with a congruence may not exist. For @eq:lhmk-lind no modulus $m$ can work. The local solutions give a solution modulo $m$ in which $x$, $y$ and $z$ are not all divisible by $p$, for each prime $p \mid m$. So a longer search for a good modulus does not help. The proof above uses an unknown prime divisor of an unknown number $y$, and then the reciprocity law.
:::

::: check chk:lhmk-failure
1. Where does the first part of the proof use that $2$ is a square modulo $17$, and where does it use that $2$ is not a fourth power?
2. Find a solution of @eq:lhmk-lind modulo $7$ and modulo $11$ with $x$, $y$, $z$ not all $0$.
3. Does the equation $2y^2 = x^4 - 17$ have a solution with $x \in \mathbb{Z}_{17}$ and $y \in \mathbb{Z}_{17}$?
:::
