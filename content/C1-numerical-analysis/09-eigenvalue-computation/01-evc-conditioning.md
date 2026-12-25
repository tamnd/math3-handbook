---
title: The condition of an eigenvalue
---

Every method of this chapter computes the eigenvalues of a nearby matrix $A + E$, with $\lVert E \rVert$ a modest multiple of $u \lVert A \rVert$. So the first question is how far the eigenvalues of $A + E$ can be from those of $A$. A2 gave one answer. By the theorem of Bauer and Fike (@prop:man-bauer-fike), if $A = V \Lambda V^{-1}$, every eigenvalue of $A + E$ lies within $\kappa_2(V) \lVert E \rVert_2$ of an eigenvalue of $A$. This bound treats all eigenvalues alike, and it needs a full set of eigenvectors. We now look at one eigenvalue at a time.

## The condition number

A [left eigenvector]{.idx} of $A$ for the eigenvalue $\lambda$ is a nonzero $y$ with $y^{*} A = \lambda y^{*}$, that is, an eigenvector of $A^{*}$ for $\bar\lambda$. An eigenvalue is [simple]{.idx} if it is a simple root of the characteristic polynomial.

::: definition def:evc-eigenvalue-condition (Condition number of an eigenvalue)
Let $\lambda$ be a simple eigenvalue of $A$, with a right eigenvector $x$ and a left eigenvector $y$. The **condition number of the eigenvalue** $\lambda$ is
$$ \kappa(\lambda) = \frac{\lVert y \rVert_2 \, \lVert x \rVert_2}{\lvert y^{*} x \rvert} . $$ {#eq:evc-condition}
:::

::: lean def:evc-eigenvalue-condition
:::

The number does not change when $x$ or $y$ is scaled, and $\kappa(\lambda) \ge 1$ by the Cauchy-Schwarz inequality. The denominator is not zero. Since $\lambda$ is simple, $\mathbb{C}^{n}$ is the direct sum of the line of $x$ and the range of $A - \lambda I$. The row $y^{*}$ is zero on that range, because $y^{*}(A - \lambda I) = 0$. If also $y^{*} x = 0$, then $y^{*}$ is zero on all of $\mathbb{C}^{n}$, and $y = 0$.

Example: for $A = \begin{pmatrix} 1 & a \\ 0 & 2 \end{pmatrix}$ and $\lambda = 1$, $x = (1, 0)$ and $y = (1, -a)$, so $y^{*} x = 1$ and $\kappa(1) = \sqrt{1 + a^{2}}$. For $a = 50$ the eigenvalue 1 is about 50 times more sensitive than the entries.

::: proposition prop:evc-condition-first-order (First-order change of an eigenvalue) {lean="none: the proof needs the implicit function theorem for a simple root of the characteristic polynomial, and it is long"}
Let $\lambda$ be a simple eigenvalue of $A$, with right and left eigenvectors $x$ and $y$, and let $E$ be a matrix. For small $\lvert t \rvert$, $A + tE$ has an eigenvalue $\lambda(t)$ that depends smoothly on $t$, with $\lambda(0) = \lambda$ and
$$ \lambda'(0) = \frac{y^{*} E x}{y^{*} x} , \qquad \lvert \lambda(t) - \lambda \rvert \le \kappa(\lambda) \, \lVert E \rVert_2 \, \lvert t \rvert + O(t^{2}) . $$ {#eq:evc-first-order}
:::

::: proof
The characteristic polynomial $p(t, z) = \det(A + tE - zI)$ is a polynomial in $t$ and $z$, and $\partial p / \partial z \ne 0$ at $(0, \lambda)$ because $\lambda$ is a simple root. By the implicit function theorem there is a smooth $\lambda(t)$ with $p(t, \lambda(t)) = 0$ and $\lambda(0) = \lambda$. The matrix $A + tE - \lambda(t) I$ has rank $n - 1$ near $t = 0$, so a column of its adjugate is a smooth eigenvector $x(t)$ with $x(0) = x$ after scaling. Differentiate $(A + tE) x(t) = \lambda(t) x(t)$ at $t = 0$:
$$ E x + A x'(0) = \lambda'(0) x + \lambda x'(0) . $$
Multiply on the left by $y^{*}$. The terms $y^{*} A x'(0)$ and $\lambda y^{*} x'(0)$ are equal, so $y^{*} E x = \lambda'(0) \, y^{*} x$. Finally $\lvert y^{*} E x \rvert \le \lVert y \rVert_2 \lVert E \rVert_2 \lVert x \rVert_2$, and Taylor's formula gives the bound.
:::

The bound is attained to first order: for $E = y x^{*} / (\lVert y \rVert_2 \lVert x \rVert_2)$ we get $\lVert E \rVert_2 = 1$ and $\lvert y^{*} E x \rvert = \lVert y \rVert_2 \lVert x \rVert_2$. In floating point $\lVert E \rVert_2 \approx u \lVert A \rVert_2$, so a backward stable method computes $\lambda$ with an error of about $\kappa(\lambda) \, u \lVert A \rVert_2$. For the triangular matrix of @fig:evc-opening the condition numbers run from $2 \cdot 10^{6}$ to $2.7 \cdot 10^{7}$, and the observed moves are about $0.6$ of the bound.

## Normal matrices

For a [[normal-operator|normal]] matrix the eigenvectors can be chosen orthonormal, and then the left eigenvector of $\lambda$ is the right one: $A^{*} x = \bar\lambda x$. So $y = x$ and $\kappa(\lambda) = 1$ for every simple eigenvalue. This agrees with Bauer and Fike, since $V$ is unitary. For Hermitian matrices there is an exact statement, not only to first order: by Weyl (@cor:man-weyl), $\lvert \lambda_k(A + E) - \lambda_k(A) \rvert \le \lVert E \rVert_2$ for each $k$, and multiple eigenvalues are no worse. The eigenvalues of symmetric matrices are always well conditioned, and much of the chapter uses this.

## Jordan blocks

A multiple eigenvalue without a full set of eigenvectors behaves far worse. A2 showed (@prop:jor-perturbation) that $\varepsilon$ in the corner $(n, 1)$ of the [[jordan-block|Jordan block]] $J_n(0)$ moves its eigenvalue to the $n$ points $\varepsilon^{1/n} e^{2\pi i k/n}$. For $n = 6$ and $\varepsilon = 10^{-6}$ this is a move of $0.1$. The next result shows that no small change does worse.

::: proposition prop:evc-jordan-perturbation (A Jordan block under any small change) {lean="none: the proof needs a bound of the determinant of a perturbed Jordan block, and it is long"}
Let $J = J_n(\lambda)$ be a Jordan block, and let $\lVert E \rVert_2 = \varepsilon \le 1/n$. Then every eigenvalue $\mu$ of $J + E$ satisfies $\lvert \mu - \lambda \rvert \le (n \varepsilon)^{1/n}$.
:::

::: proof
Write $J = \lambda I + N$, with $N$ the shift that has ones above the diagonal, so $N^{n} = 0$ and $\lVert N^{k} \rVert_2 = 1$ for $k < n$. Let $\delta = \lvert \mu - \lambda \rvert > 0$. Then $J - \mu I = -(\mu - \lambda)(I - N/(\mu - \lambda))$, and the finite geometric series gives
$$ (J - \mu I)^{-1} = -\sum_{k = 0}^{n - 1} \frac{N^{k}}{(\mu - \lambda)^{k + 1}} , \qquad \lVert (J - \mu I)^{-1} \rVert_2 \le \sum_{k = 1}^{n} \delta^{-k} . $$
Since $J + E - \mu I = (J - \mu I)(I + (J - \mu I)^{-1} E)$ is singular, $\lVert (J - \mu I)^{-1} E \rVert_2 \ge 1$. If $\delta > 1$, the sum is at most $n/\delta$, so $1 \le n\varepsilon/\delta < n \varepsilon \le 1$, a contradiction. So $\delta \le 1$, the sum is at most $n \delta^{-n}$, and $1 \le n \delta^{-n} \varepsilon$.
:::

@fig:evc-jordan compares the corner change with random changes of the same size. The random ones put less weight in the corner and move the eigenvalues a little less, but the size $\varepsilon^{1/n}$ is the same.

::: figure fig:evc-jordan {fig=c1-evc-jordan width=0.5}
Eigenvalues of $J_6(0) + E$ with $\lVert E \rVert_2 = 10^{-6}$. Accent: $E = 10^{-6} e_6 e_1^{\mathsf T}$, the six points on the circle of radius $\varepsilon^{1/6} = 0.1$. Grey: 30 random $E$.
:::

A matrix close to a Jordan block, such as the triangular matrix of @fig:evc-opening, has simple eigenvalues with huge condition numbers. The first-order bound then holds only for tiny changes, and beyond them the behaviour of @prop:evc-jordan-perturbation takes over.

::: pitfall pit:evc-small-residual
A small residual does not mean an accurate eigenvalue. If $\lVert A x - \mu x \rVert_2 = r$ with $\lVert x \rVert_2 = 1$, then $\mu$ is an exact eigenvalue of $A - r_{\mathrm{vec}} x^{*}$, a change of norm $r$, with $r_{\mathrm{vec}} = A x - \mu x$. The error in $\mu$ can still be $\kappa(\lambda) r$. Only for normal matrices is the residual a bound on the error.
:::

::: check chk:evc-conditioning
1. Find $\kappa(\lambda)$ for both eigenvalues of $\begin{pmatrix} 1 & 10 \\ 0 & 1.1 \end{pmatrix}$.
2. Why is $\kappa(\lambda) = 1$ for every simple eigenvalue of a real symmetric matrix?
3. A change of size $10^{-12}$ is made to $J_4(0)$. How far can its eigenvalue move?
:::
