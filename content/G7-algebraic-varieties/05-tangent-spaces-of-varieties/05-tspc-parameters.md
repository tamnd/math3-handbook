---
title: Local parameters and power series
---

## Coordinates near a smooth point

At a smooth point a variety should have as many coordinates as its dimension. On the circle $x^2 + y^2 = 1$ the function $x$ is enough near $(0, 1)$, because $y$ can be found from $x$. If $\operatorname{char} k \ne 2$, no polynomial in $x$ gives $y$, but a power series does.

::: definition def:tspc-parameters (Local parameters)
Let $p$ be a smooth point of $X$ and $r = \dim_p X$. Functions $u_1, \dots, u_r \in \mathfrak{m}_p$ are **local parameters at a point** $p$ if their classes form a basis of $\mathfrak{m}_p/\mathfrak{m}_p^2$.
:::

::: lean def:tspc-parameters
:::

This is a [[regular-system-of-parameters|regular system of parameters]] of the ring $\mathcal{O}_{X,p}$ (A7, @def:rlr-regular-parameters). By @thm:tspc-cotangent it is the same to say that the differentials $d_pu_1, \dots, d_pu_r$ are a basis of $(T_pX)^*$. So for $X \subseteq \mathbb{A}^n$ we can always choose $r$ of the functions $x_i - p_i$. By Nakayama's lemma local parameters generate the ideal $\mathfrak{m}_p$.

On the circle, let $\operatorname{char} k \ne 2$. At $p = (0, 1)$ the tangent line is $2v_2 = 0$, so $x$ is a local parameter and $y - 1$ is not. In fact $(y - 1)(y + 1) = -x^2$ and $y + 1$ is a unit in $\mathcal{O}_{X,p}$, so $y - 1 \in \mathfrak{m}_p^2$.

Now let $f \in \mathcal{O}_{X,p}$. The difference $f - f(p)$ lies in $\mathfrak{m}_p$, so it is $\sum_i c_iu_i$ up to an element of $\mathfrak{m}_p^2$, with $c_i \in k$. That element is a quadratic form in the $u_i$ with constant coefficients, up to an element of $\mathfrak{m}_p^3$. We go on in this way.

::: proposition prop:tspc-power-series (Taylor series at a smooth point) {lean="none: Mathlib has no local ring of a variety at a smooth point, so the Taylor series in local parameters has no statement there"}
Let $u_1, \dots, u_r$ be local parameters at the smooth point $p$ of $X$. For each $f \in \mathcal{O}_{X,p}$ there is exactly one formal power series $T(f) \in k[[U_1, \dots, U_r]]$ with
$$ f - T_m(f)(u_1, \dots, u_r) \in \mathfrak{m}_p^{m + 1} \qquad \text{for all } m \ge 0 , $$ {#eq:tspc-taylor}
where $T_m(f)$ is the sum of the terms of $T(f)$ of degree at most $m$. The map $f \mapsto T(f)$ is an injective homomorphism of $k$-algebras.
:::

::: proof
*Existence.* The products of $m$ of the $u_i$ generate the ideal $\mathfrak{m}_p^m$. A coefficient $a \in \mathcal{O}_{X,p}$ of such a product can be replaced by $a(p)$, since $a - a(p) \in \mathfrak{m}_p$. So each element of $\mathfrak{m}_p^m$ is a form of degree $m$ in the $u_i$ with coefficients in $k$, plus an element of $\mathfrak{m}_p^{m + 1}$. We start with $f(p)$ and add one form for each degree.

*Uniqueness.* Suppose that two series fit, and that their difference starts with the form $G \ne 0$ of degree $m$. Then $G(u_1, \dots, u_r) \in \mathfrak{m}_p^{m + 1}$. This is impossible in a regular local ring: the monomials of degree $m$ in the $u_i$ are a basis of $\mathfrak{m}_p^m/\mathfrak{m}_p^{m + 1}$ (A7, @thm:rlr-graded).

*Homomorphism.* The series $T(f) + T(g)$ fits $f + g$, and $T(f)T(g)$ fits $fg$. By uniqueness they are $T(f + g)$ and $T(fg)$. If $T(f) = 0$, then $f \in \mathfrak{m}_p^m$ for every $m$. So $f = 0$ by Krull's intersection theorem (A7, @thm:acmp-krull-intersection).
:::

::: example ex:tspc-circle-series (The circle as a series)
For the circle at $(0, 1)$ with the parameter $u = x$ and $\operatorname{char} k \ne 2$, the series $T(y)$ satisfies $T(y)^2 = 1 - u^2$ and starts with $1$. We compare coefficients. In characteristic $0$ this gives (@fig:tspc-power-series)
$$ T(y) = 1 - \frac{u^2}{2} - \frac{u^4}{8} - \frac{u^6}{16} - \dots . $$
In each step we divide only by $2$. So the formula holds in every characteristic except $2$. In characteristic $2$ the equation is $(x + y + 1)^2 = 0$, and the "circle" is a line.
:::

::: figure fig:tspc-power-series {fig=g7-tspc-power-series width=0.62}
The circle $x^2 + y^2 = 1$ near $(0, 1)$ and the first partial sums of the series of $y$ in the parameter $x$. Over $\mathbb{R}$ and $\mathbb{C}$ they converge for $\lvert x \rvert < 1$. The congruences @eq:tspc-taylor do not need limits.
:::

By A7, @exr:rlr-completion, the ring $k[[U_1, \dots, U_r]]$ is the completion of $\mathcal{O}_{X,p}$. So all smooth points of varieties of dimension $r$ have the same completed local ring.

## Transversal intersections

::: definition def:tspc-transversal (Transversal intersection)
Let $X$ and $Y$ be closed subsets of open subsets of $\mathbb{A}^n$ or of $\mathbb{P}^n$, and $p \in X \cap Y$. The varieties $X$ and $Y$ meet *transversally* at $p$ if $p$ is a smooth point of $X$ and of $Y$ and $T_pX + T_pY$ is the full tangent space $T_p\mathbb{A}^n$ or $T_p\mathbb{P}^n$. A **transversal intersection of varieties** is one that is transversal at each common point.
:::

::: lean def:tspc-transversal
:::

::: proposition prop:tspc-transversal (Transversal intersections are smooth) {lean="none: Mathlib has no dimension of a variety at a point that would bound the tangent space of an intersection from below"}
Let $X$ and $Y$ meet transversally at $p$, with $r = \dim_p X$ and $s = \dim_p Y$. Then $p$ is a smooth point of $X \cap Y$, $\dim_p(X \cap Y) = r + s - n$, and $T_p(X \cap Y) = T_pX \cap T_pY$.
:::

::: proof
The question is local, so let $p \in \mathbb{A}^n$. Since $X \cap Y$ is contained in $X$ and in $Y$, we have $T_p(X \cap Y) \subseteq T_pX \cap T_pY$. The dimension formula of linear algebra gives $\dim(T_pX \cap T_pY) = r + s - n$. By @prop:tspc-one-component there is only one component of $X$ through $p$, and it has dimension $r$. The same holds for $Y$ and $s$. We replace $X$ and $Y$ by the closures of these two components, which does not change them near $p$. By @thm:vdim-intersection every component of $X \cap Y$ through $p$ has dimension at least $r + s - n$. Together with @eq:tspc-dim-bound,
$$ r + s - n \le \dim_p(X \cap Y) \le \dim T_p(X \cap Y) \le \dim(T_pX \cap T_pY) = r + s - n . $$
So all these numbers are equal.
:::

The proof does not need generators of the ideal $I(X \cap Y)$.

The condition is sufficient and not necessary. The parabola $y = x^2$ and the line $y = 0$ meet in one point, which is a smooth variety of dimension $0 = 1 + 1 - 2$. But the two tangent lines are equal, so they do not meet transversally. In Chapter 7 such a point counts twice.

::: check chk:tspc-parameters
1. For which points $p$ of the circle $x^2 + y^2 = 1$ is $x - p_1$ a local parameter, if $\operatorname{char} k \ne 2$?
2. Let $u = x$ on the cubic $y = x + y^3$ at the origin. Find the series of $y$ up to degree $5$.
3. Two smooth surfaces in $\mathbb{A}^3$ meet transversally at $p$. What is the dimension of the intersection at $p$, and what is its tangent space?
:::
