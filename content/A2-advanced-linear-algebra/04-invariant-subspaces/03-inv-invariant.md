---
title: Invariant subspaces
---

From now on, $T$ is an operator on $V$: a linear map from $V$ to $V$. An eigenvector spans a line that $T$ maps into itself. This section studies all subspaces with this property.

::: definition def:inv-invariant-subspace (Invariant subspace)
A subspace $U$ of $V$ is an **invariant subspace** of $T$, or is invariant under $T$, when $Tu$ is in $U$ for each $u$ in $U$.
:::

::: lean def:inv-invariant-subspace
:::

::: example ex:inv-first-invariant (First examples)
1. The subspaces $\{0\}$ and $V$ are invariant under each operator.
2. The kernel $\ker T$ is invariant: for $u$ in $\ker T$, $Tu = 0$ is in $\ker T$.
3. The image $\operatorname{im} T$ is invariant: each $Tu$ is in $\operatorname{im} T$, whatever $u$ is.
4. Each eigenspace $E_\lambda$ is invariant: for $u$ in $E_\lambda$, $Tu = \lambda u$ is in $E_\lambda$.
5. In the opening example, the plane $z = 0$ is invariant under $A$, and the line of $e_3$ is not.
:::

To show that a subspace $U = \operatorname{span}(u_1, \dots, u_m)$ is invariant, it is enough to show that each $Tu_i$ is in $U$. Then $T(c_1 u_1 + \dots + c_m u_m) = c_1 Tu_1 + \dots + c_m Tu_m$ is in $U$.

::: proposition prop:inv-eigen-line (Invariant lines)
Let $v \neq 0$. The line $\operatorname{span}(v)$ is invariant under $T$ exactly when $v$ is an eigenvector of $T$.
:::

::: proof
The line is invariant exactly when $Tv$ is in $\operatorname{span}(v)$, that is, when $Tv = \lambda v$ for a scalar $\lambda$.
:::

::: lean prop:inv-eigen-line
:::

A vector $v$ that is not an eigenvector leaves its line. Each invariant subspace that contains $v$ then contains $Tv$, then $T^2 v$, and so on. The next proposition finds the smallest such subspace.

::: proposition prop:inv-smallest-invariant (The invariant subspace of a vector) {lean="none: this library has not stated it yet: the proof needs the first index d of a linear dependence among the vectors T to the j of v"}
Let $V$ be finite-dimensional, let $v \neq 0$, and let $d$ be the first index for which $T^d v$ is in $\operatorname{span}(v, Tv, \dots, T^{d-1} v)$. Then $U = \operatorname{span}(v, Tv, \dots, T^{d-1} v)$ is invariant under $T$, it has dimension $d$, and it is contained in each invariant subspace of $T$ that contains $v$.
:::

::: proof
The index $d$ exists, because $V$ has no independent list longer than $\dim V$. By the choice of $d$, the vectors $v, \dots, T^{d-1} v$ are linearly independent (A1, @prop:add-vector), so $\dim U = d$. The operator $T$ maps $T^i v$ to $T^{i+1} v$. For $i < d - 1$ this is one of the vectors that span $U$, and for $i = d - 1$ it is in $U$ by the choice of $d$. So $U$ is invariant. If $W$ is invariant and contains $v$, then by induction it contains each $T^i v$, and so it contains $U$.
:::

Chapter 7 calls $U$ the cyclic subspace of $v$ and builds the rational canonical form from such subspaces. For an eigenvector, $d = 1$ and $U$ is its line.

::: definition def:inv-restriction (Restriction)
Let $U$ be invariant under $T$. The **restriction** of $T$ to $U$ is the operator $T|_U \colon U \to U$ given by $T|_U(u) = Tu$.
:::

::: lean def:inv-restriction
:::

The restriction is linear because $T$ is, and it is an operator on $U$ because $U$ is invariant. Its eigenvectors are the eigenvectors of $T$ that lie in $U$. In the opening example, the restriction of $A$ to the plane $z = 0$ has the matrix $\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ in the basis $e_1, e_2$.

::: example ex:inv-rotations (Rotations)
1. Let $R$ be the rotation of $\mathbb{R}^2$ by an angle $\theta$ that is not a multiple of $\pi$. It turns each nonzero vector off its line, so it has no eigenvector and no invariant line. Its only invariant subspaces are $\{0\}$ and $\mathbb{R}^2$.
2. Let $R$ be a rotation of $\mathbb{R}^3$ by such an angle $\theta$ about the line $L$ through a unit vector $a$. Then $L$ is invariant, and $R|_L$ is the identity. The plane $L^\perp$ is invariant, because $R$ keeps right angles to $a$, and $R|_{L^\perp}$ is the rotation of the plane by $\theta$. @fig:inv-rotation-invariant shows both. These two are the only invariant subspaces other than $\{0\}$ and $\mathbb{R}^3$ (@exr:inv-rotation).
:::

::: figure fig:inv-rotation-invariant {fig=a2-inv-rotation-invariant width=0.6}
A rotation of $\mathbb{R}^3$ about the axis $L$. Each vector of $L$ stays fixed, and the plane $L^\perp$ turns in itself: $x$ goes to $Rx$, in the same plane.
:::

::: example ex:inv-derivative (The derivative)
Let $D$ be the derivative on the space $\mathcal{P}_n$ of the polynomials of degree at most $n$. The derivative of a polynomial of degree at most $k$ has degree at most $k - 1$. So each $\mathcal{P}_k$ with $k \leq n$ is invariant under $D$, and these spaces form a chain $\mathcal{P}_0 \subset \mathcal{P}_1 \subset \dots \subset \mathcal{P}_n$. By @exr:inv-derivative, they and $\{0\}$ are all the invariant subspaces. For $v = x^n$, the subspace of @prop:inv-smallest-invariant is all of $\mathcal{P}_n$, with $d = n + 1$.
:::

::: example ex:inv-shift (The shift)
Let $S$ be the shift $S(x_1, x_2, \dots, x_n) = (0, x_1, \dots, x_{n-1})$ on $F^n$. The vectors whose first $j$ entries are $0$ form an invariant subspace, for $j = 0, \dots, n$: the shift moves the zeros to the right, and adds one more. The only eigenvalue is $0$, and the only eigenvectors are the multiples of $e_n$.
:::

::: proposition prop:inv-sum-intersection (Sums and intersections)
If $U$ and $W$ are invariant under $T$, then $U + W$ and $U \cap W$ are invariant under $T$. Each subspace that is invariant under $T$ is invariant under $T - \lambda I$ for each scalar $\lambda$, and under $T^2$.
:::

::: proof
$T(u + w) = Tu + Tw$ is in $U + W$. If $v$ is in $U$ and in $W$, then $Tv$ is in both. For $u$ in $U$, $(T - \lambda I)u = Tu - \lambda u$ is in $U$, and $T^2 u = T(Tu)$ is in $U$.
:::

::: lean prop:inv-sum-intersection
:::

::: pitfall pit:inv-not-fixed (Invariant does not mean fixed)
An invariant subspace goes into itself as a whole, but its vectors can move. The rotation of @ex:inv-rotations keeps the plane $L^\perp$ and fixes no nonzero vector of it. And $T$ need not map $U$ onto $U$: the zero operator keeps each subspace and maps it to $\{0\}$.
:::

::: check chk:inv-invariant
Is the line through $(1, 1)$ invariant under $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$? Under $\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$?
:::
