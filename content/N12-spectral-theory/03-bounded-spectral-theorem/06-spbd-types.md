---
title: Spectral types
---

A finite Borel measure $\mu$ on $\mathbb{R}$ splits into three parts. By @thm:radn-lebesgue-decomposition, $\mu = \mu_{ac} + \mu_s$ with $\mu_{ac}$ absolutely continuous and $\mu_s$ singular with respect to Lebesgue measure. The set $C$ of the atoms of $\mu$ is countable, since at most $n \mu(\mathbb{R})$ points have mass above $\frac1n$. Put $\mu_{pp}(\Omega) = \mu(\Omega \cap C)$ and $\mu_{sc} = \mu_s - \mu_{pp}$. Then $\mu_{sc}$ is singular and has no atoms, and
$$ \mu = \mu_{pp} + \mu_{ac} + \mu_{sc} . $$ {#eq:spbd-three-parts}
The spectral measures of the vectors of $\mathcal{H}$ split $\mathcal{H}$ in the same way. Let $E$ be the projection-valued measure of a self-adjoint $A \in B(\mathcal{H})$, so that $\mu_x(\Omega) = \lVert E(\Omega) x \rVert^2$, and let
$$ \begin{aligned} \mathcal{H}_{pp} &= \{ x : E(C) x = x \text{ for some countable } C \} , \\ \mathcal{H}_{ac} &= \{ x : E(N) x = 0 \text{ for every Lebesgue null set } N \} , \\ \mathcal{H}_{sc} &= \{ x : E(N) x = x \text{ for some null set } N, \text{ and } E(\{t\}) x = 0 \text{ for every } t \} . \end{aligned} $$
So $x \in \mathcal{H}_{pp}$ when $\mu_x$ is a sum of atoms, $x \in \mathcal{H}_{ac}$ when $\mu_x$ is absolutely continuous, and $x \in \mathcal{H}_{sc}$ when $\mu_x$ is singular without atoms.

::: theorem thm:spbd-spectral-subspaces (The spectral subspaces)
$\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ and $\mathcal{H}_{sc}$ are closed subspaces that reduce $A$, and
$$ \mathcal{H} = \mathcal{H}_{pp} \oplus \mathcal{H}_{ac} \oplus \mathcal{H}_{sc} . $$
The three components of $x$ have the spectral measures $(\mu_x)_{pp}$, $(\mu_x)_{ac}$ and $(\mu_x)_{sc}$.
:::

::: proof
*Subspaces.* $\mathcal{H}_{ac}$ is an intersection of kernels. If $E(C) x = x$ and $E(C') y = y$, then $E(C \cup C')$ fixes $x$ and $y$, since $E(C \cup C') E(C) = E(C)$. If $x_n \to x$ with $E(C_n) x_n = x_n$, then $C = \bigcup_n C_n$ is countable and $E(C) x = x$. So $\mathcal{H}_{pp}$ is a closed subspace, and $\mathcal{H}_{sc}$ is one by the same argument, since countable unions of null sets are null.

*Orthogonality.* Let $E(C) x = x$ with $C$ countable. If $y \in \mathcal{H}_{ac}$, then $\langle x, y \rangle = \langle x, E(C) y \rangle = 0$, since $C$ is null. If $y \in \mathcal{H}_{sc}$, then $E(C) y = \sum_{t \in C} E(\{t\}) y = 0$ by @eq:spbd-pvm, and again $\langle x, y \rangle = 0$. If $x \in \mathcal{H}_{ac}$ and $E(N) y = y$ with $N$ null, then $\langle x, y \rangle = \langle E(N) x, y \rangle = 0$.

*The decomposition.* Let $x \in \mathcal{H}$, let $C$ be the set of atoms of $\mu_x$, and let $N$ be a null set with $(\mu_x)_s(\mathbb{R} \setminus N) = 0$. Replace $N$ by $N \setminus C$ and let $R = \mathbb{R} \setminus (C \cup N)$. Then $x = E(C) x + E(N) x + E(R) x$, and the spectral measure of $E(\Omega') x$ is $\Omega \mapsto \mu_x(\Omega \cap \Omega')$. So $E(C) x$ has the measure $(\mu_x)_{pp}$ and lies in $\mathcal{H}_{pp}$. $E(N) x$ has the measure $(\mu_x)_{sc}$, carried by the null set $N$ and without atoms, so it lies in $\mathcal{H}_{sc}$. $E(R) x$ has the measure $(\mu_x)_{ac}$, so it lies in $\mathcal{H}_{ac}$.

*Reduction.* $E(\Omega)$ commutes with $A$, so $A$ maps each of the three subspaces into itself. A closed invariant subspace of a self-adjoint operator reduces it, as for $\mathcal{H}_x$ in @sec:spbd-multiplication.
:::

::: definition def:spbd-spectral-types (Spectral types)
The **pure point spectrum** $\sigma_{pp}(A)$, the **absolutely continuous spectrum** $\sigma_{ac}(A)$ and the **singular continuous spectrum** $\sigma_{sc}(A)$ are the spectra of the restrictions of $A$ to $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ and $\mathcal{H}_{sc}$, with $\sigma(A|_{\{0\}}) = \emptyset$.
:::

Then $\sigma(A) = \sigma_{pp}(A) \cup \sigma_{ac}(A) \cup \sigma_{sc}(A)$, since $z - A$ is invertible exactly when its three restrictions are. If $E(C) x = x$, then $x = \sum_{t \in C} E(\{t\}) x$, a sum of eigenvectors by @prop:spbd-support. So $\mathcal{H}_{pp}$ is the closed span of the eigenvectors, and $\sigma_{pp}(A)$ is the closure of the set of eigenvalues. The operator $A$ has purely absolutely continuous spectrum when $\mathcal{H} = \mathcal{H}_{ac}$, and similarly for the other two types. The three distribution functions of @fig:spbd-types show the three types of measure.

::: figure fig:spbd-types {fig=n12-spbd-types width=0.95}
Distribution functions $\lambda \mapsto \mu((-\infty, \lambda])$ of the three types of measure on $[0, 1]$. (a) Pure point: $\frac14 (\delta_{0.2} + 2 \delta_{0.5} + \delta_{0.8})$, a staircase. (b) Absolutely continuous: the density $6 \lambda (1 - \lambda)$, a smooth curve. (c) Singular continuous: the Cantor function, continuous and constant off the Cantor set.
:::

::: example ex:spbd-types-examples
$M_x$ on $L^2[0, 1]$ and $-\Delta$ on $\ell^2(\mathbb{Z})$ have purely absolutely continuous spectrum. For $M_x$ this is $d\mu_u = |u|^2 \, dx$. For $-\Delta$, $\mu_u$ is the image of $|U u|^2 \, d\theta / 2\pi$ under $g = 2 - 2 \cos \theta$, and $g^{-1}(N)$ is null when $N$ is, since $g' \ne 0$ off $\{0, \pi\}$. The diagonal operator of @ex:spbd-diagonal has pure point spectrum $\{0\} \cup \{\frac1n\}$, which contains the point $0$ that is not an eigenvalue.
:::

::: example ex:spbd-cantor
Let $\mu_c$ be the Cantor measure on $[0, 1]$, whose distribution function is the Cantor function, and let $A$ be the multiplication by $x$ on $L^2(\mu_c)$. As in @ex:spbd-position, $d\mu_u = |u|^2 \, d\mu_c$. The measure $\mu_c$ has no atoms and is carried by the Cantor set, which is null (@exr:spbd-cantor-singular). So $A$ has purely singular continuous spectrum, the Cantor set. The Fourier coefficients of $\mu_c$, namely $\hat\mu_c(n) = \int e^{-2\pi i n t} \, d\mu_c(t)$, show the singularity too. Since $t = \sum_k 2 \varepsilon_k 3^{-k}$ with independent fair digits $\varepsilon_k \in \{0, 1\}$,
$$ |\hat\mu_c(n)| = \prod_{k \ge 1} \Big| \cos \frac{2 \pi n}{3^k} \Big| . $$ {#eq:spbd-cantor-product}
For $n = 3^m$ the first $m$ factors are $1$, so $|\hat\mu_c(3^m)| = |\hat\mu_c(1)| \approx 0.3714$ for every $m$ (@fig:spbd-cantor). An absolutely continuous measure has coefficients tending to $0$ by @thm:ftr-riemann-lebesgue, so $\mu_c$ is not absolutely continuous.
:::

::: figure fig:spbd-cantor {fig=n12-spbd-cantor width=0.9}
The moduli $|\hat\mu_c(n)|$ of the Fourier coefficients of the Cantor measure for $1 \le n \le 250$, from @eq:spbd-cantor-product. The points $n = 1, 3, 9, 27, 81, 243$ (larger dots) all have the value $0.3714$, and the coefficients do not tend to $0$.
:::

::: example ex:spbd-rank-one
The spectral type can change under a perturbation of rank one. Let $c > 0$ and $B_c u = x u + c \langle 1, u \rangle 1$ on $L^2[0, 1]$. For $\lambda > 1$ let $u(x) = 1/(\lambda - x)$. Then $(B_c - \lambda) u = -1 + c \langle 1, u \rangle$, and $\langle 1, u \rangle = \log \frac{\lambda}{\lambda - 1}$. So $\lambda$ is an eigenvalue when $c \log \frac{\lambda}{\lambda - 1} = 1$, that is,
$$ \lambda = \frac{1}{1 - e^{-1/c}} > 1 . $$
So $B_c$ has a nonzero pure point part, while $M_x = B_0$ has none. @exr:spbd-rank-one shows that this eigenvalue is the only one and treats $c < 0$.
:::

::: pitfall
The three spectra need not be disjoint, and $\sigma_{pp}(A)$ is not the set of eigenvalues. For $M_x \oplus A$ with $A$ of @ex:spbd-diagonal, $\sigma_{pp} = \{0\} \cup \{\frac1n\}$ lies inside $\sigma_{ac} = [0, 1]$.
:::

::: check chk:spbd-types
1. Why does every eigenvector lie in $\mathcal{H}_{pp}$?
2. Find $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ and $\mathcal{H}_{sc}$ for $\operatorname{diag}(1, 2) \oplus M_x$ on $\mathbb{C}^2 \oplus L^2[0, 1]$.
:::
