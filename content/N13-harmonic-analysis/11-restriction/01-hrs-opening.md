---
title: Values on a sphere
---

For $f \in L^1(\mathbb{R}^n)$ the transform $\hat f$ is continuous, so it has a value at each point of the unit sphere $S^{n-1}$. For $f \in L^2(\mathbb{R}^n)$ it has no values there. Each function in $L^2$ is the transform of some $f \in L^2$ (@thm:plch-plancherel), and a function in $L^2$ is defined only up to sets of measure $0$. The sphere is such a set. What happens for $1 < p < 2$?

By the Hausdorff-Young inequality (@cor:hip-hausdorff-young) $\hat f \in L^{p'}(\mathbb{R}^n)$. This gives no values on a sphere either. But a bound for nice functions would.

::: definition def:hrs-restriction (Restriction problem) {lean="none: Mathlib has no restriction estimates"}
Let $\mu$ be a finite Borel measure on $\mathbb{R}^n$ and $1 \le p, q \le \infty$. The **restriction problem for the Fourier transform** asks if there is a constant $C$ with
$$ \lVert \hat f \rVert_{L^q(\mu)} \le C \, \lVert f \rVert_p \qquad (f \in \mathcal{S}(\mathbb{R}^n)) . $$ {#eq:hrs-restriction}
:::

Suppose that @eq:hrs-restriction holds for some $p < \infty$. The space $\mathcal{S}(\mathbb{R}^n)$ is dense in $L^p$, so the map $f \mapsto \hat f$ extends to a bounded map from $L^p(\mathbb{R}^n)$ to $L^q(\mu)$ (@thm:cmpl-extension). For $f \in L^1 \cap L^p$ the extension gives the values of the continuous function $\hat f$. To see this, cut $f$ off outside a large ball and take the convolution with a mollifier. This gives functions of $\mathcal{S}(\mathbb{R}^n)$ that tend to $f$ in $L^1$ and in $L^p$ (@prop:lsp-mollify). So each $f \in L^p$ gets values of $\hat f$ almost everywhere with respect to $\mu$.

In this chapter $\mu$ lives on a smooth hypersurface. The first example is the surface measure $\sigma$ of the unit sphere.

For $f$ in @fig:hrs-opening nothing is in question, because $f$ is integrable. The restriction problem asks for a bound that uses only the size of $f$ in $L^p$. Many bumps far from each other have a small norm in $L^p$ for large $p$, compared with their number. If their waves add up on a large part of the circle, the bound fails.

::: example ex:hrs-two (Exponents from 2 on)
No bound @eq:hrs-restriction holds for the sphere and $p \ge 2$. Let $\chi \in C_c^\infty(\mathbb{R})$ with $\chi(0) = 1$, and for $0 < \delta < 1$ let $f_\delta$ be the function with $\hat f_\delta(\xi) = \chi(\frac{|\xi|^2 - 1}{\delta})$. Then $\hat f_\delta = 1$ on $S^{n-1}$, and $\hat f_\delta$ is $0$ outside a shell of thickness $C\delta$. The dual exponent satisfies $1 \le p' \le 2$. So @cor:hip-hausdorff-young for the inverse transform gives $\lVert f_\delta \rVert_p \le \lVert \hat f_\delta \rVert_{p'} \le C \delta^{1/p'}$, which tends to $0$ for $\delta \to 0$.
:::

So we need $p < 2$. Is any $p > 1$ possible? For a flat surface it is not.

::: proposition prop:hrs-hyperplane (No restriction to a hyperplane) {lean="none: Mathlib has no restriction estimates"}
Let $n \ge 2$, let $S = \{\xi \in \mathbb{R}^n : \xi_n = 0\}$, and let $\mu = \psi\sigma$ with a continuous function $\psi \ge 0$ on $S$ that has compact support and is not $0$. If @eq:hrs-restriction holds for some $q \ge 1$, then $p = 1$.
:::

The reason is a function that we stretch in one direction. Let $f_N(x) = g(x_1, \dots, x_{n-1}) \, h(\frac{x_n}{N})$ with $\int h = 1$. Its norm in $L^p$ grows like $N^{1/p}$, but on $S$ its transform is $N \hat g$, as we ask you to check in @exr:hrs-hyperplane. The transform of $f_N$ concentrates near the hyperplane, and all of $S$ sees the concentration at once. On a sphere only a small part of the surface is near a given hyperplane. So curvature must help.

It does: for the sphere there are exponents $p > 1$ with the bound @eq:hrs-restriction. The rest of the chapter finds them for $q = 2$, and in the plane for all $q$.

::: check chk:hrs-opening
1. Let $f \in L^p(\mathbb{R}^n)$ with $1 < p < 2$. In what sense does $\hat f$ exist, and why does this give no values on $S^{n-1}$?
2. For which $p$ does @eq:hrs-restriction hold if $\mu$ is the unit mass at one point?
3. Let $\mu$ have a bounded density with compact support in $\mathbb{R}^n$. For which $1 \le p \le 2$ does @eq:hrs-restriction hold with $q = 2$?
:::
