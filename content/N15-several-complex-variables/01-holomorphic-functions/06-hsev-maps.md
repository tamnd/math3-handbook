---
title: Holomorphic maps
---

Let $\Omega \subseteq \mathbb{C}^n$ be open. A map $F = (F_1, \ldots, F_m) \colon \Omega \to \mathbb{C}^m$ is *holomorphic* if all components are in $\mathcal{O}(\Omega)$. Its derivative at $z$ is the complex $m \times n$ matrix
$$ F'(z) = \bigl( \partial_j F_i(z) \bigr)_{i, j} . $$ {#eq:hsev-matrix}
The real derivative of $F$ is the linear map $h \mapsto F'(z) h$ over $\mathbb{C}$. If $G$ is holomorphic near $F(z)$, then @thm:chain-rule-rn says that $G \circ F$ has the derivative $h \mapsto G'(F(z)) F'(z) h$. This is linear over $\mathbb{C}$. So $G \circ F$ is holomorphic, and
$$ (G \circ F)'(z) = G'(F(z)) \, F'(z) . $$ {#eq:hsev-chain}

## Two determinants

For $m = n$ the map $F$ has two determinants: $\det F'(z)$ of the complex $n \times n$ matrix, and the determinant $J_F(z)$ of the real $2n \times 2n$ matrix.

::: proposition prop:hsev-jacobian (The real Jacobian determinant) {lean="none: Mathlib has it for complex linear maps as LinearMap.det_restrictScalars"}
Let $F \colon \Omega \to \mathbb{C}^n$ be holomorphic on the open set $\Omega \subseteq \mathbb{C}^n$. Use the same order of real coordinates in the source and in the target, for example $(x_1, \ldots, x_n, y_1, \ldots, y_n)$ or $(x_1, y_1, \ldots, x_n, y_n)$. Then
$$ J_F = \lvert \det F' \rvert^2 . $$ {#eq:hsev-jacobian}
:::

::: proof
First take the order $(x_1, \ldots, x_n, y_1, \ldots, y_n)$. Write $F'(z) = A = R + iS$ with real $n \times n$ matrices. For real vectors $x, y$ we have $A(x + iy) = (Rx - Sy) + i(Sx + Ry)$. So the real matrix is the first one here:
$$ \begin{pmatrix} R & -S \\ S & R \end{pmatrix} , \qquad \begin{pmatrix} A & iA \\ S & R \end{pmatrix} , \qquad \begin{pmatrix} A & 0 \\ S & \bar A \end{pmatrix} . $$
We go to the second matrix when we add $i$ times the lower block row to the upper one. We go to the third when we subtract $i$ times the left block column from the right one, since $R - iS = \bar A$. These steps do not change the determinant. By @lem:inv-block-det for the transposed matrix, it is $\det A \cdot \det \bar A = \lvert \det A \rvert^2$.

Another order in source and target permutes the rows and the columns in the same way. The two signs cancel.
:::

So $J_F \ge 0$: holomorphic maps keep the orientation of $\mathbb{R}^{2n}$ where $\det F' \ne 0$. If $F$ is injective and $\det F'$ has no zero on $\Omega$, then $F(\Omega)$ is open and @thm:cvar-change-of-variables gives the volume $\lambda(F(\Omega)) = \int_\Omega \lvert \det F' \rvert^2 \, d\lambda$.

::: example ex:hsev-fold (A map whose image is not open)
Let $F(z, w) = (z, zw)$ on $\mathbb{C}^2$. Then
$$ F'(z, w) = \begin{pmatrix} 1 & 0 \\ w & z \end{pmatrix} , \qquad \det F' = z , \qquad J_F = \lvert z \rvert^2 . $$
The whole line $z = 0$ goes to the origin. A point $(u, v)$ with $u \ne 0$ is the image of $(u, v/u)$ only. So the image consists of all $(u, v)$ with $u \ne 0$ and of the origin. It contains $(0, 0)$ and none of the points $(0, \frac1k)$, so it is not open. The open mapping theorem fails for maps into $\mathbb{C}^2$.
:::

## Inverse and implicit functions

::: theorem thm:hsev-inverse (Inverse and implicit functions) {lean="none: Mathlib has part 1 through HasStrictFDerivAt.toOpenPartialHomeomorph, without the same form of part 2"}
1. Let $\Omega \subseteq \mathbb{C}^n$ be open, $F \colon \Omega \to \mathbb{C}^n$ holomorphic, $a \in \Omega$ and $\det F'(a) \ne 0$. Then there are open sets $U \subseteq \Omega$ with $a \in U$ and $V \subseteq \mathbb{C}^n$ such that $F \colon U \to V$ is bijective and $F^{-1} \colon V \to U$ is holomorphic. For $z \in U$ we have $(F^{-1})'(F(z)) = F'(z)^{-1}$.

2. Let $\Omega \subseteq \mathbb{C}^n \times \mathbb{C}^k$ be open, with the points $(z, w)$. Let $F \colon \Omega \to \mathbb{C}^k$ be holomorphic with $F(a, b) = 0$, and let the $k \times k$ matrix $\bigl( \partial F_i / \partial w_j (a, b) \bigr)$ be invertible. Then there are open sets $W_0 \subseteq \mathbb{C}^n$ with $a \in W_0$ and $W \subseteq \mathbb{C}^k$ with $b \in W$ and $W_0 \times W \subseteq \Omega$, and a holomorphic map $g \colon W_0 \to W$, such that for all $(z, w) \in W_0 \times W$
$$ F(z, w) = 0 \quad \text{exactly if} \quad w = g(z) . $$ {#eq:hsev-implicit}
:::

::: proof
*Part 1.* By @prop:hsev-jacobian the real derivative of $F$ at $a$ is invertible. By @thm:hsev-equivalent $F$ is smooth. The real theorem, @thm:inverse-function, gives $U$ and $V$ and an inverse of class $C^1$ on $V$. Its real derivative at $F(z)$ is the inverse of the real derivative of $F$ at $z$. This is the inverse of the map $h \mapsto F'(z) h$, and so it is linear over $\mathbb{C}$. Hence $F^{-1}$ is holomorphic.

*Part 2.* Let $\Phi(z, w) = (z, F(z, w))$ on $\Omega$. The matrix $\Phi'(a, b)$ has the blocks $I$ and $0$ above and $\partial F / \partial z$ and $\partial F / \partial w$ below, so its determinant is $\det (\partial F / \partial w)(a, b) \ne 0$. By part 1 $\Phi$ is injective on an open set $U$ that contains $(a, b)$, with a holomorphic inverse on the open set $\Phi(U)$. Choose open sets $W_1$ and $W$ with $(a, b) \in W_1 \times W \subseteq U$. Then $\Phi(W_1 \times W)$ is open, and so is
$$ W_0 = \{ z \in W_1 : (z, 0) \in \Phi(W_1 \times W) \} . $$
It contains $a$, since $\Phi(a, b) = (a, 0)$. Let $z \in W_0$. Then $(z, 0) = \Phi(z_1, w)$ for some $(z_1, w) \in W_1 \times W$, and so $z_1 = z$ and $F(z, w) = 0$. There is only one such $w \in W$, because $\Phi$ is injective. Call it $g(z)$. It is given by the last $k$ components of $\Phi^{-1}(z, 0)$, so $g$ is holomorphic.
:::

::: definition def:hsev-biholomorphic (Biholomorphic maps) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ and $D \subseteq \mathbb{C}^m$ be open and not empty. A map $F \colon \Omega \to D$ is *biholomorphic* if it is holomorphic and bijective and $F^{-1}$ is holomorphic. If such a map exists and $\Omega$ is a domain, then $D$ is a domain too, and the two are **biholomorphic domains**. A biholomorphic map $\Omega \to \Omega$ is an *automorphism* of $\Omega$. The automorphisms form the group $\operatorname{Aut}(\Omega)$.
:::

By @eq:hsev-chain, $(F^{-1})'(F(z)) \, F'(z) = I$ and $F'(z) (F^{-1})'(F(z)) = I$. So $F'(z)$ is invertible and $m = n$. For example, the affine map $z \mapsto (a_1 + r_1 z_1, \ldots, a_n + r_n z_n)$ sends $\Delta^n$ to $P(a, r)$. So all polydiscs in $\mathbb{C}^n$ are biholomorphic to each other. All balls are biholomorphic to $B_n$ too.

For $n = 1$ an injective holomorphic function has a derivative without zeros, by @prop:argp-univalent-derivative, and so its inverse is holomorphic. The same is true for injective holomorphic maps between open sets of $\mathbb{C}^n$, and Section 8.3 proves it.

## Complex submanifolds

::: definition def:hsev-submanifold (Complex submanifold) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $0 \le k \le n$. A set $M \subseteq \Omega$ is a *complex submanifold* of dimension $k$ if each $p \in M$ has an open neighborhood $U \subseteq \Omega$ with a biholomorphic map $F$ of $U$ onto an open set $V \subseteq \mathbb{C}^n$ such that
$$ F(U \cap M) = \{ \zeta \in V : \zeta_{k+1} = \cdots = \zeta_n = 0 \} . $$ {#eq:hsev-flat}
:::

If we forget the complex structure, $F$ is a slice chart in the sense of G4, @def:sie-slice-chart, with the real coordinates in the order $(x_1, y_1, \ldots, x_n, y_n)$. So $M$ is an embedded real submanifold of dimension $2k$.

::: proposition prop:hsev-equations (Submanifolds by equations) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $M \subseteq \Omega$ and $0 \le k \le n$. Then $M$ is a complex submanifold of dimension $k$ exactly if each $p \in M$ has an open neighborhood $U \subseteq \Omega$ and functions $h_1, \ldots, h_{n-k} \in \mathcal{O}(U)$ with two properties. The set of their common zeros in $U$ is $M \cap U$, and the matrix $\bigl( \partial_j h_i(p) \bigr)$ has rank $n - k$.
:::

::: proof
If $M$ is a submanifold, take the last $n - k$ components of $F$ in @eq:hsev-flat. The rows of the invertible matrix $F'(p)$ are linearly independent.

Conversely, number the coordinates such that the last $n - k$ columns of the matrix are linearly independent. Put $F(z) = (z_1, \ldots, z_k, h_1(z), \ldots, h_{n-k}(z))$. Then $\det F'(p) \ne 0$. By part 1 of @thm:hsev-inverse $F$ is biholomorphic from a smaller neighborhood of $p$ onto an open set, and @eq:hsev-flat holds there.
:::

::: example ex:hsev-cross (A curve and a cross)
For $h = zw - c$ the matrix is $(w \;\; z)$, and it is 0 only at the origin. So $\{ zw = c \}$ is a complex submanifold of dimension 1 of $\mathbb{C}^2$ if $c \ne 0$. For $c = 0$ the cross without the origin is one, too.

The cross $M$ is not a complex submanifold near the origin. Suppose that $F$ is a chart as in @eq:hsev-flat with $p = 0$. Near 0, $M$ is not one point and not open in $\mathbb{C}^2$, so $k = 1$. A small disc in $\mathbb{C}$ then corresponds to a neighborhood $N$ of 0 in $M$. A disc without one point is connected. But $N$ without 0 falls into two parts that are open in it and not empty, one on each line.
:::

::: check chk:hsev-maps
1. Let $F(z, w) = (z + w^2, w)$. Find $F'$ and the inverse map. What does $F$ do with volumes?
2. The equation $F(z, w) = w^2 - z = 0$ holds at $(1, 1)$ and at $(0, 0)$. At which point does part 2 of @thm:hsev-inverse apply, and what is $g$?
3. Is $\{ (z, w) : z^2 + w^2 = 1 \}$ a complex submanifold of $\mathbb{C}^2$?
:::
