---
title: The Schwartz space
---

By @eq:ftr-decay, derivatives of $f$ give decay of $\hat f$, and decay of $f$ gives derivatives of $\hat f$. A class of functions that has both properties to every order should be kept by the transform. This is the Schwartz space. We use the multi-index notation of Section 5.3.

::: definition def:ftr-schwartz (Schwartz space)
The **Schwartz space** $\mathcal{S}(\mathbb{R}^n)$ is the set of functions $f : \mathbb{R}^n \to \mathbb{C}$ with derivatives of all orders such that
$$ \lVert f \rVert_{\alpha, \beta} = \sup_{x \in \mathbb{R}^n} \big| x^\alpha \, \partial^\beta f(x) \big| < \infty $$ {#eq:ftr-seminorm}
for all multi-indices $\alpha$ and $\beta$. Its elements are the **rapidly decreasing functions**. A sequence $f_k$ converges to $f$ in $\mathcal{S}(\mathbb{R}^n)$ when $\lVert f_k - f \rVert_{\alpha, \beta} \to 0$ for all $\alpha$ and $\beta$.
:::

::: lean def:ftr-schwartz
:::

The quantities $\lVert \cdot \rVert_{\alpha, \beta}$ are the Schwartz seminorms. Each is a seminorm, and together they separate the functions. N7 Chapter 12 studies spaces with such a family of seminorms in general (@def:lcvx-locally-convex). Here we need only the convergence of sequences that they define. A linear map $T$ of $\mathcal{S}(\mathbb{R}^n)$ into itself is continuous when each $\lVert Tf \rVert_{\alpha, \beta}$ is at most a constant times a finite sum of seminorms of $f$. Then $f_k \to f$ implies $T f_k \to T f$.

The condition says that $\partial^\beta f(x)$ decays faster than any power of $|x|$. Since $(1 + |x|^2)^N$ is a finite sum of monomials $x^{2\alpha}$, and $|x^\alpha| \le (1 + |x|^2)^{|\alpha|}$, it is equivalent to
$$ \sup_{x} \, (1 + |x|^2)^N |\partial^\beta f(x)| < \infty \quad \text{for all } N \text{ and } \beta . $$ {#eq:ftr-schwartz-weight}
With $N = n$ this shows $|\partial^\beta f(x)| \le C (1 + |x|^2)^{-n}$, which is integrable by polar coordinates (@thm:cvar-polar). So every $\partial^\beta f$ lies in $L^1(\mathbb{R}^n)$, and so does every $x^\alpha \partial^\beta f$.

::: example ex:ftr-schwartz-members (Members and non-members)
1. The Gaussian $e^{-\pi |x|^2}$ lies in $\mathcal{S}(\mathbb{R}^n)$. Each derivative is a polynomial times $e^{-\pi |x|^2}$, and $|x|^N e^{-\pi |x|^2}$ is bounded for each $N$.
2. Every function with derivatives of all orders and compact support lies in $\mathcal{S}(\mathbb{R}^n)$, since each $x^\alpha \partial^\beta f$ is continuous with compact support. We write $C_c^\infty(\mathbb{R}^n)$ for this space. An example is the mollifier $e^{-1/(1 - |x|^2)}$ of @def:lsp-mollifier, set to $0$ for $|x| \ge 1$.
3. The function $\frac{1}{1 + x^2}$ is smooth, but $\frac{x^3}{1 + x^2}$ is not bounded, so it is not rapidly decreasing. The function $e^{-|x|}$ decays fast but has a corner.
:::

The space is a vector space. It is kept by the derivatives $\partial^\beta$, by multiplication by polynomials, by translations and modulations, and by products. By the Leibniz rule each seminorm of $fg$ is at most a finite sum of products of seminorms of $f$ and $g$. These operations are continuous.

::: theorem thm:ftr-schwartz-invariant (The transform keeps the Schwartz space)
Let $f \in \mathcal{S}(\mathbb{R}^n)$. Then $\hat f \in \mathcal{S}(\mathbb{R}^n)$, and for all multi-indices $\alpha$ and $\beta$
$$ \xi^\alpha \, \partial^\beta \hat f(\xi) = \frac{(-2\pi i)^{|\beta|}}{(2\pi i)^{|\alpha|}} \, \widehat{g}(\xi) , \qquad g = \partial^\alpha \big( x^\beta f \big) . $$ {#eq:ftr-schwartz-rule}
The map $f \mapsto \hat f$ of $\mathcal{S}(\mathbb{R}^n)$ into itself is linear and continuous.
:::

::: proof
The functions $x^\beta f$ lie in $L^1$ for every $\beta$. By part 2 of @prop:ftr-derivative, applied $|\beta|$ times, $\hat f$ has continuous derivatives of all orders, and $\partial^\beta \hat f$ is the transform of $(-2\pi i x)^\beta f$. This function lies in $\mathcal{S}(\mathbb{R}^n)$, so all its derivatives are integrable. By @eq:ftr-decay with $\partial^\alpha$, $(2\pi i \xi)^\alpha \partial^\beta \hat f$ is the transform of $\partial^\alpha ((-2\pi i x)^\beta f)$. This is @eq:ftr-schwartz-rule.

By @thm:ftr-riemann-lebesgue,
$$ \lVert \hat f \rVert_{\alpha, \beta} \le (2\pi)^{|\beta| - |\alpha|} \, \lVert \partial^\alpha (x^\beta f) \rVert_1 \le C \sup_x \, (1 + |x|^2)^n \, |\partial^\alpha (x^\beta f)(x)| , $$
with $C = (2\pi)^{|\beta| - |\alpha|} \int (1 + |x|^2)^{-n} \, dx$. The Leibniz rule writes $\partial^\alpha (x^\beta f)$ as a finite sum of terms $c \, x^{\beta'} \partial^{\alpha'} f$. Expanding $(1 + |x|^2)^n$, the right side is at most a finite sum of seminorms of $f$. So every seminorm of $\hat f$ is finite, and the map is continuous.
:::

::: lean thm:ftr-schwartz-invariant
:::

@fig:ftr-schwartz shows three rapidly decreasing functions with their transforms. The Gaussian is its own transform. The transform of $x e^{-\pi x^2}$ is odd and purely imaginary, by parts 3 and 4 of @prop:ftr-rules, and @exr:ftr-derivative-gaussian computes it. The mollifier has compact support, but its transform does not. A nonzero function and its transform cannot both have compact support, because the transform of a function with compact support extends to an entire function of $\xi$. Chapter 11 proves this as the Paley-Wiener theorem.

::: figure fig:ftr-schwartz {fig=n8-ftr-schwartz width=0.95}
Three functions of $\mathcal{S}(\mathbb{R})$ (solid) and their transforms (dashed), on $[-3, 3]$. (a) $e^{-\pi x^2}$, its own transform. (b) $x e^{-\pi x^2}$ and the imaginary part of its transform; the real part is $0$. (c) The mollifier $\psi(x) = e^{-1/(1 - x^2)}$ on $(-1, 1)$, and its transform, computed by quadrature, with $\hat \psi(0) = \int \psi = 0.4440$ and its first zero near $\xi = 0.80$.
:::

Section 5.6 shows that the map of @thm:ftr-schwartz-invariant is onto, with an inverse of the same form. The theorems proved on $\mathcal{S}(\mathbb{R}^n)$ then pass to larger spaces by density. The density holds in every $L^p$ with $p < \infty$.

::: proposition prop:ftr-schwartz-dense (Density)
Let $1 \le p < \infty$. Then $C_c^\infty(\mathbb{R}^n)$, and so $\mathcal{S}(\mathbb{R}^n)$, is dense in $L^p(\mathbb{R}^n)$.
:::

::: proof
Let $f \in L^p(\mathbb{R}^n)$ and $\varepsilon > 0$. By @thm:lsp-dense there is a continuous $g$ with compact support and $\lVert f - g \rVert_p < \varepsilon$. Let $\varphi$ be a mollifier. By @prop:lsp-mollify, $\lVert g * \varphi_r - g \rVert_p < \varepsilon$ for small $r > 0$. The function $g * \varphi_r$ has compact support. It has derivatives of all orders, since $\partial^\beta (g * \varphi_r) = g * \partial^\beta \varphi_r$ by @thm:mct-parameter-derivative. So $g * \varphi_r \in C_c^\infty(\mathbb{R}^n)$, at the distance less than $2\varepsilon$ from $f$. Finally $\mathcal{S}(\mathbb{R}^n) \subset L^p(\mathbb{R}^n)$: each $f \in \mathcal{S}(\mathbb{R}^n)$ is bounded and integrable, and $|f|^p \le \lVert f \rVert_\infty^{p-1} |f|$.
:::

::: lean prop:ftr-schwartz-dense
:::

Mathlib has $\mathcal{S}(\mathbb{R}^n)$ as `SchwartzMap`, with the seminorms of @eq:ftr-seminorm, and the transform as a continuous linear map of it. The notes of the chapter give the names.

::: check chk:ftr-schwartz
1. Is $x^3 e^{-\pi x^2}$ in $\mathcal{S}(\mathbb{R})$? Is $e^{-\pi x^2} \sin(e^{x^2})$?
2. Compute $\lVert e^{-\pi x^2} \rVert_{1, 0}$, the supremum of $|x| e^{-\pi x^2}$.
3. Let $f \in \mathcal{S}(\mathbb{R}^2)$. Use @eq:ftr-schwartz-rule to write $\xi_1 \, \partial_2 \hat f(\xi)$ as the transform of a function built from $f$.
:::
