---
title: Invariant subspaces and angles
---

When two eigenvalues are close, their eigenvectors can turn far (@eq:ept-eigenvector-condition), but the plane they span can be stable. To say this we need angles between subspaces.

## Canonical angles

Let $\mathcal{X}$ and $\mathcal{Y}$ be subspaces of $\mathbb{C}^n$ of dimension $k$, with orthonormal bases in the columns of $X$ and $Y$.

::: definition def:ept-canonical-angles (Canonical angles)
Let $\cos \theta_1 \ge \dots \ge \cos \theta_k$ be the singular values of $X^{*} Y$, with $0 \le \theta_1 \le \dots \le \theta_k \le \pi / 2$. The numbers $\theta_i$ are the **canonical angles** between $\mathcal{X}$ and $\mathcal{Y}$. We write $\Theta(\mathcal{X}, \mathcal{Y}) = \operatorname{diag}(\theta_1, \dots, \theta_k)$.
:::

::: lean def:ept-canonical-angles
:::

They do not depend on the choice of bases. For $k = 1$, $\cos \theta_1 = \lvert x^{*} y \rvert$. If $X^{*} Y = P \cos \Theta \, R^{*}$ is an SVD, the columns of $X P$ and $Y R$ are the principal vectors, pairs at the angles $\theta_i$. @fig:ept-angles shows two planes.

::: figure fig:ept-angles {fig=c3-ept-angles width=0.75}
The planes $\operatorname{span}(e_1, e_2)$ and $\operatorname{span}(e_1, \cos 35^\circ e_2 + \sin 35^\circ e_3)$, with bases turned so that no basis vector of one lies in the other. The canonical angles are 0 and 35 degrees. The principal vectors are $e_1$ with $e_1$, and $e_2$ with the tilted vector (accent).
:::

The largest angle measures the distance of the subspaces. Let $X_\perp$ be an orthonormal basis of the complement of $\mathcal{X}$. Since $[X, X_\perp]$ is unitary, $Y^{*} Y = I$ gives
$$ (X_\perp^{*} Y)^{*} (X_\perp^{*} Y) = I - (X^{*} Y)^{*} (X^{*} Y) , $$
whose eigenvalues are $1 - \cos^{2} \theta_i = \sin^{2} \theta_i$. Hence
$$ \lVert \sin \Theta(\mathcal{X}, \mathcal{Y}) \rVert = \sin \theta_k = \lVert X_\perp^{*} Y \rVert . $$ {#eq:ept-sin-theta}
It is also the distance $\lVert X X^{*} - Y Y^{*} \rVert$ of the orthogonal projectors.

## The sin theta theorem

Let $A$ and $A + E$ be Hermitian, with $(A + E) \hat{X} = \hat{X} \hat{\Lambda}_1$ for an $n \times k$ orthonormal $\hat{X}$ and a diagonal $\hat{\Lambda}_1$ with entries in $[a, b]$. Let $A = [X_1, X_2] \operatorname{diag}(\Lambda_1, \Lambda_2) [X_1, X_2]^{*}$ be a unitary diagonalization, with $X_1$ of size $n \times k$.

::: theorem thm:ept-davis-kahan (Davis and Kahan, the sin theta theorem) {lean="none: the statement uses the setting of the text, an exact and an approximate invariant subspace, and the proof solves a Sylvester equation with separated spectra, which Mathlib does not treat"}
In this setting, let $\delta > 0$ and suppose every eigenvalue in $\Lambda_2$ lies outside the interval $(a - \delta, b + \delta)$. Then
$$ \lVert \sin \Theta(X_1, \hat{X}) \rVert \le \frac{\lVert E \hat{X} \rVert}{\delta} \le \frac{\lVert E \rVert}{\delta} . $$ {#eq:ept-davis-kahan}
:::

::: proof
Multiply $(A + E) \hat{X} = \hat{X} \hat{\Lambda}_1$ on the left by $X_2^{*}$ and use $X_2^{*} A = \Lambda_2 X_2^{*}$. With $S = X_2^{*} \hat{X}$ this gives
$$ \Lambda_2 S - S \hat{\Lambda}_1 = - X_2^{*} E \hat{X} . $$
Let $c = (a + b) / 2$ and $\rho = (b - a) / 2$, and write the left side as $(\Lambda_2 - c I) S - S (\hat{\Lambda}_1 - c I)$. The diagonal entries of $\Lambda_2 - c I$ have modulus at least $\rho + \delta$, and those of $\hat{\Lambda}_1 - c I$ at most $\rho$. So $(\rho + \delta) \lVert S \rVert - \rho \lVert S \rVert \le \lVert E \hat{X} \rVert$. Since $X_2$ spans the complement of $X_1$, @eq:ept-sin-theta gives $\lVert S \rVert = \lVert \sin \Theta(X_1, \hat{X}) \rVert$.
:::

By Weyl's theorem the gap $\delta$ is at least the gap of $A$ minus $\lVert E \rVert$. The middle term of @eq:ept-davis-kahan is the norm of the residual $A \hat{X} - \hat{X} \hat{\Lambda}_1 = - E \hat{X}$, so the theorem bounds the angle of a computed subspace by a computable residual (@exr:ept-davis-kahan-residual).

## Close eigenvalues

In panel (a) of @fig:ept-davis-kahan the measured sine is between $0.13$ and $0.63$ times the bound. In panel (b) the eigenvector of the eigenvalue near 1 has the gap $0.001$. Its sine goes above $0.3$ for some $\lVert E \rVert \le 10^{-2}$. The plane of the two eigenvectors near 1 has the gap $\delta \approx 2$, and its sine stays below $\lVert E \rVert / \delta$.

::: figure fig:ept-davis-kahan {fig=c3-ept-davis-kahan width=0.9}
The sine of the angle between invariant subspaces of $A$ and $A + E$ for symmetric $E$ of norm $\eta$. (a) $A = \operatorname{diag}(0, 1, 1.5, 2, 2.5, 3)$ and the eigenvector of 0, against the bound $\eta / \delta$ for 40 sizes $\eta$. All points lie below the dashed diagonal. (b) $A = \operatorname{diag}(1, 1.001, 3, 4, 5, 6)$. The single eigenvector of the eigenvalue near 1 (accent) turns far once $\eta$ passes $10^{-3}$. The plane of the two eigenvectors near 1 (black) obeys the bound with $\delta \approx 2$.
:::

So the eigenvectors of a cluster are ill conditioned, while its invariant subspace is well conditioned when the cluster is far from the rest.

::: check chk:ept-subspaces
1. Find the canonical angles between $\operatorname{span}(e_1, e_2)$ and $\operatorname{span}(e_1, e_3)$ in $\mathbb{R}^3$.
2. Let $A = \operatorname{diag}(1, 2, 10)$ and $\lVert E \rVert = 0.1$. Bound the angle between the planes spanned by the first two eigenvectors of $A$ and of $A + E$.
3. Why does @thm:ept-davis-kahan say nothing about the single eigenvector of the eigenvalue 1 of $\operatorname{diag}(1, 1.001, 3)$ when $\lVert E \rVert = 10^{-2}$?
:::
