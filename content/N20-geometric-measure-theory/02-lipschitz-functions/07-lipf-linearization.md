---
title: Cutting a map into nearly linear pieces
---

Near a point where $Df$ exists, a map $f$ looks like the linear map $Df(x)$. How near you must go depends on the point, and so does the linear map. To measure the image of $f$ we need more: large pieces of the domain on which one linear map does the work for all pairs of points.

Rademacher's theorem and a countable set of linear maps give such pieces. The factor of the error is any number $t > 1$ that you choose. This lemma carries the proof of the area formula in Chapter 3.

## Linear maps up to an isometry

Let $1 \le m \le N$, and let $M$ be a matrix with $N$ rows and $m$ columns that is injective as a map from $\mathbb{R}^m$ to $\mathbb{R}^N$. The matrix $M^{\mathsf T} M$ is symmetric, and $\langle v, M^{\mathsf T} M v \rangle = |Mv|^2 > 0$ for $v \ne 0$. By @thm:spec-square-root it has a positive square root $S$, a symmetric matrix of order $m$ with $S^2 = M^{\mathsf T} M$. So
$$ |Sv|^2 = \langle v, S^2 v \rangle = \langle v, M^{\mathsf T} M v \rangle = |Mv|^2 \qquad \text{for all } v \in \mathbb{R}^m , $$ {#eq:lipf-square-root}
and $S$ is positive definite. For lengths and distances the map $M$ into the large space $\mathbb{R}^N$ is as good as the map $S$ from $\mathbb{R}^m$ to itself. The symmetric positive definite matrices with rational entries are a countable set, and they are dense among all symmetric positive definite matrices. We use them as a list of models.

## The lemma

::: lemma lem:lipf-linearization (Nearly linear pieces)
Let $1 \le m \le N$, let $f \colon \mathbb{R}^m \to \mathbb{R}^N$ be Lipschitz, and let $t > 1$. The set $E$ of the points at which $f$ is differentiable with an injective derivative is a Borel set. It is the union of countably many disjoint Borel sets $E_1, E_2, \dots$ with the following property. For each $i$ there is a symmetric positive definite matrix $T_i$ of order $m$ with
$$ \tfrac1t \, |T_i x - T_i y| \le |f(x) - f(y)| \le t \, |T_i x - T_i y| \qquad \text{for all } x, y \in E_i , $$ {#eq:lipf-linearization}
$$ \tfrac1t \, |T_i v| \le |Df(x) v| \le t \, |T_i v| \qquad \text{for all } x \in E_i \text{ and } v \in \mathbb{R}^m . $$ {#eq:lipf-linearization-derivative}
In particular $f$ is injective on each $E_i$.
:::

::: proof
By @lem:lipf-borel the set $D$ of the points where $f$ is differentiable and the map $Df$ are Borel. The injective matrices form an open set. So $E$ is a Borel set.

Choose $\delta > 0$ with $\frac1t + \delta < 1 < t - \delta$. Let $\mathcal{T}$ be the countable set of the symmetric positive definite matrices of order $m$ with rational entries. For $T \in \mathcal{T}$ and $k \in \mathbb{N}$ let $E(T, k)$ be the set of the points $x \in E$ with
$$ \big( \tfrac1t + \delta \big) |Tv| \le |Df(x) v| \le (t - \delta) |Tv| \qquad \text{for all } v \in \mathbb{R}^m , $$ {#eq:lipf-model-derivative}
$$ |f(y) - f(x) - Df(x)(y - x)| \le \delta \, |T(y - x)| \qquad \text{for all } y \text{ with } |y - x| < \tfrac1k . $$ {#eq:lipf-model-remainder}
By continuity it is enough to ask both for vectors $v$ and points $y$ with rational coordinates. For fixed $v$ and $y$ each condition describes a Borel set. So $E(T, k)$ is a Borel set.

*These sets cover $E$.* Let $x \in E$ and $M = Df(x)$, and let $S$ be the square root in @eq:lipf-square-root. For $T \in \mathcal{T}$
$$ \big| |Mv| - |Tv| \big| = \big| |Sv| - |Tv| \big| \le |S - T| \, |T^{-1}| \, |Tv| . $$
If $T$ tends to $S$, then $T^{-1}$ tends to $S^{-1}$, and the factor $|S - T| \, |T^{-1}|$ tends to $0$. So @eq:lipf-model-derivative holds for some $T \in \mathcal{T}$. Fix it. Since $|y - x| \le |T^{-1}| \, |T(y - x)|$, the definition of the derivative gives @eq:lipf-model-remainder for large $k$.

*Pieces.* Divide $\mathbb{R}^m$ into countably many disjoint half-open cubes $W$ of a diameter less than $\frac1k$. Let $x, y \in E(T, k) \cap W$. Then @eq:lipf-model-remainder applies, and with @eq:lipf-model-derivative for $v = y - x$
$$ |f(y) - f(x)| \le |Df(x)(y - x)| + \delta |T(y - x)| \le t \, |T(y - x)| , $$
$$ |f(y) - f(x)| \ge |Df(x)(y - x)| - \delta |T(y - x)| \ge \tfrac1t \, |T(y - x)| . $$
So the sets $E(T, k) \cap W$ have both properties. There are countably many of them, and they cover $E$. Number them as $E_1', E_2', \dots$ and let $E_i = E_i' \setminus (E_1' \cup \dots \cup E_{i-1}')$. Since $T_i$ is injective, @eq:lipf-linearization shows that $f$ is injective on $E_i$.
:::

What does the lemma say about the image? On $T_i(E_i) \subset \mathbb{R}^m$ consider the map $z \mapsto f(T_i^{-1} z)$. By @eq:lipf-linearization it changes no distance by more than the factor $t$. So the image $f(E_i)$ is a copy of a flat set with an error of at most the factor $t$ in each distance. The linear map $T_i$ tells how much the measure changes from $E_i$ to the flat set.

The pieces $E_i$ need not be open, and they need not look like cells. They are Borel sets of any shape, and between them there may be a null set and the set where $Df$ is not injective. In Chapter 3 we show that the image of this last set has measure $0$ in dimension $m$. So nothing is lost for areas.

::: example ex:lipf-fold (A folded sheet)
Let $f(x_1, x_2) = (|x_1|, x_2)$, a sheet that is folded along the line $x_1 = 0$. For $x_1 > 0$ the derivative is the identity, and for $x_1 < 0$ it is the reflection with the matrix $\operatorname{diag}(-1, 1)$. On the fold $f$ is not differentiable. So $E = \{x_1 \ne 0\}$. The two half-planes $E_1$ and $E_2$ with $T_1 = T_2 = I$ have the properties of the lemma for every $t > 1$, and even with $t = 1$. One piece is not enough, because $f(x_1, x_2) = f(-x_1, x_2)$.

The reflection is not positive definite, but $T_2 = I$ is. The matrices $T_i$ see lengths only. They do not see how the image is turned.
:::

For a smooth surface we can take cells.

::: example ex:lipf-bowl (A bowl in sixteen pieces)
Let $f(x) = \big( x_1, x_2, \frac12 |x|^2 \big)$ on the unit square, with values in $\mathbb{R}^3$. For the function $h(x) = \frac12 |x|^2$ we have $h(x) - h(y) = p \cdot (x - y)$ with the midpoint $p = \frac12(x + y)$, exactly. So
$$ |f(x) - f(y)|^2 = |x - y|^2 + \big( p \cdot (x - y) \big)^2 , \qquad |Df(p) v|^2 = |v|^2 + (p \cdot v)^2 . $$
Divide the square into $16$ equal cells, and for a cell with the center $c$ let $T_c$ be the square root of $Df(c)^{\mathsf T} Df(c) = I + c c^{\mathsf T}$. The midpoint of two points of a cell is in the cell. So both conditions of the lemma ask for one inequality:
$$ \tfrac1t |T_c v| \le \big( |v|^2 + (p \cdot v)^2 \big)^{1/2} \le t \, |T_c v| \qquad \text{for all } p \text{ in the cell and all } v . $$
The program of @sec:lipf-computing finds that $t = 1.1$ is enough for all $16$ cells, and the smallest factor on a grid of points $p$ is $1.092$. With $4$ cells the factor $1.1$ is not enough: there it is $1.190$. @fig:lipf-linearization shows the cells.
:::

::: figure fig:lipf-linearization {fig=n20-lipf-linearization width=0.95}
(a) The unit square in $16$ cells. (b) The surface $x_3 = \frac12 (x_1^2 + x_2^2)$ over the cells. On each cell the map agrees with one linear map up to the factor $t = 1.1$ in all distances. The flat pieces (shaded) are the images of the cells under the linear maps at the centers.
:::

For a map that is only Lipschitz there is no such grid. The derivative can jump on a dense set. The lemma still finds pieces, but no longer cells.

::: check chk:lipf-linearization
1. Let $f \colon \mathbb{R} \to \mathbb{R}^2$ be Lipschitz. What are the matrices $T_i$, and what does @eq:lipf-linearization-derivative say on $|f'|$?
2. Why must $\delta$ satisfy both $\frac1t + \delta < 1$ and $1 < t - \delta$ with strict signs?
3. Is the lemma true for $m > N$? What is $E$ then?
:::
