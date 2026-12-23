---
title: The same in all directions
---

The length is one property of a random vector. The other is its size in each direction. For a unit vector $x$ the projection $\langle X, x \rangle$ is a random variable, and its second moment is
$$ \mathbb{E} \langle X, x \rangle^2 = \mathbb{E} \big[ x^{\mathsf T} X X^{\mathsf T} x \big] = x^{\mathsf T} \Sigma \, x , \qquad \Sigma = \mathbb{E} \big[ X X^{\mathsf T} \big] . $$ {#eq:rvd-sigma}
The matrix $\Sigma$ has the entries $\mathbb{E}[X_i X_j]$. It exists if $\mathbb{E} \lvert X \rvert^2 < \infty$, and by @eq:rvd-sigma it is positive semidefinite (@def:positive-semidefinite). If $X$ has the mean $0$, it is the matrix of covariances. We do not subtract the mean, because the lengths and products below need the second moments as they are.

::: definition def:rvd-isotropic (Isotropic random vector) {lean="none: a definition of this chapter, not in Mathlib"}
A random vector $X$ in $\mathbb{R}^n$ with $\mathbb{E} \lvert X \rvert^2 < \infty$ is an **isotropic random vector** if
$$ \mathbb{E} \big[ X X^{\mathsf T} \big] = I_n . $$
:::

::: proposition prop:rvd-isotropic (Three properties) {lean="none: a new tie, planned for the trace identity"}
Let $X$ be a random vector in $\mathbb{R}^n$ with $\mathbb{E} \lvert X \rvert^2 < \infty$.

1. $X$ is isotropic if and only if $\mathbb{E} \langle X, x \rangle^2 = \lvert x \rvert^2$ for every $x \in \mathbb{R}^n$.
2. If $X$ is isotropic, then $\mathbb{E} \lvert X \rvert^2 = n$.
3. If $X$ and $Y$ are independent and isotropic in $\mathbb{R}^n$, then $\mathbb{E} \langle X, Y \rangle^2 = n$.
:::

::: proof
@exr:rvd-isotropic-proof asks for the proof. Part 1 uses that a quadratic form determines its symmetric matrix. Part 2 takes the trace. Part 3 computes the mean over $Y$ first.
:::

Part 1 shows that isotropy does not depend on the orthonormal basis. By part 3 the product $\langle X, Y \rangle$ is of the order $\sqrt n$. So two independent isotropic vectors with lengths near $\sqrt n$ are almost orthogonal, like the Gaussian vectors in @sec:rvd-opening.

Every law with an invertible matrix $\Sigma$ becomes isotropic by a linear map. By @eq:rvd-sigma, $\Sigma$ is invertible exactly when no projection $\langle X, x \rangle$ with $x \ne 0$ is almost surely $0$: for a positive semidefinite matrix, $x^{\mathsf T} \Sigma x = 0$ gives $\Sigma x = 0$. Then $\Sigma$ is positive definite and has a positive definite square root (@thm:spec-square-root), and with $\Sigma^{-1/2} = (\Sigma^{1/2})^{-1}$
$$ \mathbb{E} \big[ \Sigma^{-1/2} X \, (\Sigma^{-1/2} X)^{\mathsf T} \big] = \Sigma^{-1/2} \, \Sigma \, \Sigma^{-1/2} = I_n . $$ {#eq:rvd-whitening}
In statistics this map is called whitening. @fig:rvd-isotropic shows a cloud before and after the map.

::: figure fig:rvd-isotropic {fig=p8-rvd-isotropic width=1.0 panels=2}
(a) A sample of 400 points from a law with the mean $0$ and the matrix $\Sigma$, which has the rows $(4, 1.5)$ and $(1.5, 1)$. The curve is the ellipse $x^{\mathsf T} \Sigma^{-1} x = 1$ with its two half axes, which are eigenvectors of $\Sigma$. (b) The same points after the map $\Sigma^{-1/2}$. The ellipse is now the unit circle.
:::

Isotropy concerns only second moments. It does not bound the tails, and it does not make the length concentrate.

::: example ex:rvd-mixture (An isotropic vector with a random length)
Let $\xi$ be independent of $g$, with the values $0$ and $\sqrt2$, each with the probability $\frac12$, and let $X = \xi g$. Then $\mathbb{E}[X X^{\mathsf T}] = \mathbb{E}[\xi^2] \, I_n = I_n$, so $X$ is isotropic. But $\lvert X \rvert = 0$ with the probability $\frac12$, and otherwise $\lvert X \rvert = \sqrt2 \, \lvert g \rvert$ is close to $\sqrt{2n}$. For large $n$ the length is close to $\sqrt n$, for example between $0.7 \sqrt n$ and $1.3 \sqrt n$, only with a tiny probability. The coordinates $\xi g_i$ are sub-Gaussian and uncorrelated, but they are all $0$ at the same time. So @thm:rvd-norm needs the independence.
:::

::: check chk:rvd-isotropic
1. Is the vector $(\varepsilon, \varepsilon)$ with one random sign $\varepsilon$ isotropic?
2. Let $X$ be isotropic in $\mathbb{R}^n$ and let $A$ be a real $m \times n$ matrix. What is $\mathbb{E} \lvert AX \rvert^2$?
3. Can an isotropic vector have the mean $(1, 0, \ldots, 0)$? Can it have the mean $(2, 0, \ldots, 0)$?
:::
