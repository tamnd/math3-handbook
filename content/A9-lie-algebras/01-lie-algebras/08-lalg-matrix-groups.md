---
title: Lie algebras from matrix groups
---

This section makes the picture of Section 1.1 precise for the classical groups of matrices. The curves $e^{tX}$ through the identity have tangent vectors $X$, and these tangent vectors form the classical Lie algebras of Section 1.3.

## Curves in matrix groups

We use the invertible matrices $GL_n(\mathbb{R})$, the matrices $SL_n(\mathbb{R})$ of determinant $1$, the orthogonal matrices $O_n$ with $g^{\mathsf T} g = I$, the rotations $SO(3)$ in $O_3$, and the symplectic group $Sp_{2n}(\mathbb{R})$ of A2, with $g^{\mathsf T} J_n g = J_n$.

The matrix exponential of @def:matrix-exponential gives curves in these groups. The entries of $e^{tX}$ are power series in $t$ that converge for all $t$. The derivative of $e^{tX}$ is $X e^{tX}$, and $e^{tX} e^{-tX} = I$ (@thm:linear-ode). So $t \mapsto e^{tX}$ is a curve in $GL_n(\mathbb{R})$ with value $I$ and tangent vector $X$ at $t = 0$. Also $(e^{X})^{\mathsf T} = e^{X^{\mathsf T}}$.

If $X \in \mathfrak{so}_n$, then $X^{\mathsf T} = -X$, and $(e^{tX})^{\mathsf T} = e^{-tX} = (e^{tX})^{-1}$. So $e^{tX} \in O_n$. If $X \in \mathfrak{sp}_{2n}$, then $X^{\mathsf T} J_n = J_n(-X)$. Induction gives $(X^{\mathsf T})^k J_n = J_n (-X)^k$, and summing the series gives $e^{tX^{\mathsf T}} J_n = J_n e^{-tX}$. So $(e^{tX})^{\mathsf T} J_n e^{tX} = J_n e^{-tX} e^{tX} = J_n$, and $e^{tX} \in Sp_{2n}(\mathbb{R})$.

::: proposition prop:lalg-det-exp (The determinant of an exponential)
For every real or complex $n \times n$ matrix $X$, $\det e^{X} = e^{\operatorname{tr} X}$.
:::

::: proof
By @thm:inv-triangularization over $\mathbb{C}$, $X = PTP^{-1}$ with $T$ upper triangular with the eigenvalues $\lambda_1, \dots, \lambda_n$ on its diagonal. The argument of @thm:exp-diagonal, with $T$ in the place of the diagonal matrix, gives $e^{X} = Pe^{T}P^{-1}$. Since $T^k$ is upper triangular with the diagonal entries $\lambda_i^k$, $e^{T}$ is upper triangular with the diagonal entries $e^{\lambda_i}$. By @prop:triangular-det,
$$ \det e^{X} = \det e^{T} = e^{\lambda_1} \cdots e^{\lambda_n} = e^{\lambda_1 + \dots + \lambda_n} = e^{\operatorname{tr} T} = e^{\operatorname{tr} X} , $$
since similar matrices have the same determinant and the same trace.
:::

So $\det e^{tX} = e^{t \operatorname{tr} X}$, and the curves $e^{tX}$ with $X \in \mathfrak{sl}_n$ stay in $SL_n(\mathbb{R})$.

::: example ex:lalg-exp-sl2 (Curves in SL_2)
For the basis of @eq:lalg-efh, $e^2 = 0$ gives $e^{te} = I + te$, the shear with rows $(1, t)$ and $(0, 1)$. The diagonal matrix $h$ gives $e^{th} = \operatorname{diag}(e^{t}, e^{-t})$. Both have determinant $1$. For a matrix with trace other than $0$, take $X$ with rows $(1, 1)$ and $(0, 2)$. Its eigenvalues are $1$ and $2$, and $e^{X}$ has rows $(e, e^2 - e)$ and $(0, e^2)$. Its determinant is $e^3 = e^{\operatorname{tr} X}$.
:::

## Tangent vectors at the identity

Conversely, let $g(t)$ be a differentiable curve of matrices with $g(0) = I$, and put $X = g'(0)$. The product rule holds for matrix functions, with the order of the factors kept.

1. If $g(t) \in O_n$ for all $t$, the derivative of $g(t)^{\mathsf T} g(t) = I$ at $t = 0$ is $X^{\mathsf T} + X = 0$. So $X \in \mathfrak{so}_n$.
2. If $g(t) \in Sp_{2n}(\mathbb{R})$ for all $t$, the derivative of $g(t)^{\mathsf T} J_n g(t) = J_n$ at $t = 0$ is $X^{\mathsf T} J_n + J_n X = 0$. So $X \in \mathfrak{sp}_{2n}$.
3. If $g(t) \in SL_n(\mathbb{R})$ for all $t$, write $\det g(t)$ as the sum over permutations $\sigma$ of $\operatorname{sgn}(\sigma) \prod_i g_{i\sigma(i)}(t)$. For $\sigma \ne \mathrm{id}$ the product has two factors that vanish at $t = 0$, so its derivative there is $0$. The product of the diagonal entries has the derivative $\operatorname{tr} X$ at $0$. So $0 = (\det g)'(0) = \operatorname{tr} X$, and $X \in \mathfrak{sl}_n$.

With the curves $e^{tX}$, the tangent vectors at $I$ of $O_n$, $SL_n(\mathbb{R})$ and $Sp_{2n}(\mathbb{R})$ are exactly $\mathfrak{so}_n$, $\mathfrak{sl}_n(\mathbb{R})$ and $\mathfrak{sp}_{2n}(\mathbb{R})$, and those of $GL_n(\mathbb{R})$ are all of $\mathfrak{gl}_n(\mathbb{R})$. $SO(3)$ has the tangent vectors $\mathfrak{so}_3$ of $O_3$ (@fig:lalg-tangent).

::: figure fig:lalg-tangent {fig=a9-lalg-tangent width=0.8}
A slice of $SL_2(\mathbb{R})$ near $I$. In the space of symmetric matrices with rows $(1 + a, b)$ and $(b, 1 + d)$, the condition $(1 + a)(1 + d) - b^2 = 1$ is a surface through $I$, at the origin. Its tangent plane there is $a + d = 0$, the symmetric matrices of $\mathfrak{sl}_2(\mathbb{R})$. The curve $e^{th}$, with $a = e^{t} - 1$ and $d = e^{-t} - 1$, lies on the surface and touches the line of $h$.
:::

## The group commutator

The group commutator shows why the tangent vectors are closed under the bracket.

::: proposition prop:lalg-group-commutator (The group commutator)
Let $X$ and $Y$ be real $n \times n$ matrices, and put $C(t) = e^{tX} e^{tY} e^{-tX} e^{-tY}$. Then
$$ C(t) = I + t^2 [X, Y] + t^3 R(t) , $$ {#eq:lalg-group-commutator}
where each entry of $R(t)$ is a power series in $t$ that converges for all $t$. In particular $R(t)$ is bounded for $|t| \le 1$.
:::

::: proof
Each entry of the four factors is a power series in $t$ that converges for all $t$, and by @prop:ps-product so is each entry of the product. So $C(t) = \sum_{k \ge 0} t^k C_k$ for some matrices $C_k$. Write the four factors as $I + tA_m + \frac12 t^2 A_m^2 + \dots$ for $m = 1, 2, 3, 4$, with $A_1 = X$, $A_2 = Y$, $A_3 = -X$ and $A_4 = -Y$. Then $C_0 = I$ and $C_1 = A_1 + A_2 + A_3 + A_4 = 0$. The term of degree $2$ takes the $t^2$ part of one factor, or the $t$ parts of two factors $m < m'$ in their order:
$$ C_2 = \tfrac12 \sum_m A_m^2 + \sum_{m < m'} A_m A_{m'} = (X^2 + Y^2) + (XY - X^2 - XY - YX - Y^2 + XY) = XY - YX . $$
Put $R(t) = \sum_{k \ge 3} t^{k - 3} C_k$. Its entries converge for all $t$, as those of $C(t)$ do, so they are continuous and bounded on $[-1, 1]$.
:::

So the four steps along $X$, $Y$, $-X$ and $-Y$ do not close up. The gap is $t^2 [X, Y]$ up to terms of order $t^3$ (@fig:lalg-group-commutator). If $X$ and $Y$ are tangent vectors of a group $G$ in the list above, then $C(t) \in G$ for all $t$. The curve $s \mapsto C(\sqrt{s})$ for $s \ge 0$ has the value $I + s[X, Y] + s^{3/2} R(\sqrt{s})$, and its tangent vector at $s = 0$ is $[X, Y]$. So the bracket of two tangent vectors is again a tangent vector.

::: figure fig:lalg-group-commutator {fig=a9-lalg-group-commutator width=0.85}
The path of the group commutator in $SO(3)$ for $X = L_1$, $Y = L_2$ and $t = 0.5$, traced by the point $\mathbf{e}_1$ of the sphere and seen from the positive $x$ axis. The four arcs apply $e^{-tY}$, $e^{-tX}$, $e^{tY}$ and $e^{tX}$ in this order, so the end point is $C(t)\mathbf{e}_1 = (0.972, 0.226, 0.065)$. The path does not close. The gap has length $0.237$, and @eq:lalg-group-commutator predicts the gap $t^2 L_3 \mathbf{e}_1 = 0.25\,\mathbf{e}_2$ up to terms of order $t^3$.
:::

::: check chk:lalg-matrix-groups
1. Compute $e^{tL_3}$ and check that it lies in $SO(3)$.
2. Use @prop:lalg-det-exp to show that $e^{X}$ is invertible for every square matrix $X$.
3. For $X = e$ and $Y = f$ in $\mathfrak{sl}_2$, what is the $t^2$ term of $C(t)$?
:::
