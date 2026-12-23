---
title: How flat is a set at each scale?
---

Tangent planes describe a set in the limit $r \to 0$. In this section we measure the flatness at each scale and add over all scales. The *dyadic cubes* of $\mathbb{R}^n$ of level $k \in \mathbb{Z}$ are the products of intervals $[i 2^{-k}, (i + 1) 2^{-k})$ with $i \in \mathbb{Z}$. For a dyadic cube $Q$ let $\ell(Q) = 2^{-k}$ be its side, and let $3Q$ be the union of $Q$ and its $3^n - 1$ neighbors of the same level.

::: definition def:rcfb-beta (Beta numbers)
Let $E \subset \mathbb{R}^n$ and let $Q$ be a dyadic cube. The **beta number** of $E$ in $Q$ is
$$ \beta_E(Q) = \frac{1}{\ell(Q)} \, \inf_{\Lambda} \, \sup_{y \in E \cap 3Q} \operatorname{dist}(y, \Lambda) , $$ {#eq:rcfb-beta}
where $\Lambda$ runs over all lines, and $\beta_E(Q) = 0$ if $E \cap 3Q$ is empty.
:::

So $2 \beta_E(Q) \ell(Q)$ is the width of the thinnest strip or tube that contains $E \cap 3Q$, as @fig:rcfb-beta shows. The number does not change if $E$ and $Q$ are magnified together. The factor $3$ is there because a set can sit at the boundary of a cube.

::: figure fig:rcfb-beta {fig=n20-rcfb-beta width=0.9}
Three dyadic squares $Q$ of different sizes on one curve, each with the square $3Q$ and the thinnest strip that contains the curve inside $3Q$. The strip of the smallest square is thinner in proportion to its square.
:::

::: theorem thm:rcfb-jones (Jones, Okikiolu)
A bounded set $E \subset \mathbb{R}^n$ is a subset of a continuum of finite length if and only if
$$ \beta^2(E) = \sum_Q \beta_E(Q)^2 \, \ell(Q) < \infty , $$ {#eq:rcfb-jones}
where $Q$ runs over all dyadic cubes. There is a constant $C = C(n)$ such that every continuum $\Gamma \supset E$ satisfies $\operatorname{diam} E + \beta^2(E) \le C \, \mathcal{H}^1(\Gamma)$, and some continuum $\Gamma \supset E$ has $\mathcal{H}^1(\Gamma) \le C (\operatorname{diam} E + \beta^2(E))$.
:::

We state this theorem without proof, and no later proof uses it. Peter Jones proved it in the plane [@jones1990], and Kate Okikiolu proved one half of it in $\mathbb{R}^n$ [@okikiolu1992]. By @thm:rcfb-continua the continua of finite length are the sets $\gamma([0, 1])$ with $\gamma$ Lipschitz. The square of $\beta$ comes from the theorem of Pythagoras. A path that leaves a segment of the length $\ell$ by the distance $\beta \ell$ is longer than the segment by about $\beta^2 \ell$.

The large cubes never matter. If $\ell(Q) \ge \operatorname{diam} E$, then $\beta_E(Q) \le \operatorname{diam} E / \ell(Q)$, and for each level at most $5^n$ cubes have $E \cap 3Q \ne \emptyset$. So these levels together give a finite sum. The small cubes decide.

::: example ex:rcfb-beta-circle (The unit circle)
Let $\ell(Q) = 2^{-k}$ with $k \ge 0$, and let $x$ be a point of the circle in $3Q$. A point $y$ of the circle has the distance $\frac12 |y - x|^2$ from the tangent at $x$. In $3Q$ we have $|y - x| \le 3\sqrt2 \cdot 2^{-k}$. So $\beta(Q) \le 9 \cdot 2^{-k}$. The circle is a union of $7 \cdot 2^k$ arcs with diameters of at most $2^{-k}$, and each arc meets $3Q$ for at most $25$ squares $Q$ of this level. So the squares of level $k$ give at most
$$ 7 \cdot 2^k \cdot 25 \cdot (9 \cdot 2^{-k})^2 \cdot 2^{-k} = 14175 \cdot 4^{-k} . $$
The sum over $k$ is finite, as the theorem demands.
:::

::: example ex:rcfb-beta-koch (The Koch curve and the four-corner set)
Let $K$ be the Koch curve over $[0, 1]$. It contains the corners of a triangle with the base $1$ and the height $\frac{\sqrt3}{6}$. No strip narrower than $\frac{\sqrt3}{6}$ contains this triangle. Let $\ell = 2^{-k} \le 1$ and choose $j$ with $3^{-j} \le \ell < 3^{1-j}$. If $Q$ of level $k$ meets $K$, then $3Q$ contains a copy of $K$ with the diameter $3^{-j}$. So
$$ \beta_K(Q) \ge \frac{1}{\ell} \cdot \frac12 \cdot \frac{\sqrt3}{6} \cdot 3^{-j} > \frac{\sqrt3}{36} . $$
The curve $K$ joins $(0, 0)$ to $(1, 0)$, so at least $2^k$ squares of level $k$ meet it. Each level gives at least $\frac{3}{36^2} = \frac{1}{432}$, and the sum in @eq:rcfb-jones diverges. No bounded part of the curve that contains a copy of $K$ lies on a continuum of finite length.

For the set $F$ take the $4^k$ squares with the side $4^{-k}$ of the stage $F_k$. For the dyadic square $Q$ with the same corners, $3Q$ contains the four corners, and these belong to $F$. So $\beta_F(Q) \ge \frac12$ by the remark at @fig:rcfb-corner. These squares give at least $4^k \cdot \frac14 \cdot 4^{-k} = \frac14$ at each of the scales $4^{-k}$. So the sum diverges again, although $F$ has finite length.
:::

::: example ex:rcfb-beta-polygon (A polygon)
Let $E$ be a polygon, that is, a closed path of finitely many segments without self-crossing. If $3Q$ meets only one side, then $\beta_E(Q) = 0$. Let $\alpha$ be the smallest of the numbers $\sin$ of its angles, where an obtuse angle counts with $1$. For small $\ell(Q)$ the square $3Q$ cannot meet two sides without a common corner. If it meets two sides with the common corner $v$, then $3Q$ lies in the disc around $v$ with the radius $\frac{6\sqrt2}{\alpha} \ell(Q)$. So at each level the number of squares with $\beta_E(Q) > 0$ has a bound that depends only on $\alpha$ and the number of corners. Each $\beta_E(Q)$ is at most $\frac32 \sqrt2$. So the level with the side $\ell$ gives at most $C\ell$, and the sum is finite. The constant $C$ grows if an angle becomes small.
:::

## Integral versions

The beta numbers of @def:rcfb-beta see every point of $E$, also those of a null set. For rectifiability up to null sets one takes means. For a Radon measure $\mu$ on $\mathbb{R}^n$ let
$$ \beta_{\mu,2}(x, r) = \inf_\Lambda \Big( r^{-m} \int_{B(x, r)} \Big( \frac{\operatorname{dist}(y, \Lambda)}{r} \Big)^2 d\mu(y) \Big)^{1/2} , $$ {#eq:rcfb-beta-mean}
where $\Lambda$ runs over all affine planes of dimension $m$. The next two theorems are stated without proof too.

::: theorem thm:rcfb-azzam-tolsa (Azzam, Tolsa)
Let $E \subset \mathbb{R}^n$ be $\mathcal{H}^m$-measurable with $\mathcal{H}^m(E) < \infty$, and let $\mu = \mathcal{H}^m \llcorner E$. Then $E$ is $m$-rectifiable if and only if
$$ \int_0^1 \beta_{\mu,2}(x, r)^2 \, \frac{dr}{r} < \infty \qquad \text{for } \mathcal{H}^m\text{-almost every } x \in E . $$
:::

The paper [@azzamtolsa2015] shows that the finite integral implies rectifiability. The other half is in the first part [@tolsa2015].

The quantitative theory of Guy David and Stephen Semmes asks for the same constants at all points and scales. A Radon measure $\mu$ is *$m$-regular* if there is a constant $c \ge 1$ with $c^{-1} r^m \le \mu(B(x, r)) \le c \, r^m$ for all $x \in \operatorname{spt} \mu$ and $0 < r < \operatorname{diam}(\operatorname{spt} \mu)$. It is *uniformly rectifiable* if there are $\lambda, M > 0$ as follows. For each such ball there is a map $f$ from the ball $B(0, r)$ of $\mathbb{R}^m$ to $\mathbb{R}^n$ with the Lipschitz constant $M$ and $\mu(B(x, r) \cap f(B(0, r))) \ge \lambda r^m$.

::: theorem thm:rcfb-david-semmes (David, Semmes)
An $m$-regular measure $\mu$ is uniformly rectifiable if and only if there is a constant $c$ such that for all $x \in \operatorname{spt} \mu$ and all $0 < r < \operatorname{diam}(\operatorname{spt} \mu)$
$$ \int_{B(x, r)} \int_0^r \beta_{\mu,2}(y, t)^2 \, \frac{dt}{t} \, d\mu(y) \le c \, r^m . $$
:::

The book [@davidsemmes1993] has the theory with many other equivalent conditions.

::: check chk:rcfb-beta
1. For which sets $E$ is $\beta_E(Q) = 0$ for every dyadic cube $Q$?
2. Let $E$ be a finite set. Why is the sum in @eq:rcfb-jones finite?
3. Let $E = \mathbb{Q} \cap [0, 1]$, as a subset of the axis in the plane, together with the point $(0, 1)$. Is $\beta^2(E)$ finite?
:::
