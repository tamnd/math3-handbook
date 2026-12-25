---
title: The theorem
---

::: theorem thm:msrd-morse-sard (Morse-Sard theorem) {lean="none: Mathlib has the theorem for equal dimensions only (MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero)"}
Let $M$ and $N$ be smooth manifolds of dimensions $m$ and $n$. Let $f \colon M \to N$ be a map of class $C^k$ with an integer $k \geq \max(m - n + 1, 1)$. Then the set of the critical values of $f$ has measure zero in $N$.
:::

This is the **Morse-Sard theorem**. A. P. Morse proved it for functions and Sard for all $n$ [@morse1939; @sard1942]. For small dimensions the theorem needs the following classes.

| $m$ | $n = 1$ | $n = 2$ | $n = 3$ |
| --- | --- | --- | --- |
| $1$ | $C^1$ | $C^1$ | $C^1$ |
| $2$ | $C^2$ | $C^1$ | $C^1$ |
| $3$ | $C^3$ | $C^2$ | $C^1$ |
| $4$ | $C^4$ | $C^3$ | $C^2$ |

The rank of $df_p$ at a critical point can be any number $r < n$ with $r \leq m$. We start with $r = 0$ and reduce the other ranks to this case.

## Points of rank zero

::: proposition prop:msrd-rank-zero (Points where the differential is zero) {lean="none: Mathlib has no theorem of Morse and Sard for different dimensions"}
Let $m \geq n \geq 1$ and $k \geq m - n + 1$. Let $U \subseteq \mathbb{R}^m$ be open, $f \colon U \to \mathbb{R}^n$ of class $C^k$, and let $A$ be the set of the points $p \in U$ with $Df(p) = 0$. Then $f(A)$ has measure zero.
:::

::: proof
The partial derivatives $\partial_j f^i$ are of class $C^{k-1}$ and vanish on $A$. Apply @lem:msrd-flat to $A$ and the number $k - 1 \geq 0$. The countable set $A_0$ has a countable image. Let $A_i$ be another piece with its $C^1$ embedding $\psi \colon B \to U$ of a ball of dimension $d \leq m$. Let $\varepsilon > 0$. For the finitely many functions $\partial_j f^i$ there is one $\delta > 0$ as in @eq:msrd-flat. Let $x, y \in B$ with $\psi(y) \in A_i$ and $|x - y| < \delta$. We integrate along the segment from $y$ to $x$ as in @eq:msrd-flat-integral, for each component of $f$. This gives
$$ |f(\psi(x)) - f(\psi(y))| \leq c \, \varepsilon |x - y|^k , $$ {#eq:msrd-rank-zero}
with a constant $c$ that depends only on $m$, $n$ and $\psi$. So the map $f \circ \psi$ on the bounded set $E = \psi^{-1}(A_i) \subseteq \mathbb{R}^d$ satisfies the hypothesis of @lem:msrd-cubes with the exponent $k$. We have
$$ kn - m \geq (m - n + 1)n - m = (m - n)(n - 1) \geq 0 . $$ {#eq:msrd-order}
So $kn \geq m \geq d$, and $f(A_i) = (f \circ \psi)(E)$ has measure zero. There are countably many pieces.
:::

For $n = 1$ the set $A$ contains all critical points, and the theorem is proved for functions.

## Points of higher rank

::: proof
Proof of @thm:msrd-morse-sard. At a point of rank $r$ we make $r$ components of $f$ into coordinates and fix them. On each slice the rank is then $0$, and @prop:msrd-rank-zero applies.

If $M$ is empty or $n = 0$, there are no critical points. If $m < n$, then $f(M)$ has measure zero, as we saw in @sec:msrd-small-sets. So let $m \geq n \geq 1$. Countably many charts of $M$ whose images under $f$ lie in charts of $N$ cover $M$. So we may assume that $M = U$ is open in $\mathbb{R}^m$ and $N = \mathbb{R}^n$.

For $0 \leq r < n$ let $S_r$ be the set of the points of $U$ where $Df$ has rank exactly $r$. The critical points are the union of these sets. The set $f(S_0)$ has measure zero by @prop:msrd-rank-zero. Let $1 \leq r < n$ and $p \in S_r$. After permutations of the coordinates in $\mathbb{R}^m$ and in $\mathbb{R}^n$ the matrix $(\partial_j f^i(p))$ with $1 \leq i, j \leq r$ is invertible. The map
$$ \eta(x) = \bigl( f^1(x), \dots, f^r(x), x^{r+1}, \dots, x^m \bigr) $$
is of class $C^k$ and has an invertible derivative at $p$. So it maps a neighbourhood $V$ of $p$ bijectively to an open set $V'$, and its inverse is of class $C^k$ (@thm:inverse-function, @rem:inv-ck). Write a point of $V'$ as $(u, v)$ with $u \in \mathbb{R}^r$ and $v \in \mathbb{R}^{m-r}$. Then
$$ f \circ \eta^{-1}(u, v) = \bigl( u, g(u, v) \bigr) , \qquad D(f \circ \eta^{-1}) = \begin{pmatrix} 1 & 0 \\ \ast & D_v g \end{pmatrix} , $$ {#eq:msrd-normal-form}
where $g \colon V' \to \mathbb{R}^{n-r}$ is of class $C^k$. The rank of this matrix is $r$ plus the rank of $D_v g$. So the set $T = \eta(S_r \cap V)$ is given by the equation $D_v g = 0$. It is closed in $V'$.

Hence $T$ is a countable union of compact sets, and so is $f(S_r \cap V) = (f \circ \eta^{-1})(T)$. Fix $u \in \mathbb{R}^r$. The slice of $f(S_r \cap V)$ at $u$ is the set of the values $g(u, v)$ with $(u, v) \in T$. These are values of the map $g(u, \cdot)$ at points where its derivative is $0$. This map goes from an open set of $\mathbb{R}^{m-r}$ to $\mathbb{R}^{n-r}$, and
$$ k \geq m - n + 1 = (m - r) - (n - r) + 1 , \qquad m - r \geq n - r \geq 1 . $$
By @prop:msrd-rank-zero the slice has measure zero. By @lem:msrd-slices the set $f(S_r \cap V)$ has measure zero. Countably many of the sets $V$ cover $S_r$, so $f(S_r)$ has measure zero.
:::

::: example ex:msrd-cusp (A cusp in the plane)
Let $f(x, y) = (x, \, y^3 - 3xy)$. It has the form @eq:msrd-normal-form with $u = x$ and $g(x, y) = y^3 - 3xy$. The derivative $\partial_y g = 3y^2 - 3x$ is $0$ on the parabola $x = y^2$. So the critical points form a smooth curve, and the critical values are the points
$$ f(y^2, y) = (y^2, \, -2y^3) . $$
They form a curve with a cusp at the origin (@fig:msrd-cusp). A point $(a, b)$ has as many preimages as the equation $y^3 - 3ay = b$ has real roots: three if $b^2 < 4a^3$, and one if $b^2 > 4a^3$. For $b^2 = 4a^3$ there are two, but only one at the origin.
:::

::: figure fig:msrd-cusp {fig=g9-msrd-cusp width=0.95}
The map $(x, y) \mapsto (x, y^3 - 3xy)$. (a) The parabola of the critical points in the plane of $(x, y)$. (b) The critical values. A point inside the cusp has three preimages, and a point outside has one. The numbers count the preimages.
:::

For $n \geq 1$ the theorem gives many regular values, but such a value may have an empty preimage.

::: check chk:msrd-theorem
1. How many derivatives does the theorem need for the determinant $\mathbb{R}^{3 \times 3} \to \mathbb{R}$, and for a map from $\mathbb{R}^9$ to $\mathbb{R}^8$?
2. In which step does the proof use that $T$ is a countable union of compact sets?
3. Compute the rank of $df$ for the map of @ex:msrd-cusp at the origin. What is the rank at the other critical points?
4. Let $f \colon \mathbb{R}^3 \to \mathbb{R}^2$ be of class $C^2$. Which exponent $k - 1$ enters @lem:msrd-flat for the points of rank $0$, and how large is $kn - m$?
:::
