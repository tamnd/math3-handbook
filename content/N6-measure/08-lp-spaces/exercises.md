---
title: Exercises
---

::: exercise exr:lsp-indicator {level=1}
Let $\mu(A) > 0$ and $c$ be a number. Find $\lVert c \mathbf{1}_A \rVert_p$ for $1 \le p \le \infty$. For which $p$ is $\mathbf{1}_A$ in $L^p(\mu)$ when $\mu(A) = \infty$?
:::

::: exercise exr:lsp-conjugate {level=1}
Find the conjugates of $p = \frac32$, $2$ and $3$. Show that $(p - 1)(q - 1) = 1$ and $q = \frac{p}{p - 1}$ for conjugate $p, q \in (1, \infty)$.
:::

::: exercise exr:lsp-inverse-sqrt {level=1}
Let $a > 0$. For which $p \in [1, \infty]$ is $x^{-a}$ in $L^p(0, 1)$? In $L^p(1, \infty)$? Show that it lies in no $L^p(0, \infty)$.
:::

::: exercise exr:lsp-decay {level=2}
Show that $(1 + |x|)^{-1}$ is in $L^p(\mathbb{R})$ exactly for $1 < p \le \infty$. Let $1 \le p < r < \infty$. With powers of this function and of $x^{-1} \mathbf{1}_{(0, 1)}$, show that neither of $L^p(\mathbb{R})$ and $L^r(\mathbb{R})$ contains the other.
:::

::: exercise exr:lsp-ell-p {level=2}
Let $1 \le p < r \le \infty$. Show that $(k^{-1/p})_{k \ge 1}$ is in $\ell^r$ but not in $\ell^p$, so the inclusion of @prop:lsp-inclusions is strict.
:::

::: exercise exr:lsp-typewriter {level=2}
Let $f_n$ be the typewriter of @fig:lsp-typewriter. Show that $f_n \to 0$ in $L^p$ for $p < \infty$ and in measure, but not in $L^\infty$. Find a subsequence that converges to $0$ almost everywhere, as @prop:lsp-riesz-subsequence promises.
:::

::: exercise exr:lsp-three-holder {level=2}
Let $p, q, r \in (1, \infty)$ with $\frac1p + \frac1q + \frac1r = 1$. Show that $\int |f g h| \, d\mu \le \lVert f \rVert_p \lVert g \rVert_q \lVert h \rVert_r$.
:::

::: exercise exr:lsp-limit-infinity {level=2}
Let $f \in L^r(\mu)$ for some $r < \infty$. Show that $\lVert f \rVert_p \to \lVert f \rVert_\infty$ as $p \to \infty$. Use the set $\{|f| > t\}$ for $t < \lVert f \rVert_\infty$ for a lower bound, and $|f|^p \le \lVert f \rVert_\infty^{p - r} |f|^r$ for an upper bound.
:::

::: exercise exr:lsp-interpolation {level=2}
Let $1 \le p_0 < p < p_1 < \infty$ and $\frac1p = \frac{\theta}{p_0} + \frac{1 - \theta}{p_1}$ with $0 < \theta < 1$. Show that $\lVert f \rVert_p \le \lVert f \rVert_{p_0}^\theta \lVert f \rVert_{p_1}^{1 - \theta}$.
:::

::: exercise exr:lsp-escape {level=2}
Let $f_k = \mathbf{1}_{[k, k + 1]}$ on $\mathbb{R}$. Show that $f_k \to 0$ at every point, but not in measure and in no $L^p$. Which condition of part 2 of @prop:lsp-modes fails?
:::

::: exercise exr:lsp-nearest-step {level=2}
Let $V_n \subseteq L^2(0, 1)$ be the functions that are constant on each interval $(\frac{j - 1}{n}, \frac{j}{n})$. Show that the projection of $f$ on $V_n$ (@thm:lsp-projection) takes the mean value of $f$ on each interval. Find the distance from $f(x) = x$ to $V_n$.
:::

::: exercise exr:lsp-mollify-error {level=2}
Let $\varphi$ be an even mollifier on $\mathbb{R}$ and $0 < \varepsilon \le \frac12$. Show that $\lVert \mathbf{1}_{[0, 1]} * \varphi_\varepsilon - \mathbf{1}_{[0, 1]} \rVert_1 = 2 \varepsilon \int |y| \varphi(y) \, dy$.
:::

::: exercise exr:lsp-compute {level=2 compute=true}
For $p = \frac32, 2, 3, 6$, draw $10\,000$ pairs of vectors $a, b \in \mathbb{R}^{10}$ with normal entries. Find the largest values of the ratios $H = \frac{\lVert a b \rVert_1}{\lVert a \rVert_p \lVert b \rVert_q}$ and $M = \frac{\lVert a + b \rVert_p}{\lVert a \rVert_p + \lVert b \rVert_p}$. Then find two vectors with $H = 1$ and two with $M = 1$.
:::

::: exercise exr:lsp-lean {level=2 lean=true}
In Lean with Mathlib, the $L^p$ norm of $f$ is `eLpNorm f p μ`, with values in $[0, \infty]$. Prove Minkowski's inequality (@thm:lsp-minkowski) in the form `eLpNorm (f + g) p μ ≤ eLpNorm f p μ + eLpNorm g p μ` for `1 ≤ p`, with `MeasureTheory.eLpNorm_add_le`.
:::

::: exercise exr:lsp-dominated-measure {level=3}
Let $1 \le p < \infty$, $f_k \to f$ in measure and $|f_k| \le g$ with $g \in L^p(\mu)$. Show that $f_k \to f$ in $L^p$. Use @prop:lsp-riesz-subsequence on a subsequence.
:::

::: exercise exr:lsp-clarkson {level=3}
Let $2 \le p < \infty$.

1. For real $a$ and $b$, show that $|a + b|^p + |a - b|^p \le 2^{p - 1} (|a|^p + |b|^p)$. Compare with the $\ell^2$ norm of $(a + b, a - b)$.
2. Deduce that $\big\lVert \frac{f + g}{2} \big\rVert_p^p + \big\lVert \frac{f - g}{2} \big\rVert_p^p \le \frac12 \big( \lVert f \rVert_p^p + \lVert g \rVert_p^p \big)$.
3. Let $\lVert f \rVert_p = \lVert g \rVert_p = 1$ and $\lVert f - g \rVert_p \ge \delta$. Show that $\lVert \frac{f + g}{2} \rVert_p^p \le 1 - (\delta / 2)^p$.
:::

::: exercise exr:lsp-riesz-dual {level=4}
Let $1 < p \le 2$, let $q$ be the conjugate of $p$, and let $\Lambda$ be linear on $L^p[0, 1]$ with $|\Lambda f| \le C \lVert f \rVert_p$. Show that there is $g \in L^q[0, 1]$ with $\lVert g \rVert_q \le C$ and $\Lambda f = \int f g$ for all $f \in L^p$ [@riesz1910].

1. Use $L^2 \subseteq L^p$ and @prop:lsp-l2-functional to find $g \in L^2$.
2. Test $\Lambda$ on $f = |g|^{q - 1} \operatorname{sign}(g) \mathbf{1}_{\{|g| \le N\}}$.
3. Extend the formula from the bounded functions to all of $L^p$.
:::

::: exercise exr:lsp-kr-converse {level=4}
Let $1 \le p < \infty$ and let $\mathcal{F} \subseteq L^p(\mathbb{R}^n)$ be totally bounded. Prove that $\mathcal{F}$ has the three properties of @thm:lsp-kolmogorov-riesz. Use a finite $\delta$-net, and @prop:lsp-translation and dominated convergence for each of its points [@hancheolsen2010].
:::
