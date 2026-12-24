---
title: Products of a function and a multiplier
---

Many operators of spectral theory are products of a function of $x$ and a function of $-\Delta$, such as $\mathbf{1}_U e^{t\Delta}$. The second factor is a multiplier $T_g$ (@def:fpde-multiplier).

Let $f, g \in L^2(\mathbb{R}^n)$ and $\check g(x) = \int e^{2\pi i x \cdot \xi} g(\xi) \, d\xi$, the inverse transform in the sense of @thm:plch-plancherel. For $u \in L^2(\mathbb{R}^n)$ the product $g \hat u$ is integrable, so $T_g u(x) = \int e^{2\pi i x \cdot \xi} g(\xi) \hat u(\xi) \, d\xi$ is a bounded function, and we put $(f(x) T_g) u = f \cdot T_g u$. By Plancherel's theorem,
$$ T_g u(x) = \int \check g(x - y) \, u(y) \, dy . $$ {#eq:trid-tg-kernel}

::: proposition prop:trid-kss-two (The Hilbert-Schmidt case)
Let $f, g \in L^2(\mathbb{R}^n)$. Then $f(x) T_g$ is the integral operator with the kernel $f(x) \check g(x - y)$, it is a Hilbert-Schmidt operator, and
$$ \lVert f(x) T_g \rVert_{\mathcal{S}_2} = \lVert f \rVert_2 \, \lVert g \rVert_2 . $$ {#eq:trid-kss-two}
:::

::: proof
The kernel is @eq:trid-tg-kernel times $f(x)$. By Tonelli's theorem (@thm:fub-tonelli) and Plancherel's theorem, its square integrates to $\int |f(x)|^2 \lVert \check g \rVert_2^2 \, dx = \lVert f \rVert_2^2 \lVert g \rVert_2^2$. The proof of @thm:cst-hilbert-schmidt-kernel works on $L^2(\mathbb{R}^n)$ in place of $L^2[0, 1]$: an integral operator with a kernel $k \in L^2(\mathbb{R}^n \times \mathbb{R}^n)$ is a Hilbert-Schmidt operator with $\lVert T_k \rVert_{HS} = \lVert k \rVert_2$. With @prop:cst-hs-compact this is @eq:trid-kss-two.
:::

For example, $f(x) e^{t\Delta}$ is the case $g = \hat K_t$, so $\lVert f(x) e^{t\Delta} \rVert_{\mathcal{S}_2}^2 = \lVert f \rVert_2^2 \int e^{-8\pi^2 t |\xi|^2} d\xi = (8\pi t)^{-n/2} \lVert f \rVert_2^2$. For other $p$ the norm has only a bound.

::: theorem thm:trid-kss (The Kato-Seiler-Simon inequality)
Let $2 \le p < \infty$ and $f, g \in L^p(\mathbb{R}^n)$. Then $f(x) T_g \in \mathcal{S}_p$ and $\lVert f(x) T_g \rVert_{\mathcal{S}_p} \le \lVert f \rVert_p \, \lVert g \rVert_p$. For $g \notin L^2$, the operator $f(x) T_g$ is first defined by $u \mapsto f \cdot T_g u$ on the dense set of the $u$ with $\hat u$ bounded and of compact support. The claim is that it extends to an operator in $\mathcal{S}_p$ with this norm.
:::

This is the **Kato-Seiler-Simon inequality** [@simon2005, Theorem 4.1]. At $p = 2$ it is @eq:trid-kss-two, and at $p = \infty$ it is the bound $\lVert f T_g \rVert \le \lVert f \rVert_\infty \lVert g \rVert_\infty$ of bounded functions. The proof joins the two ends by complex interpolation (N13). With the transform $e^{-ix \cdot \xi}$ of other books, $g(-i\nabla) = T_{g(2\pi \cdot)}$, and the constant becomes $(2\pi)^{-n/p}$.

::: check chk:trid-kss
1. Compute $\lVert \mathbf{1}_{[0, 1]}(x) \, T_{\mathbf{1}_{[-1, 1]}} \rVert_{\mathcal{S}_2}$ on $L^2(\mathbb{R})$, and find its kernel.
2. For which $p$ does @thm:trid-kss put $\mathbf{1}_{B}(x) (-\Delta + 1)^{-1}$ in $\mathcal{S}_p$ on $L^2(\mathbb{R}^3)$, with $B$ the unit ball?
:::
