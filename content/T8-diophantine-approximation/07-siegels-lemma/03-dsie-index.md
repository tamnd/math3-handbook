---
title: The index
---

In two variables the order of a zero must treat $x$ and $y$ differently. In Thue's proof $p_2/q_2$ is much closer to $\alpha$ than $p_1/q_1$, so a factor $y - \alpha$ is worth many factors $x - \alpha$.

Let $K$ be a field of characteristic $0$; here $K = \mathbb{R}$ is enough. For $P \in K[x, y]$ and integers $i, j \geq 0$ let
$$ \partial_{ij}P = \frac1{i!\,j!}\,\frac{\partial^{i+j}P}{\partial x^i\,\partial y^j} . $$ {#eq:dsie-divided}
This is a *divided derivative*. It maps $x^ay^b$ to $\binom ai\binom bjx^{a-i}y^{b-j}$. So it keeps integer coefficients, and it makes them larger by a factor of at most $2^{a+b}$. Taylor's formula at the point $\beta = (\beta_1, \beta_2)$ is
$$ P = \sum_{i,j}\partial_{ij}P(\beta)\,(x - \beta_1)^i(y - \beta_2)^j . $$ {#eq:dsie-taylor}

::: definition def:dsie-index (Index)
Let $d = (d_1, d_2)$ with real numbers $d_1, d_2 > 0$, and let $\beta \in K^2$. The **index of a polynomial** $P \neq 0$ at $\beta$ with the weights $1/d_1$ and $1/d_2$ is
$$ i_{(d;\beta)}(P) = \min\Bigl\{\frac i{d_1} + \frac j{d_2} : \partial_{ij}P(\beta) \neq 0\Bigr\} . $$ {#eq:dsie-index}
The index of the polynomial $0$ is $\infty$. If $d$ and $\beta$ are fixed, we write $\operatorname{ind}P$.
:::

The minimum exists, since $P$ has finitely many Taylor coefficients, not all zero. We have $\operatorname{ind}P = 0$ if and only if $P(\beta) \neq 0$. With $d_1 = d_2 = 1$ the index is the order of the zero.

::: example ex:dsie-index (Two weights)
Let $P = x^4 - y$ and $\beta = (0, 0)$. The nonzero coefficients belong to $(4, 0)$ and $(0, 1)$. With the weights $1$ and $1$ the index is $\min(4, 1) = 1$. With the weights $\frac14$ and $1$ both terms count $1$. With the weights $\frac18$ and $1$ the index is $\frac12$, from $x^4$.
:::

## Rules

::: proposition prop:dsie-index-rules (Rules for the index) {lean="none: Mathlib has weighted orders of power series in several variables, but not this index"}
Let $d$ and $\beta$ be fixed, and let $P, Q \in K[x, y]$. We use $t + \infty = \infty$.

1. $\operatorname{ind}(P + Q) \geq \min(\operatorname{ind}P, \operatorname{ind}Q)$.
2. $\operatorname{ind}(PQ) = \operatorname{ind}P + \operatorname{ind}Q$.
3. $\operatorname{ind}(\partial_{ij}P) \geq \operatorname{ind}P - \frac i{d_1} - \frac j{d_2}$.
:::

::: proof
We may take $\beta = (0, 0)$, since a translation of the variables changes no Taylor coefficient. Then $P = \sum a_{ij}x^iy^j$ and $Q = \sum b_{ij}x^iy^j$. Call $\frac i{d_1} + \frac j{d_2}$ the weight of $(i, j)$. The weight of a sum of pairs is the sum of the weights. If one of the polynomials is $0$, then all three rules hold. So let $P, Q \neq 0$.

(1) A coefficient of $P + Q$ is not zero only if the coefficient of $P$ or of $Q$ at the same place is not zero.

(2) Let $s = \operatorname{ind}P$ and $t = \operatorname{ind}Q$. The coefficient of $PQ$ at a pair $e$ is the sum of the products $a_{e'}b_{e''}$ with $e' + e'' = e$. If it is not zero, then one product is not zero, and the weight of $e$ is at least $s + t$. So $\operatorname{ind}(PQ) \geq s + t$.

For the other inequality, let $e_1$ be the pair of weight $s$ with $a_{e_1} \neq 0$ and the smallest first coordinate. It is unique, since the weight and the first coordinate fix a pair. Choose $e_2$ for $Q$ and $t$ in the same way. Let $e' + e'' = e_1 + e_2$ with $a_{e'}b_{e''} \neq 0$. The weights of $e'$ and $e''$ are at least $s$ and $t$ with the sum $s + t$, so they are $s$ and $t$. Then the first coordinates are at least those of $e_1$ and $e_2$, with the same sum. So $e' = e_1$ and $e'' = e_2$, and the coefficient of $PQ$ at $e_1 + e_2$ is $a_{e_1}b_{e_2} \neq 0$.

(3) The coefficient of $\partial_{ij}P$ at $(u, v)$ is $\binom{u+i}i\binom{v+j}ja_{u+i,v+j}$. If it is not zero, then the weight of $(u + i, v + j)$ is at least $\operatorname{ind}P$. So the weight of $(u, v)$ is at least $\operatorname{ind}P - \frac i{d_1} - \frac j{d_2}$.
:::

Rules 1 and 3 can be strict. For $d = (1, 2)$ the polynomials $x + y$ and $-y$ have the index $\frac12$, and their sum $x$ has the index $1$. For $d = (1, 1)$ the index of $x + y^3$ is $1$, and $\partial_{01}(x + y^3) = 3y^2$ has the index $2$.

## The triangle

A large index at a point is a list of linear conditions on the coefficients of $P$: every $\partial_{ij}P(\beta)$ with $\frac i{d_1} + \frac j{d_2} < t$ must be zero. In the plane of the pairs $(i, j)$ these conditions fill a triangle with the corners $(0, 0)$, $(td_1, 0)$ and $(0, td_2)$. If $P$ has degrees of at most $d_1$ and $d_2$, all pairs lie in a rectangle of area $d_1d_2$. For $t \leq 1$ the triangle has the area $\frac{t^2}2d_1d_2$. So an index of at least $t$ costs about the part $\frac{t^2}2$ of all coefficients. In @fig:dsie-newton-triangle this is $25$ of $77$ pairs.

::: figure fig:dsie-newton-triangle {fig=t8-dsie-newton-triangle width=0.8}
The $77$ monomials with a degree of at most $10$ in $x$ and $6$ in $y$, at the point $(0, 0)$ with $d = (10, 6)$. An index of at least $\frac45$ removes the $25$ hollow ones with $\frac i{10} + \frac j6 < \frac45$. The filled ones can stay.
:::

Thue's polynomial uses another shape. It has degree $1$ in $y$, and $P(x, \alpha)$ has a zero of order $m$ at $\alpha$. Take $\beta = (\alpha, \alpha)$ and $d = (m, 1)$. Then
$$ P(x, y) = P_0(x) - yP_1(x) = P(x, \alpha) - (y - \alpha)P_1(x) . $$ {#eq:dsie-split}
The first part has terms $(x - \alpha)^i$ with $i \geq m$, and every term of the second part has a factor $y - \alpha$. So the index of $P$ at $(\alpha, \alpha)$ is at least $1$. By rule 3 the derivative $\partial_{j0}P$ has an index of at least $1 - \frac jm$. This loss is the price for step 3 of Thue's plan.

::: check chk:dsie-index
1. Compute the index of $x^2y + y^3$ at $(0, 0)$ for $d = (1, 1)$ and for $d = (2, 1)$.
2. What is the index of $(x - 1)^2(y - 2)^5$ at $(1, 2)$ and at $(1, 1)$, for $d = (4, 10)$?
3. Let $\operatorname{ind}P \neq \operatorname{ind}Q$. Show that rule 1 is an equality.
:::
