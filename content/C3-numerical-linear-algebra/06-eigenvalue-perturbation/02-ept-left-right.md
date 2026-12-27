---
title: Left and right eigenvectors
---

In this chapter $A$ is a complex $n \times n$ matrix, $x^{*}$ is the conjugate transpose, and $\lVert \cdot \rVert$ is the 2-norm.

## Left eigenvectors

::: definition def:ept-left-eigenvector (Left eigenvector)
A **left eigenvector** of $A$ for the eigenvalue $\lambda$ is a nonzero $y \in \mathbb{C}^n$ with $y^{*} A = \lambda y^{*}$. Equivalently, $A^{*} y = \bar{\lambda} y$.
:::

::: lean def:ept-left-eigenvector
:::

An ordinary eigenvector is then called a right eigenvector. Every eigenvalue has left eigenvectors, since $A^{*}$ has the conjugate eigenvalues.

A left and a right eigenvector of different eigenvalues are orthogonal: if $y^{*} A = \lambda y^{*}$ and $A x = \mu x$, then $\lambda y^{*} x = y^{*} A x = \mu y^{*} x$. For $A = V \Lambda V^{-1}$ the rows of $V^{-1}$ are left eigenvectors with $y_i^{*} x_i = 1$.

For a simple eigenvalue $y^{*} x \ne 0$. To see this, take a unit right eigenvector $x$ and a unitary $Q = [x, Q_2]$. Then
$$ Q^{*} A Q = \begin{pmatrix} \lambda & w^{*} \\ 0 & B \end{pmatrix} , \qquad w^{*} = x^{*} A Q_2 , \quad B = Q_2^{*} A Q_2 . $$ {#eq:ept-block}
When $\lambda$ is simple, $\lambda I - B$ is invertible, and $(1, w^{*} (\lambda I - B)^{-1})$ is a left eigenvector of the block matrix. Back in the original basis,
$$ y = x + Q_2 (\lambda I - B)^{-*} w , \qquad y^{*} x = 1 . $$ {#eq:ept-left-formula}
For a multiple eigenvalue with a single Jordan block, $y^{*} x = 0$ instead (@exr:ept-kappa-2x2).

## The condition number of a simple eigenvalue

C1 defined the [[eigenvalue-condition-number|condition number]] of a simple eigenvalue as $\kappa(\lambda) = \lVert y \rVert \lVert x \rVert / \lvert y^{*} x \rvert$ (@def:evc-eigenvalue-condition). It proved that $A + tE$ has an eigenvalue $\lambda(t)$ with $\lambda'(0) = y^{*} E x / y^{*} x$ (@prop:evc-condition-first-order). Differentiating $(A + t E) x(t) = \lambda(t) x(t)$, which is smooth for a simple root, gives
$$ E x + A x'(0) = \lambda'(0) x + \lambda x'(0) . $$
Multiplying by $y^{*}$ cancels the terms with $x'(0)$ and leaves $y^{*} E x = \lambda'(0) \, y^{*} x$.

The bound $\lvert \lambda'(0) \rvert \le \kappa(\lambda) \lVert E \rVert$ is attained by $E = y x^{*} / (\lVert y \rVert \lVert x \rVert)$. Its smallest value 1 is reached when $y$ is a multiple of $x$, as for every eigenvalue of a normal matrix.

For the matrix with rows $(1, c)$ and $(0, 2)$ the eigenvalue 1 has $x = e_1$ and $y = (1, -c)$, so
$$ \kappa(1) = \sqrt{1 + c^{2}} . $$ {#eq:ept-kappa-2x2}
The eigenvalue 2 has the same condition number.

In @fig:ept-random-perturbations the eigenvalues of the upper triangular $T$ of panel (b) have the condition numbers 15.8, 76.7, 177.8, 195.9 and 79.8. They move by up to $0.105$, about half the first-order estimate $195.9 \cdot 10^{-3}$.

::: figure fig:ept-random-perturbations {fig=c3-ept-random-perturbations width=0.9}
The eigenvalues of $A + E$ for 100 random complex $E$ with $\lVert E \rVert = 10^{-3}$ (grey) and of $A$ (black). (a) $A = \operatorname{diag}(1, 2, 3, 4, 5)$: the clouds have radius at most $10^{-3}$. (b) $A = T$, upper triangular with the same diagonal and every entry above the diagonal equal to 5. The clouds grow with $\kappa(\lambda_i)$, and the largest move is $0.105$.
:::

If $V$ has unit columns $x_i$, the rows $y_i^{*}$ of $V^{-1}$ give $\kappa(\lambda_i) = \lVert y_i \rVert \le \kappa(V)$. So $\kappa(V)$ bounds all the eigenvalue condition numbers at once.

## A large condition number means a nearby double eigenvalue

A large $\kappa(\lambda)$ means that $A$ is close to a matrix with a multiple eigenvalue. Wilkinson proved [@wilkinson1972]: if $\kappa(\lambda) > 1$, there is an $E$ with
$$ \lVert E \rVert \le \frac{\lVert A \rVert}{\sqrt{\kappa(\lambda)^{2} - 1}} $$ {#eq:ept-wilkinson}
such that $A + E$ has a multiple eigenvalue. For the matrix of @eq:ept-kappa-2x2 with large $c$ the bound is about $\lVert A \rVert / c \approx 1$, but the corner entry $-1 / (4 c)$ suffices (@exr:ept-wilkinson).

## The condition of an eigenvector

An eigenvector is sensitive when other eigenvalues are close. In the basis of @eq:ept-block write $Q^{*} E Q$ with the blocks $e_{11}$, $e_{12}^{*}$, $e_{21}$ and $E_{22}$. The perturbed eigenvector has the form $Q (1, p(t))$ with $p(0) = 0$. The second block row of the eigenvalue equation reads
$$ t e_{21} + (B + t E_{22}) p(t) = \lambda(t) p(t) . $$
Differentiating at $t = 0$ gives $(\lambda I - B) p'(0) = e_{21}$, so
$$ \lVert p'(0) \rVert \le \frac{\lVert E \rVert}{\sigma_{\min}(B - \lambda I)} . $$ {#eq:ept-eigenvector-condition}
The tangent of the angle between $x$ and the perturbed eigenvector is $\lVert p(t) \rVert$. For Hermitian $A$, $\sigma_{\min}(B - \lambda I)$ is the distance from $\lambda$ to the other eigenvalues. Two close eigenvalues make both eigenvectors sensitive, but not the plane they span (@sec:ept-subspaces).

`EigenCondition` in `examples/C3/pspec/` computes $\kappa(\lambda)$ at a computed eigenvalue $\mu$.

::: algorithm alg:ept-eigencondition (The condition number of an eigenvalue)
1. factor $A - \mu I = P L U$ with partial pivoting, replacing a pivot smaller than $\varepsilon_{\mathrm{mach}} \lVert A \rVert_F$ by that value
2. $x \leftarrow$ a unit start vector; three times: solve $(A - \mu I) z = x$, $x \leftarrow z / \lVert z \rVert$
3. factor $A^{*} - \bar{\mu} I$ in the same way, and find a unit $y$ by three steps of the same iteration
4. return $\kappa = 1 / \lvert y^{*} x \rvert$ with the vectors $x$ and $y$
:::

The tests check @eq:ept-kappa-2x2, and find condition numbers from 16 to $1.5 \cdot 10^{4}$ for the Grcar matrix of @sec:ept-pseudospectra.

::: check chk:ept-left-right
1. Find a left eigenvector for the eigenvalue 2 of the matrix with rows $(1, c)$ and $(0, 2)$, and check that its condition number is $\sqrt{1 + c^{2}}$.
2. Why is $\kappa(\lambda) = 1$ for every eigenvalue of a Hermitian matrix?
3. For a Hermitian matrix with eigenvalues 1, 1.001 and 5, how large can the first-order angle of the eigenvector of 1 be when $\lVert E \rVert = 10^{-6}$?
:::
