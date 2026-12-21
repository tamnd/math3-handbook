---
title: Lie algebras from matrix groups
---

Section 1.1 met the bracket as the second order term of two small rotations. This section makes that precise for the classical groups of matrices. The curves $e^{tX}$ through the identity have tangent vectors $X$, and these tangent vectors form the classical Lie algebras of Section 1.3.

## Curves in matrix groups

Four groups of real matrices go with the four classical algebras. $GL_n(\mathbb{R})$ is the group of invertible $n \times n$ matrices, and $SL_n(\mathbb{R})$ the subgroup of matrices of determinant $1$. $O_n$ is the group of orthogonal matrices, with $g^{\mathsf T} g = I$, and $SO(3)$ the rotations of $\mathbb{R}^3$, the elements of $O_3$ of determinant $1$. $Sp_{2n}(\mathbb{R})$ is the group of $2n \times 2n$ matrices with $g^{\mathsf T} J_n g = J_n$, the symplectic group of A2.

The matrix exponential of @def:matrix-exponential gives curves in these groups. By A1, the entries of $e^{tX}$ are power series in $t$ that converge for all $t$. The derivative of $e^{tX}$ is $X e^{tX}$, and $e^{tX} e^{-tX} = I$ (@thm:linear-ode). So $t \mapsto e^{tX}$ is a curve in $GL_n(\mathbb{R})$ with value $I$ and tangent vector $X$ at $t = 0$. The transpose of the series is the series of the transposes, so $(e^{X})^{\mathsf T} = e^{X^{\mathsf T}}$.

If $X \in \mathfrak{so}_n$, then $X^{\mathsf T} = -X$, and $(e^{tX})^{\mathsf T} = e^{-tX} = (e^{tX})^{-1}$. So $e^{tX} \in O_n$ for all $t$. If $X \in \mathfrak{sp}_{2n}$, then $X^{\mathsf T} J_n = J_n(-X)$. Induction gives $(X^{\mathsf T})^k J_n = J_n (-X)^k$, and summing the series gives $e^{tX^{\mathsf T}} J_n = J_n e^{-tX}$. So $(e^{tX})^{\mathsf T} J_n e^{tX} = J_n e^{-tX} e^{tX} = J_n$, and $e^{tX} \in Sp_{2n}(\mathbb{R})$. For $SL_n$ we need the determinant of an exponential.

::: proposition prop:lalg-det-exp (The determinant of an exponential)
For every real or complex $n \times n$ matrix $X$, $\det e^{X} = e^{\operatorname{tr} X}$.
:::

::: proof
View $X$ as a complex matrix. By @thm:inv-triangularization, $X = PTP^{-1}$ with $P$ invertible and $T$ upper triangular, and the diagonal of $T$ holds the eigenvalues $\lambda_1, \dots, \lambda_n$ of $X$. Then $X^k = PT^kP^{-1}$ for each $k$. The argument of @thm:exp-diagonal, with $T$ in the place of the diagonal matrix, gives $e^{X} = Pe^{T}P^{-1}$. Each power $T^k$ is upper triangular with the diagonal entries $\lambda_i^k$. So $e^{T}$ is upper triangular with the diagonal entries $e^{\lambda_i}$. By @prop:triangular-det,
$$ \det e^{X} = \det e^{T} = e^{\lambda_1} \cdots e^{\lambda_n} = e^{\lambda_1 + \dots + \lambda_n} = e^{\operatorname{tr} T} = e^{\operatorname{tr} X} , $$
since similar matrices have the same determinant and the same trace.
:::

So $\det e^{tX} = e^{t \operatorname{tr} X}$, and this is $1$ for all $t$ exactly when $\operatorname{tr} X = 0$. The curves $e^{tX}$ with $X \in \mathfrak{sl}_n$ stay in $SL_n(\mathbb{R})$.

::: example ex:lalg-exp-sl2 (Curves in SL_2)
For the basis of @eq:lalg-efh, $e^2 = 0$ gives $e^{te} = I + te$, the shear with rows $(1, t)$ and $(0, 1)$. The diagonal matrix $h$ gives $e^{th} = \operatorname{diag}(e^{t}, e^{-t})$. Both have determinant $1$. For a matrix with trace other than $0$, take $X$ with rows $(1, 1)$ and $(0, 2)$. Its eigenvalues are $1$ and $2$, and $e^{X}$ has rows $(e, e^2 - e)$ and $(0, e^2)$. Its determinant is $e^3 = e^{\operatorname{tr} X}$.
:::

## Tangent vectors at the identity

Conversely, every tangent vector to one of these groups at $I$ lies in the matching algebra. Let $g(t)$ be a curve of matrices whose entries have derivatives, with $g(0) = I$, and put $X = g'(0)$. The product rule holds for products of matrix functions, as long as the order of the factors is kept.

1. If $g(t) \in O_n$ for all $t$, the derivative of $g(t)^{\mathsf T} g(t) = I$ at $t = 0$ is $X^{\mathsf T} + X = 0$. So $X \in \mathfrak{so}_n$.
2. If $g(t) \in Sp_{2n}(\mathbb{R})$ for all $t$, the derivative of $g(t)^{\mathsf T} J_n g(t) = J_n$ at $t = 0$ is $X^{\mathsf T} J_n + J_n X = 0$. So $X \in \mathfrak{sp}_{2n}$.
3. If $g(t) \in SL_n(\mathbb{R})$ for all $t$, write $\det g(t)$ as the sum over permutations $\sigma$ of $\operatorname{sgn}(\sigma) \prod_i g_{i\sigma(i)}(t)$. For $\sigma \ne \mathrm{id}$ the product has at least two factors off the diagonal, and both vanish at $t = 0$. So its derivative at $0$ is $0$. The product of the diagonal entries has the derivative $\sum_i g_{ii}'(0) = \operatorname{tr} X$ at $0$. So $0 = (\det g)'(0) = \operatorname{tr} X$, and $X \in \mathfrak{sl}_n$.

Together with the curves $e^{tX}$, this shows that the tangent vectors at $I$ of $O_n$, $SL_n(\mathbb{R})$ and $Sp_{2n}(\mathbb{R})$ are exactly $\mathfrak{so}_n$, $\mathfrak{sl}_n(\mathbb{R})$ and $\mathfrak{sp}_{2n}(\mathbb{R})$. For $GL_n(\mathbb{R})$ they are all of $\mathfrak{gl}_n(\mathbb{R})$. The group $SO(3)$ has the same tangent vectors as $O_3$, namely $\mathfrak{so}_3$, since a curve through $I$ stays in the part of determinant $1$ (@fig:lalg-tangent).

::: figure fig:lalg-tangent {fig=a9-lalg-tangent width=0.8}
A slice of $SL_2(\mathbb{R})$ near $I$. In the space of symmetric matrices with rows $(1 + a, b)$ and $(b, 1 + d)$, the condition $(1 + a)(1 + d) - b^2 = 1$ is a surface through $I$, at the origin. Its tangent plane there is $a + d = 0$, the symmetric matrices of $\mathfrak{sl}_2(\mathbb{R})$. The curve $e^{th}$, with $a = e^{t} - 1$ and $d = e^{-t} - 1$, lies on the surface and touches the line of $h$.
:::

## The group commutator

The tangent vectors form a vector space. They are also closed under the bracket, and the group commutator shows why.

::: proposition prop:lalg-group-commutator (The group commutator)
Let $X$ and $Y$ be real $n \times n$ matrices, and put $C(t) = e^{tX} e^{tY} e^{-tX} e^{-tY}$. Then
$$ C(t) = I + t^2 [X, Y] + t^3 R(t) , $$ {#eq:lalg-group-commutator}
where each entry of $R(t)$ is a power series in $t$ that converges for all $t$. In particular $R(t)$ is bounded for $|t| \le 1$.
:::

::: proof
Each entry of the four factors is a power series in $t$ that converges for all $t$. Each entry of the product is a sum of products of such series. By @prop:ps-product it is again such a series. So $C(t) = \sum_{k \ge 0} t^k C_k$ for some matrices $C_k$, and we find $C_0$, $C_1$ and $C_2$.

Write the four factors as $I + tA_m + \frac12 t^2 A_m^2 + \dots$ for $m = 1, 2, 3, 4$, with $A_1 = X$, $A_2 = Y$, $A_3 = -X$ and $A_4 = -Y$. The constant term of the product is $C_0 = I$. The term of degree $1$ is $C_1 = A_1 + A_2 + A_3 + A_4 = 0$. The term of degree $2$ takes the $t^2$ part of one factor, or the $t$ parts of two factors $m < m'$ in their order:
$$ C_2 = \tfrac12 \sum_m A_m^2 + \sum_{m < m'} A_m A_{m'} = (X^2 + Y^2) + (XY - X^2 - XY - YX - Y^2 + XY) = XY - YX . $$
Put $R(t) = \sum_{k \ge 3} t^{k - 3} C_k$. Each entry is a power series with the same radius as the entry of $C(t)$, so it converges for all $t$. A power series is continuous inside its radius, so each entry of $R$ is bounded on $[-1, 1]$.
:::

So the four steps forward along $X$, forward along $Y$, back along $X$ and back along $Y$ do not close up. The gap is $t^2 [X, Y]$ up to terms of order $t^3$ (@fig:lalg-group-commutator). If $X$ and $Y$ are tangent vectors of a group $G$ in the list above, then $C(t) \in G$ for all $t$. The curve $s \mapsto C(\sqrt{s})$ for $s \ge 0$ has the value $I + s[X, Y] + s^{3/2} R(\sqrt{s})$, and its tangent vector at $s = 0$ is $[X, Y]$. In this way the bracket of two tangent vectors is again a tangent vector, as Section 1.3 found by algebra.

::: figure fig:lalg-group-commutator {fig=a9-lalg-group-commutator width=0.85}
The path of the group commutator in $SO(3)$ for $X = L_1$, $Y = L_2$ and $t = 0.5$, traced by the point $\mathbf{e}_1$ of the sphere and seen from the positive $x$ axis. The four arcs apply $e^{-tY}$, $e^{-tX}$, $e^{tY}$ and $e^{tX}$ in this order, so the end point is $C(t)\mathbf{e}_1 = (0.972, 0.226, 0.065)$. The path does not close. The gap has length $0.237$, and @eq:lalg-group-commutator predicts the gap $t^2 L_3 \mathbf{e}_1 = 0.25\,\mathbf{e}_2$ up to terms of order $t^3$.
:::

::: check chk:lalg-matrix-groups
1. Compute $e^{tL_3}$ and check that it lies in $SO(3)$.
2. Use @prop:lalg-det-exp to show that $e^{X}$ is invertible for every square matrix $X$.
3. For $X = e$ and $Y = f$ in $\mathfrak{sl}_2$, what is the $t^2$ term of $C(t)$?
:::
