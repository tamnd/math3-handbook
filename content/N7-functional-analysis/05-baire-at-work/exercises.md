---
title: Exercises
---

::: exercise exr:omap-difference-norm {level=1}
Let $T_k p = k \big( p(1/k) - p(0) \big)$ as in @prop:omap-polynomials. Show that $\lVert T_k \rVert = 2k$ on $C[0, 1]$, with a piecewise linear function $g$ with $g(0) = -1$ and $g = 1$ on $[1/k, 1]$. Then show $\lVert T_k \rVert = 2k$ on the polynomials too, with @thm:sw-weierstrass.
:::

::: exercise exr:omap-projection-norms {level=1}
Let $P$ be the projection of $\mathbb{R}^2$ onto the first axis along the line $y = x$. Find a formula for $P(x, y)$, and show that $\lVert P \rVert = \sqrt2$ for the Euclidean norm. Then find $\lVert P \rVert$ for the norms $\lVert \cdot \rVert_\infty$ and $\lVert \cdot \rVert_1$. Compare with @exr:hahn-projection-norm, which finds a projection of norm $1$ onto each line.
:::

::: exercise exr:omap-c1-norms {level=1}
On $C^1[0, 1]$ let $\lVert f \rVert_a = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ and $\lVert f \rVert_b = |f(0)| + \lVert f' \rVert_\infty$. Show that $\lVert f \rVert_b \le \lVert f \rVert_a \le 2 \lVert f \rVert_b$. Both norms are complete. Which result of Section 5.4 gives the equivalence from the first inequality only?
:::

::: exercise exr:omap-trapezoid {level=2}
1. The composite trapezoid rule with $n$ intervals has the nodes $j/n$ and the weights $\frac{1}{2n}, \frac{1}{n}, \dots, \frac{1}{n}, \frac{1}{2n}$. Show with @prop:omap-quadrature that it converges for each $f \in C[0, 1]$.
2. Cut $[0, 1]$ into $n$ equal intervals, and apply the closed Newton-Cotes rule with $9$ nodes on each of them. Show that these composite rules converge for each $f \in C[0, 1]$, although some weights are negative.
:::

::: exercise exr:omap-derivative-closed {level=2}
Prove part 1 of @prop:omap-derivative-closed. Let $f_n \in C^1[0, 1]$, $f_n \to f$ and $f_n' \to g$ uniformly. Show that $f \in C^1[0, 1]$ and $f' = g$, with the formula $f_n(x) = f_n(0) + \int_0^x f_n'$.
:::

::: exercise exr:omap-weakly-bounded {level=2}
Prove @prop:omap-weakly-bounded. Let $J \colon X \to X^{**}$ be the canonical embedding (@def:hahn-bidual), and apply @thm:baire-uniform-boundedness to the functionals $J x$ with $x \in A$. Which space in the proof must be complete? Show that $X$ need not be complete.
:::

::: exercise exr:omap-inverse-closed {level=2}
1. Let $T \in B(X, Y)$ be one to one. Show that $T^{-1}$, with the domain the range of $T$, is a closed operator from $Y$ to $X$.
2. Deduce that $D F = F'$, with the domain $R$ of @prop:bop-volterra-range, is a closed operator on $L^2[0, 1]$, and that it is not bounded.
:::

::: exercise exr:omap-c0-multipliers {level=2}
1. Let $a$ be a real sequence such that $\sum_n a_n x_n$ converges for each $x \in c_0$. Show that $a \in \ell^1$. Use the functionals $f_N(x) = \sum_{n \le N} a_n x_n$ and @thm:omap-banach-steinhaus.
2. Let $\sum_n a_n x_n$ converge for each $x \in \ell^1$. Show that $a \in \ell^\infty$.
:::

::: exercise exr:omap-hamel-graph {level=2}
Let $X$ be a Banach space of infinite dimension, and let $f$ be the unbounded functional of @exr:bop-unbounded-functional. Show that the graph of $f$ is not closed in $X \times \mathbb{R}$. Show that it is dense, since it is the kernel of a linear functional on $X \times \mathbb{R}$.
:::

::: exercise exr:omap-bilinear-c00 {level=2}
On $c_{00}$ with the sup norm, let $b(x, y) = \sum_k k x_k y_k$. Show that $b$ is bounded in each variable, and that it is not continuous at $(0, 0)$. Which hypothesis of @prop:omap-bilinear fails?
:::

::: exercise exr:omap-partial-sums {level=2}
Let $E_n x = (x_1, \dots, x_n, 0, 0, \ldots)$.

1. Show that $E_n \to I$ strongly on $\ell^2$, and that $\lVert E_n - I \rVert = 1$ for each $n$.
2. Does $E_n x \to x$ hold for each $x$ in $c_0$? In $\ell^\infty$?
:::

::: exercise exr:omap-l1-incomplete {level=2}
Show with @prop:omap-equivalent-norms that $C[0, 1]$ with the norm $\lVert f \rVert_1 = \int_0^1 |f|$ is not complete. Then find an explicit Cauchy sequence for $\lVert \cdot \rVert_1$ with no limit in $C[0, 1]$.
:::

::: exercise exr:omap-lebesgue-compute {level=2 compute=true}
Use @alg:omap-lebesgue.

1. Check that $L_1 = \frac13 + \frac{2 \sqrt3}{\pi}$, first by hand and then with the program.
2. Compute $L_n$ for $n = 10, 100, 1000$, and the differences $L_n - \frac{4}{\pi^2} \log n$. Estimate their limit.
3. How many steps $m$ do you need on each piece for six correct digits of $L_{1000}$?
:::

::: exercise exr:omap-lean {level=2 lean=true}
In Lean with Mathlib, let `E` and `F` be real Banach spaces, and let `T : E →L[ℝ] F` be onto. Prove `IsOpenMap T`, as in @thm:omap-open-mapping. Then let `T` be one to one too, and build `S : F →L[ℝ] E` with `T (S y) = y` for all `y`, as in @thm:omap-bounded-inverse.
:::

::: lean exr:omap-lean
:::

::: exercise exr:omap-open-from-inverse {level=3}
Assume part 1 of @thm:omap-bounded-inverse, and deduce @thm:omap-open-mapping. Let $T \in B(X, Y)$ be onto, and let $M$ be its kernel.

1. Show that $\tilde T [x] = T x$ is a bounded bijection of $X/M$ onto $Y$, and that $X/M$ is a Banach space (@thm:bsp-quotient-banach).
2. Show that the quotient map $\pi$ maps the open unit ball of $X$ onto the open unit ball of $X/M$. Deduce that $\pi$ is an open map.
3. Show that $T = \tilde T \pi$ is an open map.
:::

::: exercise exr:omap-hellinger-ubp {level=3}
Prove @thm:omap-hellinger-toeplitz with @thm:baire-uniform-boundedness in place of the closed graph theorem. For $\lVert x \rVert \le 1$, let $f_x(y) = \langle T x, y \rangle$. Show that $|f_x(y)| \le \lVert T y \rVert$, and find $\lVert f_x \rVert$.
:::

::: exercise exr:omap-fourier-injective {level=3}
Let $f \in L^1[-\pi, \pi]$ have all its Fourier coefficients $0$, and let $G(x) = \int_{-\pi}^x f$.

1. Show that $G$ is absolutely continuous with $G(-\pi) = G(\pi) = 0$. Integrate by parts to show that the coefficients $a_k$ and $b_k$ of $G$ are $0$ for $k \ge 1$.
2. Let $c = a_0 / 2$ for the coefficient $a_0$ of $G$. Show that $G - c$ is orthogonal to each $e^{i n x}$, and deduce from @thm:hilb-trig-complete that $G = c$. Show $c = 0$.
3. Deduce that $f = 0$ almost everywhere.
:::

::: exercise exr:omap-quotient-isometric {level=3}
In the proof of @prop:omap-quotient-ell1, show that $\lVert \tilde T [a] \rVert = \lVert [a] \rVert$ for each $a \in \ell^1$.

1. Show that the closure of $T(t B_{\ell^1})$ contains $t B_X$ for each $t > 0$.
2. Let $\lVert y \rVert < 1$ and $\eta > 0$. Follow step 2 of the proof of @thm:omap-open-mapping with the radii $1, \eta, \eta/2, \ldots$ to find $b$ with $T b = y$ and $\lVert b \rVert_1 < 1 + 2 \eta$.
3. Deduce $\lVert [a] \rVert \le \lVert T a \rVert$, and finish the proof.
:::

::: exercise exr:omap-condensation-1927 {level=4 source=banachsteinhaus1927}
Banach and Steinhaus called this the condensation of singularities.

1. Let $X$ be a Banach space. For each $m \ge 1$ let $Y_m$ be a normed space, and let $T_{m, n} \in B(X, Y_m)$ with $\sup_n \lVert T_{m, n} \rVert = \infty$. Show that the $x$ with $\sup_n \lVert T_{m, n} x \rVert = \infty$ for all $m$ form a residual set of $X$.
2. Show that there is $f \in C_{2\pi}$ whose Fourier series has unbounded partial sums at each rational multiple of $\pi$ in $[-\pi, \pi]$.
:::

::: exercise exr:omap-polya-1933 {level=4 source=polya1933}
Pólya proved @prop:omap-quadrature in 1933, together with these two facts.

1. The nodes of the Gauss rule with $n$ nodes on $[0, 1]$ are the zeros $x_1, \dots, x_n$ of a polynomial of degree $n$ orthogonal to all polynomials of lower degree. Its weights are $w_j = \int_0^1 \ell_j$ with the Lagrange polynomials $\ell_j$. It is exact for the polynomials of degree less than $2n$. Show that $w_j = \int_0^1 \ell_j^2 > 0$, and deduce that the Gauss rules converge for each $f \in C[0, 1]$.
2. Let the rules $Q_n$ have positive weights and converge for each $f \in C[0, 1]$. Show that $Q_n f \to \int_0^1 f$ for each Riemann integrable $f$. For $\varepsilon > 0$, find continuous $g \le f \le h$ with $\int_0^1 (h - g) < \varepsilon$.
:::
