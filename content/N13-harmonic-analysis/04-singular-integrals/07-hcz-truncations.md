---
title: Values almost everywhere
---

For $f \in L^p$ the operator $T$ of @thm:hcz-main is a limit in $L^p$. We want the limit at almost every point, and for this we need one bound for all truncations at the same time. Let $T$ be a Calderón-Zygmund operator with the kernel $K$. For $f \in L^p(\mathbb{R}^n)$, $1 \le p < \infty$, and each $x$ let
$$ T_\varepsilon f(x) = \int_{|x - y| > \varepsilon} K(x, y) f(y) \, dy , \qquad T^* f(x) = \sup_{\varepsilon > 0} |T_\varepsilon f(x)| . $$ {#eq:hcz-maximal-truncation}
The integral converges absolutely, as in Section 4.4. For fixed $x$ it is continuous from the right in $\varepsilon$, so the supremum over the rational $\varepsilon$ is the same, and $T^* f$ is a Borel function.

::: pitfall
In this section $T^*$ is the maximal truncation. It is not the adjoint of $T$. It is not linear, but it is sublinear.
:::

For the Hilbert transform Chapter 3 proves Cotlar's inequality $H^* f \le C (M(Hf) + Mf)$ (@thm:hht-cotlar). It follows there from a form with the power $\frac12$, and here we allow each power $r < 1$. With the power the inequality is also useful for $f \in L^1$, where $M(Tf)$ can be infinite everywhere.

::: theorem thm:hcz-cotlar (Cotlar's inequality) {lean="none: new; the Carleson project proves a form of it, but Mathlib does not"}
Let $T$ be a Calderón-Zygmund operator with the constants $A$ and $\delta$.

1. Let $0 < r < 1$. There is a constant $C$ that depends only on $n$, $\delta$ and $r$ such that for $f \in L^p(\mathbb{R}^n)$, $1 \le p < \infty$, and every $x$
$$ T^* f(x) \le C \Big( \big( M(|Tf|^r)(x) \big)^{1/r} + A \, Mf(x) \Big) . $$ {#eq:hcz-cotlar}
2. There is a constant $C$ that depends only on $n$ and $\delta$ with
$$ \lVert T^* f \rVert_p \le C A \max(p, p') \lVert f \rVert_p \quad (1 < p < \infty) , \qquad |\{T^* f > \alpha\}| \le \frac{C A}{\alpha} \lVert f \rVert_1 . $$ {#eq:hcz-maximal-bounds}
:::

The idea is to compare $T_\varepsilon f(x)$ with $Tf$ at the points $w$ near $x$. Let $f_2$ be the part of $f$ outside $B_\varepsilon(x)$. Then $T_\varepsilon f(x)$ is the integral for $Tf_2$ at the point $x$, and by the smoothness of $K$ it is almost $Tf_2(w)$. The part of $f$ near $x$ is controlled by its mean.

::: proof
*Part 1.* Let $f_1 = f$ on $\{|x - y| \le \varepsilon\}$, $f_1 = 0$ elsewhere, and $f_2 = f - f_1$. Let $B = B_{\varepsilon/2}(x)$. By @prop:hcz-kernel-formula almost every $w \in B$ satisfies $Tf_2(w) = \int K(w, y) f_2(y) \, dy$. For $|x - y| > \varepsilon$ we have $|x - y| > 2|x - w|$, so condition 3 of @def:hcz-kernel gives
$$ |T_\varepsilon f(x) - Tf_2(w)| \le A \Big( \frac\varepsilon2 \Big)^\delta \int_{|x - y| > \varepsilon} \frac{|f(y)|}{|x - y|^{n + \delta}} \, dy \le \frac{2^n \omega_n}{2^\delta - 1} \, A \, Mf(x) . $$
For the last step cut the domain into the shells $2^k \varepsilon < |x - y| \le 2^{k+1} \varepsilon$. On such a shell the integral is at most $(2^k \varepsilon)^{-n-\delta} \, \omega_n (2^{k+1} \varepsilon)^n \, Mf(x)$. The function $f_1$ is in $L^1 \cap L^p$, and both extensions of $T$ agree there, as we saw after @thm:hcz-weak. Since $Tf_2 = Tf - Tf_1$, we get for almost every $w \in B$
$$ |T_\varepsilon f(x)| \le |Tf(w)| + |Tf_1(w)| + C A \, Mf(x) . $$
Take the $r$-th power, which is subadditive for $r < 1$, and the mean over $w \in B$. The first term gives at most $M(|Tf|^r)(x)$. The second is bounded by @prop:hmx-kolmogorov and the weak bound for $f_1 \in L^1$:
$$ \frac{1}{|B|} \int_B |Tf_1|^r \, dw \le \frac{1}{1 - r} \Big( \frac{C A}{|B|} \lVert f_1 \rVert_1 \Big)^r \le \frac{1}{1 - r} \big( 2^n C A \, Mf(x) \big)^r . $$
Now take the power $\frac1r$. The constant does not depend on $\varepsilon$.

*Part 2.* Let $r = \frac12$ and $h = |Tf|^{1/2}$. For $p > 1$ the maximal inequality on $L^{2p}$ (@ex:hip-maximal) has a constant that depends only on $n$, because $2p \ge 2$. So $\lVert (Mh)^2 \rVert_p = \lVert Mh \rVert_{2p}^2 \le C_n \lVert h \rVert_{2p}^2 = C_n \lVert Tf \rVert_p$. With @eq:hcz-weak-lp and $\lVert Mf \rVert_p \le C_n p' \lVert f \rVert_p$ this gives the first bound.

Let $p = 1$ and $N = C A \lVert f \rVert_1$, so $|\{h > t\}| \le N t^{-2}$ by the weak bound. Since $h \le h 1_{\{h > t\}} + t$, @thm:ldiff-maximal-inequality gives
$$ |\{Mh > 2t\}| \le \frac{3^n}{t} \int_{\{h > t\}} h \, dx = \frac{3^n}{t} \Big( t \, |\{h > t\}| + \int_t^\infty |\{h > s\}| \, ds \Big) \le \frac{2 \cdot 3^n N}{t^2} . $$
So $(Mh)^2$ satisfies a weak bound with the constant $8 \cdot 3^n N$, and so does $Mf$ with $3^n \lVert f \rVert_1$. Now @eq:hcz-cotlar gives the second bound.
:::

For $1 < p < \infty$, Hölder's inequality turns @eq:hcz-cotlar with $r = \frac12$ into $T^* f \le C (M(Tf) + A \, Mf)$, the form of Chapter 3.

::: corollary cor:hcz-pointwise (Singular integrals almost everywhere) {lean="none: new; Mathlib has no singular integrals"}
Let $K(x - y)$ be a Calderón-Zygmund kernel, let $K$ satisfy @eq:hcz-cancel, and suppose that $\int_{\varepsilon < |x| < 1} K \, dx$ has a limit for $\varepsilon \to 0$. Let $f \in L^p(\mathbb{R}^n)$ with $1 \le p < \infty$. Then $T_\varepsilon f(x) \to Tf(x)$ for almost every $x$.
:::

::: proof
By @thm:hcz-main $T$ is a Calderón-Zygmund operator, and the truncations of both sections are the same. Let $\Lambda f(x)$ be the upper limit of $|T_\varepsilon f(x) - Tf(x)|$ for $\varepsilon \to 0$. For $h \in C^1(\mathbb{R}^n)$ with compact support $\Lambda h = 0$ almost everywhere, by part 3 of @thm:hcz-main. So $\Lambda f \le T^*(f - h) + |T(f - h)|$ almost everywhere. By @eq:hcz-maximal-bounds, @eq:hcz-main and Markov's inequality
$$ |\{\Lambda f > 2\alpha\}| \le \Big( \frac{C}{\alpha} \lVert f - h \rVert_p \Big)^p , $$
where $C$ does not depend on $h$. Such $h$ are dense in $L^p$, so $\{\Lambda f > 2\alpha\}$ is a null set for each $\alpha > 0$.
:::

So for a Riesz transform the limit in @eq:hcz-riesz-transform exists at almost every $x$, also for $f \in L^1$. For $n = 1$ this is @cor:hht-pointwise. A Calderón-Zygmund operator that is not a convolution has the bounds @eq:hcz-maximal-bounds too, but its truncations need not converge.

::: check chk:hcz-truncations
1. What are $T_\varepsilon$ and $T^*$ for the identity $T = I$?
2. Which step of the proof of part 1 fails for $r = 1$ and $f \in L^1$?
3. Under the hypotheses of @cor:hcz-pointwise show that $|Tf| \le T^* f$ almost everywhere.
:::
