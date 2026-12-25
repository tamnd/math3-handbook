---
title: The index in many variables
---

Chapter 7 measured the zero of a polynomial in two variables by its index (@def:dsie-index). Roth's proof needs $m$ variables, with one weight for each of them.

## Divided derivatives

Let $K$ be a field of characteristic $0$; we need $K = \mathbb{R}$ and $K = \mathbb{Q}$. We write $x = (x_1, \dots, x_m)$, and for $I = (i_1, \dots, i_m) \in \mathbb{Z}_{\geq0}^m$ we write $x^I = x_1^{i_1}\cdots x_m^{i_m}$ and $\lvert I\rvert = i_1 + \dots + i_m$. For $J = (j_1, \dots, j_m)$ the *divided derivative* is
$$ \partial_JP = \frac1{j_1!\cdots j_m!}\,\frac{\partial^{\lvert J\rvert}P}{\partial x_1^{j_1}\cdots\partial x_m^{j_m}} . $$ {#eq:drot-divided}
It maps a monomial to (@eq:dsie-divided has the case $m = 2$)
$$ \partial_Jx^I = \binom{i_1}{j_1}\cdots\binom{i_m}{j_m}\,x^{I-J} , $$ {#eq:drot-divided-monomial}
which is $0$ unless $j_h \leq i_h$ for all $h$. Taylor's formula at a point $\beta \in K^m$ reads
$$ P(x) = \sum_J\partial_JP(\beta)\,(x_1 - \beta_1)^{j_1}\cdots(x_m - \beta_m)^{j_m} . $$ {#eq:drot-taylor}
Let $H(P)$ be the largest absolute value of a coefficient of $P$, as in Chapter 7, and let $P$ have degree at most $d_h$ in $x_h$ for each $h$.

1. If $P$ has integer coefficients, then so has $\partial_JP$, by @eq:drot-divided-monomial.
2. $H(\partial_JP) \leq 2^{d_1+\dots+d_m}H(P)$, since $\binom{i_h}{j_h} \leq 2^{i_h} \leq 2^{d_h}$ and no two monomials of $P$ give the same monomial of $\partial_JP$.

Ordinary derivatives would give the factors $j_1!\cdots j_m!$, which no bound of the form $c^{d_1+\dots+d_m}$ can hold.

## The index

::: definition def:drot-index (Index in many variables)
Let $d = (d_1, \dots, d_m)$ with real numbers $d_h > 0$, and let $\beta \in K^m$. The *index* of a polynomial $P \neq 0$ in $K[x_1, \dots, x_m]$ at $\beta$ with the weights $1/d_1, \dots, 1/d_m$ is
$$ i_{(d;\beta)}(P) = \min\Bigl\{\frac{j_1}{d_1} + \dots + \frac{j_m}{d_m} : \partial_JP(\beta) \neq 0\Bigr\} . $$ {#eq:drot-index}
The index of the polynomial $0$ is $\infty$. If $d$ and $\beta$ are fixed, we write $\operatorname{ind}P$.
:::

For $m = 2$ this is the [[index-of-polynomial|index]] of @def:dsie-index. We call $j_1/d_1 + \dots + j_m/d_m$ the *weight* of $J$. So the index is the smallest weight of a nonzero Taylor coefficient, and it is $0$ exactly when $P(\beta) \neq 0$. A large index says that $P$ is small near $\beta$: if $\lvert x_h - \beta_h\rvert \leq \delta^{1/d_h}$ for all $h$ with $0 < \delta < 1$, then a term of weight $w$ in @eq:drot-taylor is at most $\lvert\partial_JP(\beta)\rvert\,\delta^w$.

::: example ex:drot-index-box (The plane in the box)
Let $m = 3$, $d = (6, 4, 3)$ and $\beta = (0, 0, 0)$. A polynomial with degrees of at most $6$, $4$ and $3$ has $7 \cdot 5 \cdot 4 = 140$ coefficients, one for each point $J$ of the box. For $\operatorname{ind}P \geq t$ the coefficients with $\frac{j_1}6 + \frac{j_2}4 + \frac{j_3}3 < t$ must vanish. For $t = 1$ these are the $27$ points under a plane through $(6, 0, 0)$, $(0, 4, 0)$ and $(0, 0, 3)$. For $t = \frac32$, the middle, they are $66$ points: $66$ lie above that plane, and $8$ lie on it.
:::

@fig:drot-index shows the box and the plane for $t = 1$. Section 8.3 shows that for large $m$ a plane a little below the middle cuts off only a small part.

::: figure fig:drot-index {fig=t8-drot-index width=0.8}
The $140$ points of the box $0 \leq j_1 \leq 6$, $0 \leq j_2 \leq 4$, $0 \leq j_3 \leq 3$ and the plane $\frac{j_1}6 + \frac{j_2}4 + \frac{j_3}3 = 1$. The $27$ points under the plane are hollow.
:::

## Rules

::: proposition prop:drot-index-rules (Rules for the index) {lean="none: Mathlib does not have this index"}
Let $d$ and $\beta$ be fixed, and let $P, Q \in K[x_1, \dots, x_m]$. We use $t + \infty = \infty$.

1. $\operatorname{ind}(P + Q) \geq \min(\operatorname{ind}P, \operatorname{ind}Q)$.
2. $\operatorname{ind}(PQ) = \operatorname{ind}P + \operatorname{ind}Q$.
3. $\operatorname{ind}(\partial_JP) \geq \operatorname{ind}P - \frac{j_1}{d_1} - \dots - \frac{j_m}{d_m}$.
4. If $P \neq 0$ has degree at most $d_h$ in $x_h$ for each $h$, then $\operatorname{ind}P \leq m$.
:::

::: proof
Rules 1 to 3 are @prop:dsie-index-rules for $m = 2$, and its proof works for each $m$ with one change. In rule 2 we take, among the exponents of the smallest weight, the smallest one in the lexicographic order. This order is total, and $e' \geq e_1$ and $e'' \geq e_2$ with $e' + e'' = e_1 + e_2$ give $e' = e_1$ and $e'' = e_2$. So the coefficient of $PQ$ at $e_1 + e_2$ is a single product of nonzero coefficients, as before.

For rule 4 we may take $\beta = 0$, since $P(x + \beta)$ has the same degrees. Let $J$ be the largest exponent of a monomial of $P$ in the lexicographic order. If $\partial_Jx^I \neq 0$ for a monomial $x^I$ of $P$, then $I \geq J$ in each coordinate, so $I \geq J$ lexicographically, and $I = J$. Hence $\partial_JP$ is the nonzero constant coefficient of $x^J$. Its weight is at most $\frac{d_1}{d_1} + \dots + \frac{d_m}{d_m} = m$.
:::

::: pitfall pit:drot-index-point (The index depends on the point and on the weights)
The polynomial $(x - 1)^2(y - 1)$ has the index $2$ at $(1, 1)$ for $d = (2, 1)$, the index $3$ for $d = (1, 1)$, and the index $1$ for $d = (3, 3)$ (@exr:drot-index-example). At $(1, 2)$ it has the index $\frac2{d_1}$.
:::

::: check chk:drot-index
1. Find the index of $x_1x_2x_3 - 1$ at $(1, 1, 1)$ for $d = (1, 1, 1)$.
2. Let $P$ have degree at most $d_h$ in $x_h$. Which index does $\partial_JP$ have at least, if $\operatorname{ind}P \geq \frac m2$ and $J = (1, 0, \dots, 0)$?
3. Show that $\operatorname{ind}P = m$ is possible for $P \neq 0$ of degree at most $d_h$ in $x_h$.
:::
