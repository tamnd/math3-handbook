---
title: The Riesz transforms decide
---

The Riesz transforms $R_j$ of @def:hcz-riesz-transform also tell us if $f$ is in $H^1$.

::: theorem thm:hhs-riesz (Riesz transforms and $H^1$) {lean="none: new; Mathlib has no singular integrals and no Hardy spaces"}
Let $f \in L^1(\mathbb{R}^n)$. Then $f \in H^1(\mathbb{R}^n)$ if and only if $R_1 f, \dots, R_n f$ are all in $L^1(\mathbb{R}^n)$. There is $C$ that depends only on $n$ with
$$ \frac1C \lVert f \rVert_{H^1} \le \lVert f \rVert_1 + \sum_{j=1}^n \lVert R_j f \rVert_1 \le C \lVert f \rVert_{H^1} . $$ {#eq:hhs-riesz}
For $n = 1$ the condition is $Hf \in L^1(\mathbb{R})$.
:::

The second inequality is @thm:hhs-singular. For the first one we give the proof for $n = 1$. For $n \ge 2$ the theorem is due to Fefferman and Stein [@feffermanstein1972], and [@stein1993, Chapter III] has a proof.

The idea for $n = 1$: for real $f$ the function $f + i Hf$ is the boundary value of an analytic function $G$ in the upper half-plane. At each point $|G|^{1/2}$ is at most its mean over small circles. So we can use the maximal theorem for $|f + i Hf|^{1/2} \in L^2$ in place of $|f + i Hf| \in L^1$.

::: lemma lem:hhs-square-root (The square root of an analytic function) {lean="none: new; Mathlib has subharmonic functions, but no statement on powers of analytic functions"}
Let $G$ be holomorphic on an open set $U \subseteq \mathbb{C}$. For each $z_0 \in U$ and all small $r > 0$
$$ |G(z_0)|^{1/2} \le \frac{1}{2\pi} \int_0^{2\pi} |G(z_0 + r e^{is})|^{1/2} \, ds . $$ {#eq:hhs-square-root}
:::

::: proof
If $G(z_0) = 0$, the left side is $0$. If $G(z_0) \ne 0$, then $G$ has no zeros in some disc $D$ around $z_0$. By @cor:cint-log-simply-connected there is a holomorphic $g$ on $D$ with $g^2 = G$. So $|G|^{1/2} = |g|$ on $D$. By @prop:cif-mean-value $g(z_0)$ is the mean of $g$ over each circle around $z_0$ in $D$, and $|g(z_0)|$ is at most the mean of $|g|$.
:::

@fig:hhs-subharmonic shows a circle around a zero of $G$ and a circle near it.

::: figure fig:hhs-subharmonic {fig=n13-hhs-subharmonic width=0.95}
The function $G(z) = z (z + 2)$ on the circle $|z - z_0| = r$ for $r = 0.4$ and two centers: the zero $z_0 = 0$ (left) and $z_0 = 0.3$ (right). The curves are $|G|$ and $|G|^{1/2}$ against the angle, the dashed lines are their means, and the dots are their values at $z_0$.
:::

::: proof (Proof of @thm:hhs-riesz)
*First inequality for $n = 1$.* The operator $H$ maps real functions to real functions. So $\operatorname{Re} f$ and $\operatorname{Im} f$ have integrable transforms too, and it is enough to treat real $f$. Let $f, Hf \in L^1(\mathbb{R})$ and $h = f + i Hf$. For $x \in \mathbb{R}$ and $t > 0$ let
$$ G(x + it) = \frac i\pi \int_{\mathbb{R}} \frac{f(y)}{x + it - y} \, dy = (P_t * f)(x) + i \, (Q_t * f)(x) , \qquad Q_t(x) = \frac{x}{\pi (x^2 + t^2)} . $$
So $G$ is holomorphic for $t > 0$. For each $\varepsilon > 0$ and $t \ge \varepsilon$ we have $|G(x + it)| \le \frac{1}{\pi \varepsilon} \lVert f \rVert_1$. By dominated convergence $G(x + it) \to 0$ for $|x| + t \to \infty$ in $t \ge \varepsilon$.

*Boundary values.* We have $P_\varepsilon * f \to f$ almost everywhere by @thm:hmx-fatou. Let $q = Q_1 - \frac{1}{\pi x} 1_{\{|x| > 1\}}$. This function is odd, and $|q| \le P_1$, because $q(x) = - \frac{1}{\pi x (x^2 + 1)}$ for $|x| > 1$. So $Q_\varepsilon * f = H_\varepsilon f + f * q_\varepsilon$, where $H_\varepsilon f$ is the integral in @eq:hht-pointwise. As $\int q = 0$,
$$ |f * q_\varepsilon(x)| = \Big| \int \big( f(x - y) - f(x) \big) \, q_\varepsilon(y) \, dy \Big| \le \int P_\varepsilon(y) \, |f(x - y) - f(x)| \, dy . $$
The proof of @thm:hmx-fatou shows that the right side tends to $0$ at each Lebesgue point $x$ of $f$. By @eq:hht-pointwise $H_\varepsilon f \to Hf$ almost everywhere. Hence $G(x + i\varepsilon) \to h(x)$ for almost every $x$. Moreover $|G(x + i\varepsilon)| \le W(x)$ with $W = H^* f + 2 Mf$, and $|\{W > \alpha\}| \le \frac C\alpha \lVert f \rVert_1$ by @cor:hht-pointwise and @thm:ldiff-maximal-inequality.

*A harmonic majorant.* Fix $\varepsilon > 0$. The function $x \mapsto |G(x + i\varepsilon)|^{1/2}$ is continuous and tends to $0$ at infinity. Let $u$ be its Poisson extension. It is harmonic for $t > 0$ and continuous for $t \ge 0$ by @thm:fpde-half-plane. It also tends to $0$ at infinity. For boundary values with compact support this follows from $P_t(x) \le \frac{1}{\pi \sqrt{x^2 + t^2}}$, and the rest of the boundary values can be uniformly small.

Let $V(x, t) = |G(x + i(t + \varepsilon))|^{1/2} - u(x, t)$ for $t \ge 0$. $V$ is continuous, it is $0$ for $t = 0$, and it tends to $0$ at infinity. If $V$ is positive somewhere, it has a largest value $m > 0$. The set where $V = m$ is closed in the half-plane $t > 0$. By @lem:hhs-square-root and the mean value property of $u$ (@thm:harm-mean-value), $V$ is at most its mean over small circles, so the set is open too. Then $V = m$ for all $t > 0$, and this contradicts $V = 0$ for $t = 0$. So $V \le 0$, that is,
$$ |G(x + i(t + \varepsilon))|^{1/2} \le \int P_t(x - y) \, |G(y + i\varepsilon)|^{1/2} \, dy . $$ {#eq:hhs-majorant}

*The limit $\varepsilon \to 0$.* The integrand is at most $P_t(x - y) W(y)^{1/2}$. This function is integrable: where $W \le 1$ it is at most $P_t(x - y)$, and the set $\{W > 1\}$ has finite measure, so $W^{1/2}$ is integrable over it by @prop:hmx-kolmogorov. By dominated convergence
$$ |(P_t * f)(x)| \le |G(x + it)| \le \Big( \int P_t(x - y) \, |h(y)|^{1/2} \, dy \Big)^2 \le \big( M(|h|^{1/2})(x) \big)^2 . $$
The last step is part 3 of @prop:hmx-poisson for $|h|^{1/2} \in L^2$. As $M$ is bounded on $L^2$,
$$ \Big\lVert \sup_{t > 0} |P_t * f| \Big\rVert_1 \le C \int |h| \, dx \le C \big( \lVert f \rVert_1 + \lVert Hf \rVert_1 \big) . $$ {#eq:hhs-poisson-maximal}

*From the Poisson kernel to $M_\Phi$.* The kernel $P_1$ decays only like $x^{-2}$. But a sum of three dilates decays faster:
$$ \Phi = \frac52 P_1 - 2 P_2 + \frac12 P_3 = \frac{60}{\pi (1 + x^2)(4 + x^2)(9 + x^2)} . $$
Here $L = 5$, so $\lVert \Phi \rVert_{(L)} < \infty$, and $\int \Phi = 1$. We have $\Phi_t = \frac52 P_t - 2 P_{2t} + \frac12 P_{3t}$, so $M_\Phi f \le 5 \sup_t |P_t * f|$. By @thm:hhs-maximal and @eq:hhs-poisson-maximal $f \in H^1$ and $\lVert f \rVert_{H^1} \le C (\lVert f \rVert_1 + \lVert Hf \rVert_1)$.
:::

The step to real $f$ is necessary. For complex $f$ the function $f + i Hf$ does not control $f$: it is $0$ if $\hat f(\xi) = 0$ for all $\xi > 0$.

::: corollary cor:hhs-hilbert (The Hilbert transform on $H^1$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
The Hilbert transform maps $H^1(\mathbb{R})$ onto itself, and $H(Hf) = -f$ for $f \in H^1(\mathbb{R})$.
:::

::: proof
Let $f_m \to f$ in $H^1$, where the $f_m$ are finite sums of multiples of atoms. Then $Hf_m \to Hf$ in $L^1$ by @thm:hhs-singular, so $H(Hf_m) \to H(Hf)$ in measure. As $f_m \in L^2$, we have $H(Hf_m) = -f_m$. So $H(Hf) = -f$. Now $Hf$ and $H(Hf)$ are in $L^1$, and @thm:hhs-riesz gives $Hf \in H^1$.
:::

In particular $\int f = \int Hf = 0$ if $f$ and $Hf$ are in $L^1(\mathbb{R})$.

::: check chk:hhs-riesz
1. Where does the proof use $|G|^{1/2}$, and why does $|G|$ not do?
2. Is $f(x) = \frac{1}{1 + x^2}$ in $H^1(\mathbb{R})$? And $g(x) = \frac{x}{(1 + x^2)^2}$?
3. Check $\int \Phi = 1$ for $\Phi = \frac52 P_1 - 2P_2 + \frac12 P_3$, and find the terms $x^{-2}$ and $x^{-4}$ of $\Phi$ at infinity.
:::
