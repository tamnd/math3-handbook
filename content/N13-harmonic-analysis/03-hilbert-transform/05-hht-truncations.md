---
title: Truncations and values at a point
---

Until now $Hf$ is a limit in a norm or in measure. Is $Hf(x)$ also the limit of integrals, for almost every $x$? For the block $f = 1_{[0,1]}$ and $0 < \varepsilon < \frac12$ we leave out the part of the integral with $|x - y| \le \varepsilon$. If the distance of $x$ to $0$ and $1$ is more than $\varepsilon$, this part is $0$ by symmetry, and we get $Hf(x)$ exactly. For $|x| < \varepsilon$ we get $\frac1\pi \log \frac{\varepsilon}{1 - x}$, a number near $\frac1\pi \log \varepsilon$. So the cut replaces the pole at $0$ by a flat piece (@fig:hht-truncation), and for each $x \ne 0, 1$ the values become constant for small $\varepsilon$.

::: definition def:hht-truncation (Truncated singular integral)
Let $K$ be a measurable function on $\mathbb{R}^n \setminus \{0\}$ with $|K(x)| \le A |x|^{-n}$, let $\varepsilon > 0$, and let $f \in L^p(\mathbb{R}^n)$ with $1 \le p < \infty$. The **truncated singular integral** of $f$ with the kernel $K$ is
$$ T_\varepsilon f(x) = \int_{|x - y| > \varepsilon} K(x - y) f(y) \, dy \qquad (x \in \mathbb{R}^n) . $$ {#eq:hht-truncation}
For $K(x) = \frac{1}{\pi x}$ on the line we write $H_\varepsilon f$. The **maximal Hilbert transform** of $f$ is $H^* f(x) = \sup_{\varepsilon > 0} |H_\varepsilon f(x)|$.
:::

The function $|x|^{-n} 1_{\{|x| > \varepsilon\}}$ is in $L^{p'}$ for each $p' > 1$, also for $p' = \infty$. So by Hölder's inequality the integral converges absolutely for every $x$. It is a continuous function of $x$, because translation is continuous in $L^p$ (@prop:lsp-translation). So $H^* f$ is a supremum of continuous functions, and the sets $\{ H^* f > \alpha \}$ are open. The truncation of @prop:plch-principal-value also leaves out $|x - y| \ge \frac1\varepsilon$.

::: figure fig:hht-truncation {fig=n13-hht-truncation width=0.8}
The truncated transforms $H_\varepsilon f$ of the block $f = 1_{[0,1]}$ near its jump at $0$, for $\varepsilon = 0.2, 0.05, 0.01$. Each equals $Hf$ (thin) where $|x| > \varepsilon$. At $x = 0$ the values are $\frac1\pi \log \varepsilon = -0.512, -0.954, -1.466$.
:::

## Cotlar's inequality

A bound for each $H_\varepsilon$ is not enough for a supremum over all $\varepsilon$. Cotlar's inequality controls the supremum by the maximal function $M$ of N6 (centred intervals), applied to $f$ and to $Hf$.

::: theorem thm:hht-cotlar (Cotlar's inequality) {lean="none: Mathlib has no Hilbert transform"}
Let $f \in L^p(\mathbb{R})$ with $1 \le p < \infty$. Then for every $x \in \mathbb{R}$
$$ H^* f(x) \le 3 \, \big( M(|Hf|^{1/2})(x) \big)^2 + 220 \, Mf(x) . $$ {#eq:hht-cotlar}
In particular $H^* f \le C ( M(Hf) + Mf )$ with $C = 220$.
:::

We compare $H_\varepsilon f(x)$ with the transform of the far part of $f$ at points $z$ near $x$. The far part has a smooth transform near $x$, so the difference is small. For the near part we use the weak bound. It controls the mean of the square root.

::: proof
Fix $x$ and $\varepsilon$, and assume $Mf(x) < \infty$. Let $f_1 = f$ on $[x - \varepsilon, x + \varepsilon]$ and $f_1 = 0$ elsewhere, and let $f_2 = f - f_1$. Then $f_1 \in L^1 \cap L^p$ with $\lVert f_1 \rVert_1 \le 2 \varepsilon Mf(x)$, and
$$ H_\varepsilon f(x) = \frac1\pi \int \frac{f_2(y)}{x - y} \, dy . $$

*The far part.* Let $J = (x - \frac\varepsilon2, x + \frac\varepsilon2)$. For almost every $z \in J$ the value $H f_2(z)$ is the integral with $z$ in the place of $x$, by @lem:hht-away and part 2 of @thm:hht-kolmogorov. For $|x - y| > \varepsilon$ we have $|z - y| \ge \frac12 |x - y|$, so
$$ \Big| \frac{1}{x - y} - \frac{1}{z - y} \Big| = \frac{|z - x|}{|x - y| \, |z - y|} \le \frac{\varepsilon}{|x - y|^2} . $$
The function $\psi(y) = \min(\frac1\varepsilon, \frac{\varepsilon}{y^2})$ decreases in $|y|$, and $\int \psi = 4$. So @thm:hmx-majorant gives
$$ |H_\varepsilon f(x) - H f_2(z)| \le \frac1\pi \int \psi(x - y) |f(y)| \, dy \le \frac4\pi Mf(x) . $$

*The mean over $J$.* As $H f_2 = Hf - H f_1$, for almost every $z \in J$
$$ |H_\varepsilon f(x)|^{1/2} \le |Hf(z)|^{1/2} + |H f_1(z)|^{1/2} + \big( \tfrac4\pi Mf(x) \big)^{1/2} . $$
We take the mean over $z \in J$. The first term gives at most $M(|Hf|^{1/2})(x)$. For the second we use @prop:hmx-kolmogorov with the exponents $1$ and $\frac12$ on the set $J$ of measure $\varepsilon$, and @eq:hht-weak:
$$ \frac1\varepsilon \int_J |H f_1|^{1/2} \, dz \le \frac1\varepsilon \cdot 2 \varepsilon^{1/2} \big( 9 \lVert f_1 \rVert_1 \big)^{1/2} \le 2 \big( 18 \, Mf(x) \big)^{1/2} . $$
Now $(a + b + c)^2 \le 3 (a^2 + b^2 + c^2)$ gives @eq:hht-cotlar, because $3 \big( 72 + \frac4\pi \big) < 220$. The last claim follows from $(M(|g|^{1/2}))^2 \le Mg$, which is the inequality of Cauchy and Schwarz for the means.
:::

::: corollary cor:hht-pointwise (Maximal bounds and values at a point) {lean="none: Mathlib has no Hilbert transform"}
1. For $1 < p < \infty$ there is $C_p$ with $\lVert H^* f \rVert_p \le C_p \lVert f \rVert_p$ for all $f \in L^p(\mathbb{R})$. There is $C_1$ with $|\{ H^* f > \alpha \}| \le \frac{C_1}{\alpha} \lVert f \rVert_1$ for all $f \in L^1(\mathbb{R})$ and $\alpha > 0$.
2. For $f \in L^p(\mathbb{R})$ with $1 \le p < \infty$
$$ Hf(x) = \lim_{\varepsilon \to 0} \frac1\pi \int_{|x - y| > \varepsilon} \frac{f(y)}{x - y} \, dy \qquad \text{for almost every } x . $$ {#eq:hht-pointwise}
For $p > 1$ also $\lVert H_\varepsilon f - Hf \rVert_p \to 0$.
:::

::: proof
*Part 1.* For $p > 1$ we use @prop:ldiff-maximal-lp for $f$ and for $Hf$, and @thm:hht-riesz. Let $p = 1$, let $h = |Hf|^{1/2}$ and $G = 9 \lVert f \rVert_1$. Then $|\{ h > t \}| \le G t^{-2}$ for $t > 0$. For $\beta > 0$ let $h_\beta = h$ where $h > \frac\beta2$ and $h_\beta = 0$ elsewhere. By @eq:hmx-power
$$ \int h_\beta \, dx = \tfrac\beta2 \, |\{ h > \tfrac\beta2 \}| + \int_{\beta/2}^\infty |\{ h > t \}| \, dt \le \frac{4G}{\beta} . $$
Since $h \le \frac\beta2 + h_\beta$, $Mh > \beta$ implies $M h_\beta > \frac\beta2$. By @thm:ldiff-maximal-inequality $|\{ Mh > \beta \}| \le \frac{6}{\beta} \cdot \frac{4G}{\beta}$. So $(Mh)^2$ satisfies a weak bound with the constant $24 G$, and $Mf$ satisfies one with $3 \lVert f \rVert_1$. By @eq:hht-cotlar, $H^* f$ satisfies one too.

*Part 2.* Let $s$ be continuously differentiable with compact support. Then $H_\varepsilon s(x) \to Hs(x)$ for almost every $x$, by @prop:plch-principal-value, since for small $\varepsilon$ the second cut has no effect at $x$. Such functions are dense in $L^p$ by @prop:lsp-mollify and @thm:lsp-dense. For $f \in L^p$ let $\Lambda f(x) = \limsup_{\varepsilon \to 0} |H_\varepsilon f(x) - Hf(x)|$. Then
$$ \Lambda f = \Lambda (f - s) \le H^*(f - s) + |H(f - s)| \qquad \text{almost everywhere.} $$
By part 1 and Markov's inequality, or by @eq:hht-weak, the set where the right side is larger than $\alpha$ has measure at most $C \alpha^{-p} \lVert f - s \rVert_p^p$. We can make it as small as we want. So $\Lambda f = 0$ almost everywhere. For $p > 1$ the functions $|H_\varepsilon f - Hf|$ have the majorant $H^* f + |Hf|$ in $L^p$, and dominated convergence gives the last claim.
:::

::: pitfall
The symbol $H^*$ is not the adjoint of $H$ here. By @eq:hht-transpose the adjoint is $-H$.
:::

::: check chk:hht-truncations
1. Find $H_\varepsilon 1_{[0,1]}(\frac12)$ for each $\varepsilon > 0$.
2. Where does the proof of @thm:hht-cotlar use the weak bound, and why not the bound on $L^p$?
3. Let $f$ be the function of @eq:hht-not-integrable. What do the two forms of @thm:hht-cotlar say about $H^* f$?
:::
