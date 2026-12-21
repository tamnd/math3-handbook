---
title: The transform on $L^2$
---

A linear map that keeps norms on a dense subspace extends to the closure. Here the subspace is $\mathcal{S}(\mathbb{R}^n)$, the closure is $L^2(\mathbb{R}^n)$, and the extension is the transform of a square integrable function.

The map $f \mapsto \hat f$ from $\mathcal{S}(\mathbb{R}^n)$ into $L^2(\mathbb{R}^n)$ satisfies $\lVert \hat f - \hat g \rVert_2 = \lVert f - g \rVert_2$ by @thm:plch-schwartz, so it is uniformly continuous for the distance of $L^2$. The Schwartz space is dense in $L^2(\mathbb{R}^n)$, and $L^2(\mathbb{R}^n)$ is complete (@thm:lsp-riesz-fischer). By @thm:cmpl-extension there is exactly one continuous map of $L^2(\mathbb{R}^n)$ into itself that agrees with $f \mapsto \hat f$ on $\mathcal{S}(\mathbb{R}^n)$.

::: definition def:plch-transform-l2 (Fourier-Plancherel transform)
The **Fourier-Plancherel transform** is the continuous map $\mathcal{F} \colon L^2(\mathbb{R}^n) \to L^2(\mathbb{R}^n)$ with $\mathcal{F} f = \hat f$ for $f \in \mathcal{S}(\mathbb{R}^n)$. If $f_k \in \mathcal{S}(\mathbb{R}^n)$ and $\lVert f_k - f \rVert_2 \to 0$, then $\mathcal{F} f$ is the limit in $L^2$ of $\hat f_k$.
:::

::: figure fig:plch-extension {fig=n8-plch-extension width=0.85}
The extension. The Schwartz space is dense in $L^2(\mathbb{R}^n)$, and the transform maps it onto itself and keeps distances. A sequence $f_k \to f$ of Schwartz functions has transforms $\hat f_k$ at the same mutual distances, so they converge, and their limit is $\mathcal{F} f$.
:::

::: theorem thm:plch-plancherel (Plancherel's theorem)
1. $\mathcal{F}$ is a unitary operator of $L^2(\mathbb{R}^n)$: it is linear and onto, and $\langle \mathcal{F} f, \mathcal{F} g \rangle = \langle f, g \rangle$ for all $f, g$. In particular $\lVert \mathcal{F} f \rVert_2 = \lVert f \rVert_2$. Its inverse is the continuous extension of $g \mapsto \check g$ from $\mathcal{S}(\mathbb{R}^n)$.
2. If $f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$, then $\mathcal{F} f = \hat f$ almost everywhere.
:::

::: proof
Part 1. Let $f_k \to f$ and $g_k \to g$ in $L^2$, with $f_k, g_k \in \mathcal{S}(\mathbb{R}^n)$, and let $a, b \in \mathbb{C}$. Then $a f_k + b g_k \to a f + b g$, so $\mathcal{F}(a f + b g)$ is the limit of $a \hat f_k + b \hat g_k$, which is $a \mathcal{F} f + b \mathcal{F} g$. The inner product is continuous on $L^2 \times L^2$, by the Cauchy-Schwarz inequality. So the limit of $\langle \hat f_k, \hat g_k \rangle = \langle f_k, g_k \rangle$ (@thm:plch-schwartz) gives $\langle \mathcal{F} f, \mathcal{F} g \rangle = \langle f, g \rangle$.

In the same way $g \mapsto \check g$ extends to a continuous linear map $\mathcal{G}$ of $L^2(\mathbb{R}^n)$, since $\lVert \check g \rVert_2 = \lVert g \rVert_2$ on $\mathcal{S}(\mathbb{R}^n)$. By Fourier inversion, $\mathcal{G} \mathcal{F} f = f$ and $\mathcal{F} \mathcal{G} f = f$ for $f \in \mathcal{S}(\mathbb{R}^n)$. Both sides are continuous in $f$ and agree on a dense set, so they agree on $L^2(\mathbb{R}^n)$. Hence $\mathcal{F}$ is a bijection with inverse $\mathcal{G}$.

Part 2. Let $f \in L^1 \cap L^2$. By dominated convergence (@thm:mct-dominated), $g_k = f \, \mathbf{1}_{\{|x| \le R_k\}}$ satisfies $\lVert f - g_k \rVert_1 < \frac1k$ and $\lVert f - g_k \rVert_2 < \frac1k$ for a suitable $R_k$. Let $\varphi$ be a mollifier (@def:lsp-mollifier). By @prop:lsp-mollify for $p = 1$ and $p = 2$, some $r_k > 0$ gives $f_k = g_k * \varphi_{r_k}$ within $\frac1k$ of $g_k$ in both norms. The function $f_k$ has compact support, and it has derivatives of all orders by @thm:mct-parameter-derivative, as in Chapter 5. So $f_k \in \mathcal{S}(\mathbb{R}^n)$, and $f_k \to f$ in $L^1$ and in $L^2$.

Now $|\hat f_k(\xi) - \hat f(\xi)| \le \lVert f_k - f \rVert_1$ for every $\xi$, so $\hat f_k \to \hat f$ at every point. Also $\hat f_k \to \mathcal{F} f$ in $L^2$. By @prop:lsp-modes and @prop:lsp-riesz-subsequence, a subsequence of $(\hat f_k)$ converges to $\mathcal{F} f$ almost everywhere. Hence $\mathcal{F} f = \hat f$ almost everywhere.
:::

This is **Plancherel's theorem**. By part 1, $\mathcal{F}$ is a [[unitary-operator|unitary operator]] in the sense of A2, now on a space of infinite dimension. N7, in its pages on where to go next, promised that N8 would prove that the transform is a unitary map of $L^2(\mathbb{R}^n)$; part 1 keeps that promise. By part 2 we may write $\hat f$ for $\mathcal{F} f$ without confusion, and we often do.

Part 2 is not automatic. For $f \in L^2$ the transform $\mathcal{F} f$ is an element of $L^2$, a class of functions equal almost everywhere, and it has no value at a single point. For $f \in L^1$ the transform $\hat f$ is a continuous function. Part 2 says that the class $\mathcal{F} f$ contains the continuous function $\hat f$.

## The transform as a limit

For $f \in L^2$ the integral $\int f(x) e^{-2\pi i x \cdot \xi} \, dx$ may diverge, but its truncations converge in $L^2$.

::: proposition prop:plch-limit (The transform as a limit of integrals)
Let $f \in L^2(\mathbb{R}^n)$, and for $R > 0$ let
$$ F_R(\xi) = \int_{|x| \le R} f(x) \, e^{-2\pi i x \cdot \xi} \, dx . $$
Then $F_R(\xi)$ is defined for every $\xi$, and $\lVert F_R - \mathcal{F} f \rVert_2 \to 0$ as $R \to \infty$.
:::

::: proof
Let $f_R = f \, \mathbf{1}_{\{|x| \le R\}}$, and let $B_R$ be the ball of radius $R$. By Hölder's inequality with $p = 2$ (@thm:lsp-holder), $\lVert f_R \rVert_1 \le m(B_R)^{1/2} \lVert f \rVert_2$, so $f_R \in L^1 \cap L^2$ and $F_R = \hat f_R$ is defined everywhere. By part 2 of @thm:plch-plancherel, $F_R = \mathcal{F} f_R$ almost everywhere. By part 1, $\lVert F_R - \mathcal{F} f \rVert_2 = \lVert f_R - f \rVert_2$. This tends to $0$ by dominated convergence, since $|f - f_R|^2 \le |f|^2$ and $f_R \to f$ at every point.
:::

Take the function $s(x) = \frac{\sin \pi x}{\pi x}$ of Section 6.1, with $n = 1$. By @prop:plch-limit, $\hat s_R \to \mathcal{F} s$ in $L^2$. By the inversion of the box in Chapter 5, $\hat s_R(\xi) \to \chi(\xi)$ for $\xi \ne \pm\frac12$. A sequence $R_k \to \infty$ has a subsequence along which $\hat s_{R_k} \to \mathcal{F} s$ almost everywhere, by @prop:lsp-riesz-subsequence. So $\mathcal{F} s = \chi$, the transform that Section 6.1 expected. By part 1 of @thm:plch-plancherel,
$$ \lVert \hat s_R - \chi \rVert_2^2 = \lVert s_R - s \rVert_2^2 = 2 \int_R^\infty \frac{\sin^2 \pi x}{\pi^2 x^2} \, dx \approx \frac{1}{\pi^2 R} , $$
since $\sin^2$ has mean $\frac12$. This gives $0.2251$, $0.1125$ and $0.0563$ for $R = 2$, $8$ and $32$, against the exact $0.2237$, $0.1125$ and $0.0563$ of Section 6.1.

The proposition holds with cubes $[-R, R]^n$ in place of balls, with the same proof. It does not say that $F_R(\xi) \to \mathcal{F} f(\xi)$ for almost every $\xi$. That is the question which Carleson's theorem (@rem:fejr-carleson) answers for Fourier series, and this chapter does not need it.

::: check chk:plch-extension
1. Why is a map $T$ of a normed space with $\lVert T f - T g \rVert = \lVert f - g \rVert$ uniformly continuous?
2. Let $f = \mathbf{1}_{[0, 1]}$. What is $\mathcal{F} f$?
3. Use part 1 of @thm:plch-plancherel and $\mathcal{F} s = \chi$ to compute $\int s(x) \, \frac{\sin 2\pi x}{2\pi x} \, dx$, where $s(x) = \frac{\sin \pi x}{\pi x}$.
:::
