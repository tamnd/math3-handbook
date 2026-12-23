---
title: Linear changes of variables
---

A1 showed that a square matrix $A$ multiplies volumes by $|\det A|$ (@thm:det-volume). There, the proof was exact for boxes, and for other sets it gave an argument with grids of small cubes, and it left the last step to a later volume. With the integral of Chapter 10 we can make that step exact for each Jordan measurable set. Then we pass from volumes to integrals: a linear change of variables multiplies an integral by $|\det A|$.

## Images of thin sets

The first question is whether $A(D)$ has a volume at all. Its boundary must have content zero. The next lemma shows that maps which do not stretch distances too much keep sets of content zero thin.

::: lemma lem:cov-lipschitz-content-zero (Images of sets of content zero) {lean="none: the proof needs a cover of a set of content zero by small cubes, and it is long"}
1. Let $Z \subseteq \mathbb{R}^n$ have content zero, and let $\mathbf{g} \colon Z \to \mathbb{R}^n$ satisfy $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for all $\mathbf{x}, \mathbf{y}$ in $Z$. Then $\mathbf{g}(Z)$ has content zero.
2. Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{g} \colon U \to \mathbb{R}^n$ be of class $C^1$, and let $Z$ be a set of content zero whose closure is a compact subset of $U$. Then $\mathbf{g}(Z)$ has content zero.
:::

The condition in part 1 is a [[lipschitz-condition|Lipschitz condition]] with the constant $L$, as in N1 (@def:lipschitz), now for a map between spaces of the same dimension.

::: proof
1. Let $\varepsilon > 0$, and cover $Z$ by boxes $B_1, \dots, B_k$ with total volume less than $\varepsilon$. First we replace the boxes by cubes. Let $s > 0$ be small, and cut $\mathbb{R}^n$ into a grid of closed cubes of side $s$. A box with sides $h_1, \dots, h_n$ meets at most $(h_1/s + 2) \cdots (h_n/s + 2)$ cubes of the grid, of total volume at most $(h_1 + 2s) \cdots (h_n + 2s)$. When $s \to 0$ this tends to $h_1 \cdots h_n$. So for $s$ small enough, the grid cubes that meet the boxes $B_j$ cover $Z$ and have total volume less than $2\varepsilon$. Let $C_1, \dots, C_m$ be these cubes, so that $m s^n < 2\varepsilon$.

Two points of one cube $C_i$ have distance at most $\sqrt{n} \, s$, the length of its diagonal. Fix a point $\mathbf{z}_i$ of $Z \cap C_i$ when this set is not empty. Each point of $\mathbf{g}(Z \cap C_i)$ has distance at most $L \sqrt{n} \, s$ from $\mathbf{g}(\mathbf{z}_i)$, so it lies in the cube with centre $\mathbf{g}(\mathbf{z}_i)$ and side $2L\sqrt{n} \, s$. These $m$ cubes cover $\mathbf{g}(Z)$, and their total volume is
$$ m \, (2 L \sqrt{n})^n s^n < (2 L \sqrt{n})^n \cdot 2\varepsilon . $$
The constant $(2L\sqrt{n})^n$ does not depend on $\varepsilon$, so $\mathbf{g}(Z)$ has content zero.

2. Let $K$ be the closure of $Z$. Each point of $K$ is the centre of a closed cube that lies in $U$, since $U$ is open. The interiors of these cubes cover the compact set $K$, so finitely many of them cover it, say the interiors of $Q_1, \dots, Q_k$. The partial derivatives of $\mathbf{g}$ are continuous on the compact cube $Q_j$, so the operator norm of $D\mathbf{g}$ (@def:operator-norm) is bounded there by a number $M_j$. A cube is convex, so the mean value inequality (@thm:mean-value-inequality) gives $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le M_j \lVert \mathbf{x} - \mathbf{y} \rVert$ for $\mathbf{x}, \mathbf{y}$ in $Q_j$. By part 1 each set $\mathbf{g}(Z \cap Q_j)$ has content zero, and $\mathbf{g}(Z)$ is their union.
:::

A linear map satisfies the condition of part 1 with $L = \lVert A \rVert$, the operator norm, because $\lVert A\mathbf{x} - A\mathbf{y} \rVert \le \lVert A \rVert \lVert \mathbf{x} - \mathbf{y} \rVert$. An invertible matrix is a continuous bijection of $\mathbb{R}^n$ with a continuous inverse, so it maps interior points to interior points and boundary points to boundary points: $\partial \big( A(D) \big) = A(\partial D)$. Hence the image of a Jordan measurable set under an invertible matrix is Jordan measurable.

## Volumes

::: theorem thm:linear-change-volume (Linear change of variables)
Let $A$ be an invertible $n \times n$ matrix and let $D \subseteq \mathbb{R}^n$ be Jordan measurable. Then $A(D)$ is Jordan measurable, and
$$ v\big( A(D) \big) = |\det A| \, v(D) . $$ {#eq:cov-linear-volume}
If $f$ is bounded and continuous on $A(D)$, then
$$ \int_{A(D)} f = |\det A| \int_D f \circ A . $$ {#eq:cov-linear-integral}
:::

::: lean thm:linear-change-volume
:::

@fig:cov-det-volume shows the picture in the plane. The grid of unit squares goes to a grid of equal parallelograms, and each of them has the area $|\det A|$. A set that is made of many small squares goes to a set made of as many small parallelograms.

::: figure fig:cov-det-volume {fig=n2-det-volume width=0.85}
The matrix $A = \begin{bmatrix} 2 & 1 \\ 0.5 & 1.5 \end{bmatrix}$ with $\det A = 2.5$. (a) The unit square, shaded, and a grid of squares of side $\frac14$. (b) Their images. The unit square goes to the parallelogram on the columns $A\mathbf{e}_1 = (2, 0.5)$ and $A\mathbf{e}_2 = (1, 1.5)$, with area 2.5, and each small square goes to a small parallelogram with area $2.5/16$.
:::

::: proof
We saw that $A(D)$ is Jordan measurable. The proof of the volume formula has three steps.

*Step 1: an elementary matrix and a box.* Let $E$ be an elementary matrix and $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$ a box. If $E$ exchanges two coordinates, $E(Q)$ is a box with the same sides in another order. If $E$ multiplies the coordinate $i$ by $c \ne 0$, $E(Q)$ is a box whose side $i$ is $|c|$ times longer. In both cases $v(E(Q)) = |\det E| \, v(Q)$. Let $E$ be the shear that adds $c x_j$ to the coordinate $i$, with $j \ne i$, so that $\det E = 1$. A point $\mathbf{y}$ lies in $E(Q)$ when its coordinates other than $i$ lie in their intervals and
$$ a_i + c \, y_j \le y_i \le b_i + c \, y_j . $$
Write $\mathbf{y} = (\mathbf{y}', y_i)$, where $\mathbf{y}'$ lists the other coordinates, and let $Q'$ be the box of the other sides. Fix $\mathbf{y}'$. The values of $y_i$ with $\mathbf{y}$ in $E(Q)$ form an interval of length $b_i - a_i$ when $\mathbf{y}'$ is in $Q'$, and no values when it is not. Fubini's theorem (@thm:fubini-box) for the function that is 1 on $E(Q)$ and 0 elsewhere, which is integrable on a large box because $E(Q)$ is Jordan measurable, gives
$$ v\big( E(Q) \big) = \int_{Q'} (b_i - a_i) \, d\mathbf{y}' = v(Q) . $$
@fig:cov-shear shows this for $n = 2$: the shear moves each horizontal slice along itself and does not change its length.

*Step 2: an elementary matrix and a Jordan measurable set.* Let $Q$ be a box that contains $D$ and let $P$ be a partition of $Q$. Let $S_1$ be the union of the sub-boxes of $P$ that lie in $D$, and $S_2$ the union of the sub-boxes that meet $D$. Then $S_1 \subseteq D \subseteq S_2$, so $E(S_1) \subseteq E(D) \subseteq E(S_2)$. Two sub-boxes meet in a set of content zero, and so do their images, by @lem:cov-lipschitz-content-zero. So @prop:volume-additive and step 1 give
$$ |\det E| \sum_{R \subseteq D} v(R) \le v\big( E(D) \big) \le |\det E| \sum_{R \cap D \ne \emptyset} v(R) . $$
Let $\mathbf{1}_D$ be the function that is 1 on $D$ and 0 on $Q \setminus D$. The sum on the left is the lower sum $L(\mathbf{1}_D, P)$, since $m_R(\mathbf{1}_D) = 1$ exactly when $R$ lies in $D$. The sum on the right is the upper sum $U(\mathbf{1}_D, P)$, since $M_R(\mathbf{1}_D) = 1$ exactly when $R$ meets $D$. The function $\mathbf{1}_D$ is integrable with the integral $v(D)$ (@prop:mult-continuous-region), so by @prop:mult-riemann-criterion there are partitions for which both sums are as close to $v(D)$ as we wish. Hence $v(E(D)) = |\det E| \, v(D)$.

*Step 3: any invertible matrix.* Write $A = E_1 E_2 \cdots E_k$ as a product of elementary matrices, as in A1. Then $A(D) = E_1(E_2(\cdots E_k(D)))$, each step maps a Jordan measurable set to a Jordan measurable set, and each step multiplies the volume by $|\det E_j|$. The product of these numbers is $|\det A|$, because the determinant of a product is the product of the determinants.

For the integral, let $g = f \circ A$, which is bounded and continuous on $D$. Let $Q$ and $P$ be as in step 2, let $g_D$ be $g$ on $D$ and 0 on $Q \setminus D$, and let $f_{A(D)}$ be $f$ on $A(D)$ and 0 elsewhere. The values of $f_{A(D)}$ on $A(R)$ are the values of $g_D$ on $R$, so they lie between $m_R(g_D)$ and $M_R(g_D)$. The sets $A(R)$ are Jordan measurable, they cover $A(Q)$, and two of them meet in a set of content zero. The function $f_{A(D)}$ is integrable on each $A(R)$, because on a large box the function that is $f_{A(D)}$ on $A(R)$ and 0 elsewhere is continuous except on the set $\partial A(D) \cup \partial A(R)$ of content zero (@thm:mult-integrable-content-zero). So by @prop:volume-additive and the volume formula,
$$ |\det A| \, L(g_D, P) \le \sum_R \int_{A(R)} f_{A(D)} = \int_{A(D)} f \le |\det A| \, U(g_D, P) . $$
Here we also used that the integral of $f_{A(D)}$ over $A(Q)$ is the integral of $f$ over $A(D)$, since $f_{A(D)}$ is 0 outside $A(D)$. The function $g_D$ is integrable on $Q$ by @prop:mult-continuous-region, so for suitable $P$ both bounds are as close as we wish to $|\det A| \int_Q g_D = |\det A| \int_D g$.
:::

::: figure fig:cov-shear {fig=n2-shear width=0.85}
A shear keeps area. (a) A rectangle cut into horizontal slices. (b) Its image under $(x, y) \mapsto (x + 0.8 y, \, y)$. Each slice slides along itself by $0.8 y$ and keeps its length, so by Fubini's theorem the parallelogram and the rectangle have the same area.
:::

If $A$ is not invertible, then $A(D)$ lies in a subspace $W$ of smaller dimension. An invertible matrix $B$ maps $W$ into the hyperplane $x_n = 0$, and a bounded part of this hyperplane lies in one thin box, so it has content zero. By @lem:cov-lipschitz-content-zero for $B^{-1}$, the set $A(D)$ has content zero, and @eq:cov-linear-volume holds with both sides 0.

## Examples

::: example ex:cov-ellipse (The area of an ellipse)
Let $a, b > 0$. The ellipse $E = \{ (x, y) : x^2/a^2 + y^2/b^2 \le 1 \}$ is the image of the unit disc $D$ under the matrix $A = \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}$: the point $(u, v)$ goes to $(au, bv)$, and $u^2 + v^2 \le 1$ exactly when $(au)^2/a^2 + (bv)^2/b^2 \le 1$. The unit disc has the area $\pi$, so by @eq:cov-linear-volume the ellipse has the area $ab\pi$. The same argument with a diagonal $3 \times 3$ matrix gives the volume $\frac43 \pi abc$ of the ellipsoid with semi-axes $a$, $b$ and $c$, once we know the volume $\frac43 \pi$ of the unit ball, which @sec:cov-spherical computes.
:::

In practice we often know the new variables as functions of the old ones, $\mathbf{u} = B\mathbf{x}$. Then $\mathbf{x} = A\mathbf{u}$ with $A = B^{-1}$, and $|\det A| = 1/|\det B|$.

::: example ex:cov-parallelogram (A parallelogram)
Let $T$ be the parallelogram bounded by the lines $x + y = 0$, $x + y = 1$, $x - 2y = 0$ and $x - 2y = 3$. We compute $\iint_T (x + y)^2 \, dA$. The new variables $u = x + y$ and $v = x - 2y$ turn $T$ into the rectangle $R = [0, 1] \times [0, 3]$. In matrix form $\mathbf{u} = B\mathbf{x}$ with
$$ B = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}, \qquad \det B = -3 , $$
so $T = A(R)$ with $A = B^{-1}$ and $|\det A| = \frac13$. The integrand is $u^2$ in the new variables. By @eq:cov-linear-integral,
$$ \iint_T (x + y)^2 \, dA = \frac13 \iint_R u^2 \, du \, dv = \frac13 \cdot \frac13 \cdot 3 = \frac13 . $$
In the old variables, $T$ is of neither type of Chapter 10 in a simple way, and the integral needs three pieces.
:::

::: pitfall pit:cov-inverse-factor
The factor in @eq:cov-linear-integral belongs to the map from the new variables to the old ones, $\mathbf{x} = A\mathbf{u}$. When the change is given as $\mathbf{u} = B\mathbf{x}$, the factor is $1/|\det B|$, not $|\det B|$. A check: the new region $R$ in @ex:cov-parallelogram has the area 3, and $T$ has the area $v(T) = \frac13 \cdot 3 = 1$. With the wrong factor, $v(T)$ would be 9.
:::

::: check chk:cov-linear
1. Find the area of the parallelogram $\{ (x, y) : 0 \le x - y \le 2, \ 0 \le x + 3y \le 4 \}$.
2. The matrix $A$ rotates the plane by an angle $\alpha$, and $D$ is a disc with centre at the origin. Show that $\iint_D f(A\mathbf{u}) \, d\mathbf{u} = \iint_D f \, dA$ for each $f$ that is continuous on $D$.
:::
