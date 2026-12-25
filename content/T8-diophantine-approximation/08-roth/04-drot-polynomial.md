---
title: The auxiliary polynomial
---

We build the polynomial of step 1 of the plan, for the real algebraic integer $\alpha$ of degree $n \geq 2$ with the monic minimal polynomial $f$. We write $D = d_1 + \dots + d_m$ and $N = (d_1 + 1)\cdots(d_m + 1)$. From $d_h + 1 \leq 2^{d_h}$ we get $N \leq 2^D$.

## Powers of an algebraic integer

Every power of $\alpha$ is an integer combination of $1, \alpha, \dots, \alpha^{n-1}$:
$$ \alpha^k = \sum_{l=0}^{n-1}a_{kl}\,\alpha^l, \qquad a_{kl} \in \mathbb{Z}, \qquad \lvert a_{kl}\rvert \leq (1 + H(f))^k . $$ {#eq:drot-powers}
For $k < n$ take $a_{kl} = 1$ for $l = k$ and $0$ otherwise. Let $f = x^n + f_{n-1}x^{n-1} + \dots + f_0$. From @eq:drot-powers for $k$ and $\alpha^n = -\sum_lf_l\alpha^l$ we get $a_{k+1,l} = a_{k,l-1} - f_la_{k,n-1}$, with $a_{k,-1} = 0$. So $\lvert a_{k+1,l}\rvert \leq (1 + H(f))\max_{l'}\lvert a_{kl'}\rvert$, and the bound follows by induction. The numbers $1, \alpha, \dots, \alpha^{n-1}$ are linearly independent over $\mathbb{Q}$, so a combination $\sum_lb_l\alpha^l$ with rational $b_l$ is $0$ only if all $b_l$ are $0$.

## The proposition

::: proposition prop:drot-polynomial (The auxiliary polynomial) {lean="none: for this chapter only"}
Let $\alpha$ be a real algebraic integer of degree $n \geq 2$ with the monic minimal polynomial $f$, and let $c = 4(1 + H(f))$. Let $0 < \varepsilon < \frac12$, let $m$ be an integer with
$$ m > \frac{\log(2n)}{\varepsilon^2} , $$ {#eq:drot-m}
and let $d_1, \dots, d_m$ be positive integers. Then there is $P \in \mathbb{Z}[x_1, \dots, x_m]$, $P \neq 0$, with these properties.

1. $P$ has degree at most $d_h$ in $x_h$ for each $h$.
2. $H(P) \leq c^D$, where $D = d_1 + \dots + d_m$.
3. The index of $P$ at $(\alpha, \dots, \alpha)$ with the weights $1/d_1, \dots, 1/d_m$ is at least $(\frac12 - \varepsilon)m$.
:::

::: proof
*The unknowns.* Write $P = \sum_{I\in B}p_Ix^I$, with one unknown integer $p_I$ for each of the $N$ points of the box $B$. Property 1 holds for every choice.

*The equations.* Property 3 asks for $\partial_JP(\alpha, \dots, \alpha) = 0$ for each $J$ of weight below $(\frac12 - \varepsilon)m$. For $J$ outside the box $\partial_JP = 0$ anyway, so only the $J \in B$ count. By @lem:drot-counting there are at most $e^{-2\varepsilon^2m}N$ of them. For such a $J$, by @eq:drot-divided-monomial and @eq:drot-powers,
$$ \partial_JP(\alpha, \dots, \alpha) = \sum_{I\in B}p_I\binom IJ\alpha^{\lvert I\rvert - \lvert J\rvert} = \sum_{l=0}^{n-1}\Bigl(\sum_{I\in B}p_I\binom IJa_{\lvert I-J\rvert,l}\Bigr)\alpha^l , $$
where $\binom IJ = \binom{i_1}{j_1}\cdots\binom{i_m}{j_m}$, which is $0$ unless $I \geq J$ in each coordinate. This is $0$ if the $n$ inner sums are $0$. So property 3 follows from $M$ linear equations with integer coefficients, where $M \leq n\,e^{-2\varepsilon^2m}N < n\,e^{-2\log(2n)}N = \frac N{4n} \leq \frac N2$ by @eq:drot-m. The point $J = 0$ has the weight $0 < (\frac12 - \varepsilon)m$, so $M \geq n \geq 1$.

*The size of the coefficients.* We have $\binom IJ \leq 2^{\lvert I\rvert} \leq 2^D$ and $\lvert I - J\rvert \leq D$, so each coefficient is at most the integer $A = (2(1 + H(f)))^D$ in absolute value.

*Siegel's lemma.* By @lem:dgsc-siegel there is a nonzero integer solution with
$$ \max_I\lvert p_I\rvert \leq (NA)^{M/(N-M)} \leq NA \leq 2^D\,(2(1 + H(f)))^D = c^D , $$
because $M \leq N - M$ and $NA \geq 1$. This gives property 2.
:::

The constant $c$ depends only on $\alpha$, through $H(f)$. It does not depend on $\varepsilon$, $m$ or the $d_h$, and this is what Section 8.7 needs. The $d_h$ need not be large.

## The derivatives

::: corollary cor:drot-derivatives (The derivatives) {lean="none: for this chapter only"}
Let $P$ be as in @prop:drot-polynomial, and let $J$ have the weight $w$. Then $\partial_JP$ has integer coefficients, degree at most $d_h$ in $x_h$, $H(\partial_JP) \leq (2c)^D$, and an index of at least $(\frac12 - \varepsilon)m - w$ at $(\alpha, \dots, \alpha)$.
:::

::: proof
Use the two consequences of @eq:drot-divided-monomial in Section 8.2 and rule 3 of @prop:drot-index-rules.
:::

## A small case by hand

::: example ex:drot-root-two (The polynomial for the square root of two)
Let $\alpha = \sqrt2$, with $f = x^2 - 2$, $m = 2$ and $d = (2, 2)$. We look for $P \in \mathbb{Z}[x, y]$ of degree at most $2$ in each variable with an index of at least $1 = \frac m2$ at $(\sqrt2, \sqrt2)$. The Taylor coefficients of weight below $1$ belong to $J = (0, 0)$, $(1, 0)$ and $(0, 1)$, each of the weight $0$ or $\frac12$. So $P$, $\partial_xP$ and $\partial_yP$ must vanish at $(\sqrt2, \sqrt2)$. These are $3$ conditions with coefficients in $\mathbb{Q}(\sqrt2)$, so $6$ rational equations for the $9$ unknown coefficients. A program finds that the equations have rank $6$, so the solutions form a space of dimension $3$. A basis is $(x - y)^2$, $(x - y)(xy - 2)$, $(xy - 2)^2$. Each is a product of two factors that vanish at $(\sqrt2, \sqrt2)$. So its index is at least $\frac12 + \frac12 = 1$ by rule 2 of @prop:drot-index-rules. A search over all coefficients in $\{-1, 0, 1\}$ finds no solution, so the smallest value of $H(P)$ is $2$, reached by $(x - y)^2$.
:::

Here $M = 6$ and $N = 9$, so the exponent $M/(N - M)$ of Siegel's lemma is $2$, not at most $1$: with $m = 2$ the index $\frac m2$ costs too many conditions. For $\varepsilon = \frac1{10}$ and a quadratic $\alpha$, @eq:drot-m asks for $m \geq 139$.

::: check chk:drot-polynomial
1. Write $\alpha^4$ and $\alpha^5$ as combinations of $1, \alpha, \alpha^2$ for $\alpha = \sqrt[3]2$, and compare with the bound of @eq:drot-powers.
2. Find $c$ for $\alpha = \sqrt[3]2$ and for $\alpha = \frac{1 + \sqrt5}2$.
3. Check that $(x - y)(xy - 2)$ has index $1$ and not more at $(\sqrt2, \sqrt2)$ for $d = (2, 2)$.
:::
