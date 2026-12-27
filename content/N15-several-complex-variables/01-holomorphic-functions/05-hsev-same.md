---
title: What stays the same, and what does not
---

Many theorems of one variable pass to $\mathbb{C}^n$ by one method: cut the open set by complex lines. For $a \in \mathbb{C}^n$ and $v \ne 0$ the *complex line* through $a$ with the direction $v$ is $\{ a + \tau v : \tau \in \mathbb{C} \}$. If $f \in \mathcal{O}(\Omega)$, then
$$ \tau \mapsto f(a + \tau v) $$ {#eq:hsev-slice}
is a holomorphic function of one variable on the open set of all $\tau$ with $a + \tau v \in \Omega$. This follows from @eq:hsev-derivative, and its derivative is $\sum_j v_j \partial_j f$. We call it a *slice* of $f$. @fig:hsev-lines shows the slices of a ball.

::: figure fig:hsev-lines {fig=n15-hsev-lines width=0.62}
The ball $B(a, \varepsilon)$ in $\Omega$ is cut by complex lines through $a$. Each line is drawn as a real line, but it is a plane over the real numbers, and it meets the ball in a disc with center $a$. These discs fill the ball, and any two of them meet only in $a$.
:::

## Identity, maximum, open maps

::: theorem thm:hsev-identity (Identity theorem) {lean="none: Mathlib has it for analytic functions as AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq"}
Let $\Omega \subseteq \mathbb{C}^n$ be a domain and $f, g \in \mathcal{O}(\Omega)$. Suppose that $f = g$ on an open subset of $\Omega$ that is not empty, or that $\partial^\nu f(a) = \partial^\nu g(a)$ for one $a \in \Omega$ and all $\nu$. Then $f = g$ on $\Omega$.
:::

::: proof
Put $h = f - g$, and let $A$ be the set of all $z \in \Omega$ with $\partial^\nu h(z) = 0$ for all $\nu$. In both cases $A$ is not empty. It is closed in $\Omega$, because all $\partial^\nu h$ are continuous. If $z \in A$, then the series @eq:hsev-taylor of $h$ at $z$ is 0, so $h = 0$ on a polydisc with center $z$. All points of this polydisc lie in $A$. So $A$ is also open, and since $\Omega$ is connected, $A = \Omega$.
:::

::: theorem thm:hsev-maximum (Maximum principle) {lean="none: Mathlib has it as Complex.eqOn_of_isPreconnected_of_isMaxOn_norm"}
Let $\Omega \subseteq \mathbb{C}^n$ be a domain and $f \in \mathcal{O}(\Omega)$. If $\lvert f \rvert$ has a local maximum at some $a \in \Omega$, then $f$ is constant. If $\Omega$ is bounded and $f$ is continuous on $\overline\Omega$, then $\lvert f \rvert$ takes its maximum over $\overline\Omega$ at a point of the boundary.
:::

::: proof
Let $\lvert f \rvert \le \lvert f(a) \rvert$ on $B(a, \varepsilon) \subseteq \Omega$. For each $v$ with $\lvert v \rvert = 1$ the slice @eq:hsev-slice on the disc $\lvert \tau \rvert < \varepsilon$ has a local maximum of its absolute value at $\tau = 0$. By @thm:cif-maximum-modulus it is constant. So $f = f(a)$ on the ball, and by @thm:hsev-identity on $\Omega$.

If $\Omega$ is bounded, then $\overline\Omega$ is compact, and $\lvert f \rvert$ has a maximum at some $p \in \overline\Omega$. If $p \in \Omega$, then $f$ is constant on $\Omega$ and by continuity on $\overline\Omega$. The boundary is not empty, because $\Omega$ is bounded, so each boundary point is a maximum too.
:::

::: theorem thm:hsev-open (Open mapping theorem for functions) {lean="none: Mathlib has it as AnalyticOnNhd.is_constant_or_isOpen"}
Let $f$ be holomorphic and not constant on the domain $\Omega \subseteq \mathbb{C}^n$. Then $f(U)$ is open in $\mathbb{C}$ for each open $U \subseteq \Omega$.
:::

::: proof
Let $a \in U$ and $B(a, \varepsilon) \subseteq U$. By @thm:hsev-identity $f$ is not constant on this ball. So there is a slice through $a$ that is not constant on $\lvert \tau \rvert < \varepsilon$. By @thm:argp-open-mapping its image is an open set. This set contains $f(a)$ and lies in $f(U)$.
:::

The theorem is for functions, with values in $\mathbb{C}$. For maps with values in $\mathbb{C}^2$ it is false, and @sec:hsev-maps gives an example.

## Limits and compactness

A sequence $f_k$ converges *locally uniformly* on $\Omega$ if it converges uniformly on each compact subset of $\Omega$.

::: theorem thm:hsev-weierstrass (Weierstrass's theorem) {lean="none: Mathlib has only the case of one variable, TendstoLocallyUniformlyOn.differentiableOn"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $f_k \in \mathcal{O}(\Omega)$ and $f_k \to f$ locally uniformly on $\Omega$. Then $f \in \mathcal{O}(\Omega)$, and $\partial^\nu f_k \to \partial^\nu f$ locally uniformly on $\Omega$ for each $\nu$.
:::

::: proof
The limit is continuous. By @thm:cif-weierstrass it is holomorphic in each variable. So $f \in \mathcal{O}(\Omega)$ by @thm:hsev-equivalent. Let $K \subset \Omega$ be compact. By @cor:mcont-nearest-point $K$ has a positive distance from the complement of $\Omega$, so there is $\delta > 0$ such that $K_\delta$ in @eq:hsev-compact-estimate is a compact subset of $\Omega$. That estimate for $f_k - f$ gives $\sup_K \lvert \partial^\nu (f_k - f) \rvert \le \nu! \, \delta^{-\lvert \nu \rvert} \sup_{K_\delta} \lvert f_k - f \rvert \to 0$.
:::

We can say this with a topology on $\mathcal{O}(\Omega)$. Let
$$ K_m = \{ z \in \Omega : \lvert z \rvert \le m , \ \lvert z - w \rvert \ge \tfrac1m \text{ for all } w \notin \Omega \} , \qquad \lVert f \rVert_m = \sup_{K_m} \lvert f \rvert , $$ {#eq:hsev-exhaustion}
where $\lVert f \rVert_m = 0$ if $K_m$ is empty. The sets $K_m$ are compact, their union is $\Omega$, and $K_m$ lies in the interior of $K_{m+1}$. So each compact subset of $\Omega$ lies in some $K_m$, and $f_k \to f$ locally uniformly means that $\lVert f_k - f \rVert_m \to 0$ for each $m$.

::: proposition prop:hsev-frechet (The space of holomorphic functions) {lean="none: not in Mathlib for several complex variables"}
Let $\Omega \subseteq \mathbb{C}^n$ be open. With the seminorms $\lVert \cdot \rVert_m$ of @eq:hsev-exhaustion, $\mathcal{O}(\Omega)$ is a Fréchet space, @def:lcvx-frechet. Each $\partial^\nu$ is a continuous linear map from $\mathcal{O}(\Omega)$ to itself.
:::

::: proof
If all $\lVert f \rVert_m$ are 0, then $f = 0$. Let $(f_k)$ be a Cauchy sequence for each seminorm. Then it converges uniformly on each $K_m$ to a function $f$, and $f \in \mathcal{O}(\Omega)$ by @thm:hsev-weierstrass. So the space is complete. By @eq:hsev-compact-estimate for each $m$ there are $C$ and $l$ with $\lVert \partial^\nu f \rVert_m \le C \lVert f \rVert_l$ for all $f$, and this is continuity.
:::

A family $\mathcal{F} \subseteq \mathcal{O}(\Omega)$ is *locally bounded* if for each compact $K \subset \Omega$ there is a number $M_K$ with $\lvert f \rvert \le M_K$ on $K$ for all $f \in \mathcal{F}$. In the space above this says that each seminorm is bounded on $\mathcal{F}$.

::: theorem thm:hsev-montel (Montel's theorem) {lean="none: not in Mathlib for several complex variables"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and let $\mathcal{F} \subseteq \mathcal{O}(\Omega)$ be locally bounded. Then each sequence in $\mathcal{F}$ has a subsequence that converges locally uniformly on $\Omega$, and its limit is in $\mathcal{O}(\Omega)$.
:::

::: proof
We show that the functions have a common modulus of continuity on each $K_m$. Then we use the theorem of Arzelà and Ascoli.

Fix $m$ and write $K = K_m$. Take $\delta > 0$ such that $K_\delta$ is a compact subset of $\Omega$, and let $\lvert f \rvert \le M$ on $K_\delta$ for all $f \in \mathcal{F}$. Let $z, w \in K$ with $\lvert z - w \rvert_\infty < \frac12 \delta$. On the polydisc with center $w$ and all radii $\delta$ we have $\lvert f \rvert \le M$. By @eq:hsev-osgood
$$ \lvert f(z) - f(w) \rvert \le \frac{4M}{\delta} \sum_{j=1}^n \lvert z_j - w_j \rvert \qquad \text{for all } f \in \mathcal{F} . $$
So the real parts and the imaginary parts of the functions in $\mathcal{F}$ are bounded and equicontinuous on $K_m$. By @thm:asc-arzela-ascoli, used twice, each sequence in $\mathcal{F}$ has a subsequence that converges uniformly on $K_m$.

Given a sequence, choose a subsequence that converges uniformly on $K_1$, from it one that converges uniformly on $K_2$, and so on. The sequence with the $m$-th member of the $m$-th subsequence converges uniformly on each $K_m$. The limit is holomorphic by @thm:hsev-weierstrass.
:::

Hurwitz's theorem on limits of functions without zeros holds in $\mathbb{C}^n$ too. You prove it in @exr:hsev-hurwitz.

## Zeros are never isolated

Here is the first difference. For $n = 1$ the zeros of a function $f \ne 0$ on a domain have no limit point in the domain. For $n \ge 2$ no zero is isolated.

::: proposition prop:hsev-zeros (No isolated zeros) {lean="none: not in Mathlib"}
Let $n \ge 2$, let $\Omega \subseteq \mathbb{C}^n$ be open, $f \in \mathcal{O}(\Omega)$ and $f(a) = 0$. Then each neighborhood of $a$ contains a zero $b \ne a$ of $f$.
:::

::: proof
We may take $a = 0$ and set all variables except the first two to 0. So let $n = 2$, and let $f(z, w)$ be holomorphic near $\overline{P}(0, (\varepsilon, \varepsilon))$. If $f(z, 0) = 0$ for all $\lvert z \rvert < \varepsilon$, we are done. If not, put $h_k(z) = f(z, \varepsilon / k)$ on the disc $\lvert z \rvert < \varepsilon$. The functions $h_k$ converge uniformly to $f(z, 0)$, which is not identically 0 and has a zero at $z = 0$. By part 2 of @thm:argp-hurwitz some $h_k$ has a zero $z$. So $f(z, \varepsilon / k) = 0$ at a point with $w \ne 0$.
:::

::: example ex:hsev-zero (The zeros of zw)
The zero set of $f(z, w) = zw$ is the union of the two complex lines $z = 0$ and $w = 0$. @fig:hsev-zero shows its real points. Each of the lines is a plane over the real numbers, and in the 4 real dimensions of $\mathbb{C}^2$ they meet only at the origin.

So $f$ vanishes on a set with many limit points and is not 0. The identity theorem of N5, @thm:cif-identity, asks for one limit point. In $\mathbb{C}^n$ this is not enough: $f(z, w) = z$ is 0 on a whole complex line. @thm:hsev-identity needs an open set, or all derivatives at one point.
:::

::: figure fig:hsev-zero {fig=n15-hsev-zero width=0.55}
The real points of the zero set of $zw$ are the two axes. The curves $zw = c$ for four small values of $c$ come close to the cross. They have no corner and no double point.
:::

The set $zw = c$ with $c \ne 0$ is a graph, $w = c/z$. The cross is not a graph of a smooth function near the origin, in any coordinates. The next section makes this exact.

::: check chk:hsev-same
1. Is $\mathbb{C}^n \setminus \{ z : z_1 = 0 \}$ connected? Use slices to find a path between two of its points.
2. Let $f \in \mathcal{O}(B_2)$ with $f(z, 0) = 0$ for all $\lvert z \rvert < 1$. Must $f$ be 0? Must $\partial_1^k f(0) = 0$ for all $k$?
3. Is the family of all $f_k(z, w) = z^k w$ locally bounded on $\Delta^2$? Is it locally bounded on $\mathbb{C}^2$?
:::
