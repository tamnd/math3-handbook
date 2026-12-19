---
title: Exercises
---

::: exercise exr:ldiff-indicator-maximal {level=1}
Let $f = \mathbf{1}_{[0, 1]}$ on $\mathbb{R}$. Find $Mf(x)$ for every $x$. Check that $Mf$ is lower semicontinuous, and that $Mf$ is not integrable.
:::

::: exercise exr:ldiff-step-points {level=1}
Let $f = \sum_{i=1}^{k} c_i \mathbf{1}_{[t_{i-1}, t_i)}$ be a step function with $t_0 < t_1 < \dots < t_k$. Find all the Lebesgue points of $f$.
:::

::: exercise exr:ldiff-square-corner {level=1}
Let $E = [0, 1]^2$ in $\mathbb{R}^2$. Find the limit of $m(E \cap B(x, r)) / m(B(x, r))$ as $r \to 0$ at the corner $x = (0, 0)$ and at the point $x = (\frac12, 0)$ of a side.
:::

::: exercise exr:ldiff-sqrt {level=1}
Show that $F(x) = \sqrt{x}$ is absolutely continuous on $[0, 1]$, but not Lipschitz there.
:::

::: exercise exr:ldiff-maximal-log {level=2}
Let $f(x) = \frac{1}{x \log^2 x}$ for $0 < x < \frac12$ and $f = 0$ elsewhere. Show that $f \in L^1(\mathbb{R})$, and that $Mf(x) \ge \frac{1}{2x \lvert \log x \rvert}$ for $0 < x < \frac14$. Deduce that $Mf$ is not locally integrable.
:::

::: exercise exr:ldiff-two-indicators {level=2}
Let $f = \mathbf{1}_{[0, 1]} + \mathbf{1}_{[2, 3]}$. Find $Mf(\frac32)$ and $Mf(x)$ for $x \ge 3$. For $0 < \alpha \le \frac14$, find $m\{Mf > \alpha\}$ and compare it with the bound of @thm:ldiff-maximal-inequality.
:::

::: exercise exr:ldiff-window-average {level=2}
Let $\varphi = \frac12 \mathbf{1}_{[-1, 1]}$ on $\mathbb{R}$ and $\varphi_\varepsilon(x) = \varepsilon^{-1} \varphi(x / \varepsilon)$. Show that $f * \varphi_\varepsilon(x) = A_\varepsilon f(x)$. For $f = \mathbf{1}_{[0, 1]}$, find the limit of $f * \varphi_\varepsilon(0)$ as $\varepsilon \to 0$.
:::

::: exercise exr:ldiff-ac-bv {level=2}
Show that an absolutely continuous function on $[a, b]$ has bounded variation. Then find a function of bounded variation on $[0, 1]$ that is not absolutely continuous.
:::

::: exercise exr:ldiff-half-density {level=2}
Let $E \subseteq \mathbb{R}$ be measurable, and suppose that $\frac{m(E \cap I)}{m(I)} \le \frac12$ for every bounded open interval $I$. Show that $m(E) = 0$.
:::

::: exercise exr:ldiff-jump-derivative {level=2}
Let $J(x) = \sum_{k} d_k \mathbf{1}_{[x_k, \infty)}(x)$ with $d_k > 0$, $\sum_k d_k < \infty$ and distinct points $x_k$. Use @prop:ldiff-measure-derivative to show that $J' = 0$ almost everywhere.
:::

::: exercise exr:ldiff-vitali-proof {level=3}
Prove part 2 of @thm:ldiff-vitali-lemma. Let $R < \infty$ be the supremum of the radii. Sort the balls into the classes with radii in $(2^{-j-1} R, 2^{-j} R]$. Choose a maximal disjoint subfamily in each class in turn, and show that each ball $B$ meets a chosen ball $B'$ with $B \subseteq 5B'$.
:::

::: exercise exr:ldiff-dyadic-maximal {level=3}
For $f \in L^1(\mathbb{R})$, let $M_d f(x)$ be the supremum of the averages of $\lvert f \rvert$ over the dyadic intervals $[j 2^{-k}, (j + 1) 2^{-k})$ that hold $x$, with $k \in \mathbb{Z}$. Show that $m\{M_d f > \alpha\} \le \frac{1}{\alpha} \lVert f \rVert_1$. Use the maximal dyadic intervals with average larger than $\alpha$.
:::

::: exercise exr:ldiff-lp-points {level=3}
Let $1 \le p < \infty$, and let $f$ be measurable with $\lvert f \rvert^p \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Show that for almost every $x$, $A_r(\lvert f - f(x) \rvert^p)(x) \to 0$ as $r \to 0$. Apply @thm:ldiff-lebesgue-differentiation to $\lvert f - q \rvert^p$ for each rational $q$.
:::

::: exercise exr:ldiff-ftc-proof {level=3}
Let $F$ be absolutely continuous on $[a, b]$. Show that $V_a^b(F) = \int_a^b \lvert F' \rvert$, which extends @eq:bv-variation-integral. Use the variation function $v$ of the proof of @thm:ldiff-ftc.
:::

::: exercise exr:ldiff-hardylittlewood1930 {level=4 source=hardylittlewood1930}
Hardy and Littlewood [@hardylittlewood1930] took averages over the intervals with an end at $x$. Let $M^+ f(x) = \sup_{h > 0} \frac1h \int_x^{x + h} \lvert f \rvert$. For $f \in L^1(\mathbb{R})$ and $\alpha > 0$, show that $m\{M^+ f > \alpha\} \le \frac{1}{\alpha} \lVert f \rVert_1$, with the constant $1$. Apply the rising sun lemma of F. Riesz to $G(x) = \int_0^x \lvert f \rvert - \alpha x$.
:::

::: exercise exr:ldiff-vitali1908 {level=4 source=vitali1908}
Vitali [@vitali1908] proved a covering theorem for a Vitali cover: a family $\mathcal{V}$ of closed intervals of positive length such that each $x \in E$ lies in intervals of $\mathcal{V}$ of arbitrarily small length. Let $E \subseteq \mathbb{R}$ be bounded. Show that there are disjoint $I_1, I_2, \dots$ in $\mathcal{V}$ with $m(E \setminus \bigcup_k I_k) = 0$. Choose $I_{k+1}$ with length more than half the largest length that is still possible, and use $5 I_k$.
:::

::: exercise exr:ldiff-compute {level=2 compute=true}
With the Go package `maximal`, which implements @alg:ldiff-maximal, take the sequence `Sparse(1000, 0.01, 1)` of zeros and ones. Count the points with $Ma > \alpha$ for $\alpha = 0.05$, $0.1$, $0.25$ and $0.5$. Compare the counts with the discrete bound $\frac{3}{\alpha} \sum_j \lvert a_j \rvert$.
:::

::: exercise exr:ldiff-lean {level=2 lean=true}
In Lean with Mathlib, prove that the average of a constant over a ball $B(x, r)$ in $\mathbb{R}$ with $r > 0$ is the constant. Then find the statement of @thm:ldiff-lebesgue-differentiation for a Vitali family.
:::
