---
title: The space of positive definite matrices
---

Covariance matrices, diffusion tensors and Gram matrices are points of the space $\mathcal{P}_n$ of the positive definite symmetric $n \times n$ matrices. The set $\mathcal{P}_n$ is open and convex in $\operatorname{Sym}(n)$. For $V, W \in \operatorname{Sym}(n) = T_A\mathcal{P}_n$ let
$$ \langle V, W \rangle_A = \operatorname{tr} (A^{-1} V A^{-1} W) . $$ {#eq:rsym-spd-metric}
This is the **affine-invariant metric**, whose norm is in @ex:rsym-inverse. The name comes from the invariance under each change of coordinates of $\mathbb{R}^n$, which acts by $A \mapsto gAg^{\mathsf{T}}$.

::: theorem thm:rsym-spd (Positive definite matrices)
Let $n \ge 1$, and let $G$ be the component of $1$ in $\mathrm{GL}(n, \mathbb{R})$.

1. The maps $A \mapsto gAg^{\mathsf{T}}$ for $g \in \mathrm{GL}(n, \mathbb{R})$ are isometries, and $G$ is transitive. $\mathcal{P}_n = G/\mathrm{SO}(n)$ is a symmetric space with $s_P(A) = PA^{-1}P$.
2. $\exp_1(V) = e^V$. For $A, B \in \mathcal{P}_n$ there is exactly one geodesic $\gamma$ with $\gamma(0) = A$ and $\gamma(1) = B$:
$$ \gamma(t) = A^{1/2} \big( A^{-1/2} B A^{-1/2} \big)^t A^{1/2} , \qquad d(A, B) = \Big( \sum_{i=1}^n (\log \lambda_i)^2 \Big)^{1/2} , $$ {#eq:rsym-spd-distance}
where $\lambda_1, \dots, \lambda_n$ are the eigenvalues of $A^{-1}B$.
3. At the point $1$ we have $R(V, W)Z = -\frac{1}{4}[[V, W], Z]$, so
$$ K(V, W) = \tfrac{1}{4} \operatorname{tr} \big( [V, W]^2 \big) \le 0 $$ {#eq:rsym-spd-curvature}
for orthonormal $V, W$. The space $\mathcal{P}_n$ is a Hadamard manifold.
:::

::: proof
*Part 1.* With $A' = gAg^{\mathsf{T}}$ and $V' = gVg^{\mathsf{T}}$ we have $A'^{-1}V' = (g^{\mathsf{T}})^{-1}A^{-1}Vg^{\mathsf{T}}$. So the traces agree. Each $A \in \mathcal{P}_n$ is $gg^{\mathsf{T}}$ with $g = A^{1/2} = \exp(\frac{1}{2}\log A) \in G$. By @ex:rsym-inverse $s_1(A) = A^{-1}$ is the symmetry at $1$. By @eq:rsym-conjugate with $\varphi(A) = P^{1/2}AP^{1/2}$ we get $s_P(A) = PA^{-1}P$.

Let $\sigma(g) = (g^{\mathsf{T}})^{-1}$ on $G$. On $G$ the determinant is positive, so $G^\sigma = G \cap \mathrm{O}(n) = \mathrm{SO}(n)$. This is also the stabilizer of $1$. So $(G, \mathrm{SO}(n))$ is a symmetric pair, $\mathfrak{p} = \operatorname{Sym}(n)$, and $G/\mathrm{SO}(n) \to \mathcal{P}_n$, $g \mapsto gg^{\mathsf{T}}$, is a diffeomorphism by @thm:lgp-homogeneous. An element $X \in \mathfrak{p}$ is the tangent vector
$$ \tfrac{d}{dt}\Big|_{t=0} e^{tX} \cdot 1 \cdot (e^{tX})^{\mathsf{T}} = 2X . $$ {#eq:rsym-two}

*Part 3, the curvature.* Let $V = 2X$, $W = 2Y$ and $Z = 2T$. By @eq:rsym-curvature $R(V, W)Z = -2[[X, Y], T] = -\frac{1}{4}[[V, W], Z]$. For orthonormal $V, W$
$$ K(V, W) = -\tfrac{1}{4}\operatorname{tr}([[V, W], W]V) = -\tfrac{1}{4}\operatorname{tr}([V, W][W, V]) = \tfrac{1}{4}\operatorname{tr}([V, W]^2) . $$
The matrix $C = [V, W]$ is skew, so $\operatorname{tr}(C^2) = -\operatorname{tr}(CC^{\mathsf{T}}) \le 0$. By homogeneity $K \le 0$ everywhere.

*Part 2.* By @thm:rsym-curvature and @eq:rsym-two the geodesic from $1$ with the velocity $V = 2X$ is $e^{tX}e^{tX} = e^{tV}$. So $\exp_1(V) = e^V$. By the spectral theorem $V \mapsto e^V$ is a bijection from $\operatorname{Sym}(n)$ onto $\mathcal{P}_n$, with the inverse $\log$. So there is exactly one geodesic from $1$ to $B$, which is $B^t$. It is the shortest, and $d(1, B) = |\log B|$ is the root of the sum of the squares $(\log \lambda_i)^2$ for the eigenvalues of $B$. The isometry given by $g = A^{1/2}$ moves this to $A$. The matrix $A^{-1/2}BA^{-1/2}$ has the eigenvalues of $A^{-1}B$. By @thm:chad-cartan-hadamard $\exp_1$ is a covering. It is injective, so $\mathcal{P}_n$ is simply connected and a Hadamard manifold.
:::

The factor $2$ in @eq:rsym-two is easy to lose. The number $\frac{1}{4}$ in the curvature belongs to it.

::: figure fig:rsym-cone {fig=g8-rsym-cone width=0.85}
The cone $\mathcal{P}_2$, with the coordinates $x = \frac{1}{2}(a_{11} - a_{22})$, $y = a_{12}$, $z = \frac{1}{2}(a_{11} + a_{22})$, so that $\det A = z^2 - x^2 - y^2$. The surface is $\det A = 1$, up to the distance $1.6$ from the matrix $1$. The curves are geodesics $e^{tV}$ from $1$. For $\operatorname{tr} V = 0$ they stay in the surface. The dashed line is $e^t \cdot 1$.
:::

## Splitting off the determinant

::: proposition prop:rsym-spd-one (Determinant one)
Let $n \ge 2$ and $\mathcal{P}_n^1 = \{A \in \mathcal{P}_n : \det A = 1\}$.

1. The map $(t, A) \mapsto e^{t/\sqrt{n}}A$ is an isometry from $\mathbb{R} \times \mathcal{P}_n^1$ onto $\mathcal{P}_n$.
2. $\mathcal{P}_n^1 = \mathrm{SL}(n, \mathbb{R})/\mathrm{SO}(n)$ is a symmetric space of noncompact type and a Hadamard manifold.
:::

::: proof
*Part 1.* The inverse is $B \mapsto (\frac{1}{\sqrt{n}}\log\det B, (\det B)^{-1/n}B)$. The tangent vectors of $\mathcal{P}_n^1$ at $A$ are the $V$ with $\operatorname{tr}(A^{-1}V) = 0$. The derivative of the map takes $(r, V)$ to a vector $V'$ at $A' = e^{t/\sqrt{n}}A$ with $A'^{-1}V' = \frac{r}{\sqrt{n}} + A^{-1}V$. The trace of its square is $r^2 + |V|_A^2$.

*Part 2.* A factor of a product is totally geodesic, closed here, and $s_P$ takes $\mathcal{P}_n^1$ to itself for $\det P = 1$. So $\mathcal{P}_n^1$ is a symmetric space. It is diffeomorphic to $\{V \in \operatorname{Sym}(n) : \operatorname{tr} V = 0\}$ by $\log$, so it is a Hadamard manifold. Each $g \in \mathrm{SL}(n, \mathbb{R})$ is $(gg^{\mathsf{T}})^{1/2}k$ with $k \in \mathrm{SO}(n)$. So $\mathrm{SL}(n, \mathbb{R})$ is connected, and the proof of @thm:rsym-spd gives the pair with $\mathfrak{p} = \{X \in \operatorname{Sym}(n) : \operatorname{tr} X = 0\}$. Since $K \le 0$, $\operatorname{Ric}(X, X) = 0$ holds only if $[X, Y] = 0$ for all $Y \in \mathfrak{p}$. Then $X$ is a multiple of $1$ with trace $0$, so $X = 0$. Hence $\operatorname{Ric} < 0$.
:::

::: example ex:rsym-spd2 (Two by two)
In $\mathcal{P}_2^1$ at the point $1$ let $V = \frac{1}{\sqrt{2}}\operatorname{diag}(1, -1)$ and $W = \frac{1}{\sqrt{2}}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. They are orthonormal, since $\operatorname{tr} V^2 = \operatorname{tr} W^2 = 1$. We get $[V, W] = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, whose square has the trace $-2$. So $K = -\frac{1}{2}$, and $\mathcal{P}_2^1$ is the hyperbolic plane with all lengths multiplied by $\sqrt{2}$.

This agrees with the distances. The matrix $g = \operatorname{diag}(e^{1/2}, e^{-1/2})$ moves $i$ to $ei$, by the distance $1$ in $\mathbb{H}^2$. In $\mathcal{P}_2^1$ it moves $1$ to $\operatorname{diag}(e, \frac{1}{e})$, by the distance $\sqrt{1 + 1} = \sqrt{2}$.
:::

Along a geodesic the determinant is $\det \gamma(t) = (\det A)^{1-t}(\det B)^t$ (@exr:rsym-determinant). The straight segment from $A$ to $B$ has a larger determinant in between. In @fig:rsym-ellipses the matrices are drawn as ellipses.

::: figure fig:rsym-ellipses {fig=g8-rsym-ellipses width=1.0}
From $A$ to $B$, drawn as the ellipses $\{A^{1/2}u : |u| = 1\}$. Both have the area $\pi$, the half axes $2$ and $\frac{1}{2}$, and long axes at the angle $60°$. Top: the geodesic of @eq:rsym-spd-distance at $t = 0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$. All areas are $\pi$. Bottom: the segment $(1 - t)A + tB$. Its middle ellipse has the area $1.907\pi$.
:::

## Other spaces of matrices

The same steps give the spaces of the table. In each row $G$ and $G^*$ are groups of matrices, and $\sigma$ is $g \mapsto DgD$ with a diagonal matrix $D$ of signs, or $g \mapsto \bar{g}$, or the exchange of two factors.

| Space | $G/K$ | Dimension | Rank | Dual space |
| --- | --- | --- | --- | --- |
| sphere $S^n$ | $\mathrm{SO}(n + 1)/\mathrm{SO}(n)$ | $n$ | $1$ | $\mathbb{H}^n$ |
| $\mathbb{CP}^n$ | $\mathrm{SU}(n + 1)/\mathrm{S}(\mathrm{U}(1) \times \mathrm{U}(n))$ | $2n$ | $1$ | $\mathrm{SU}(1, n)/K$ |
| oriented $p$-planes in $\mathbb{R}^{p+q}$ | $\mathrm{SO}(p + q)/(\mathrm{SO}(p) \times \mathrm{SO}(q))$ | $pq$ | $\min(p, q)$ | $\mathrm{SO}(p, q)_0/K$ |
| group $\mathrm{SU}(n)$ | $\mathrm{SU}(n)^2/\mathrm{SU}(n)$ | $n^2 - 1$ | $n - 1$ | $\mathrm{SL}(n, \mathbb{C})/\mathrm{SU}(n)$ |
| $\mathrm{SU}(n)/\mathrm{SO}(n)$ | the same | $\frac{(n - 1)(n + 2)}{2}$ | $n - 1$ | $\mathcal{P}_n^1$ |

The next section defines and computes the rank. The last row is @eq:rsym-dual for $\mathcal{P}_n^1$: the matrices $U + iX$ with $U$ skew and $X$ symmetric of trace $0$ form $\mathfrak{su}(n)$.

::: check chk:rsym-spd
1. Compute $d(1, 4 \cdot 1)$ in $\mathcal{P}_2$ and in $\mathcal{P}_3$.
2. For which $V, W \in \operatorname{Sym}(n)$ is $K(V, W) = 0$ at the point $1$?
3. Is the segment $(1 - t) \cdot 1 + tB$ a geodesic up to its parameter, for $B = 4 \cdot 1$ and for $B = \operatorname{diag}(1, 4)$?
:::
