---
title: Hausdorff measure
---

Let $\delta > 0$. A δ-cover of a set $E \subseteq X$ is a finite or countable family of sets $U_j$ with $E \subseteq \bigcup_j U_j$ and $\operatorname{diam} U_j \le \delta$ for each $j$.

::: definition def:haus-measure (Hausdorff measure)
Let $s \ge 0$ and $E \subseteq X$. For $\delta > 0$ let
$$ \mathcal{H}^s_\delta(E) = \inf \Big\{ \sum_j (\operatorname{diam} U_j)^s : \{U_j\} \text{ a } \delta\text{-cover of } E \Big\} , $$
where only nonempty $U_j$ count, $(\operatorname{diam} U)^0 = 1$ for nonempty $U$, and $\inf \varnothing = \infty$. The $s$-dimensional **Hausdorff measure** of $E$ is
$$ \mathcal{H}^s(E) = \lim_{\delta \to 0} \mathcal{H}^s_\delta(E) = \sup_{\delta > 0} \mathcal{H}^s_\delta(E) . $$
:::

A smaller $\delta$ allows fewer covers, so $\mathcal{H}^s_\delta(E)$ increases as $\delta$ decreases, and the limit exists in $[0, \infty]$. We use no constant in front of the sum, as [@falconer2014] and Mathlib do. Some books multiply by a constant so that $\mathcal{H}^n$ is Lebesgue measure on $\mathbb{R}^n$. @prop:haus-lebesgue-line bounds this constant; its exact value needs the isodiametric inequality, which we state without proof.

Why must $\delta$ tend to $0$? A large set can cut across the bends of a curve, as in @fig:haus-delta. Small sets must follow every bend, so the sums grow towards the length.

::: figure fig:haus-delta {fig=n6-haus-delta width=0.95}
The graph of $g(x) = 0.25 \sin 3x + 0.08 \sin 11x$ on $[0, 3]$, of length about $3.737$. Left: the curve cut into pieces of diameter at most $\delta = 0.5$, from left to right, each piece as long as it can be. Right: the sum of the diameters of such pieces against $\delta$, from $\delta = 1$ to $\delta = 0.01$. It is an upper bound for $\mathcal{H}^1_\delta$ of the curve. It rises, with one small dip, from $3.04$ to $3.736$, close to the length (dashed).
:::

::: theorem thm:haus-properties (Hausdorff measures are Borel measures)
Let $X$ be a metric space and $s \ge 0$.

1. For each $\delta > 0$, $\mathcal{H}^s_\delta$ is an outer measure on $X$, and so is $\mathcal{H}^s$.
2. $\mathcal{H}^s$ is a metric outer measure. So it is a measure on the Borel sets of $X$.
3. The values of $\mathcal{H}^s_\delta$ and $\mathcal{H}^s$ do not change if only closed sets $U_j$ are allowed.
:::

::: proof
(1) The empty family covers $\varnothing$, and a cover of $B$ covers each $A \subseteq B$. Let $E = \bigcup_i E_i$ and $\varepsilon > 0$. Take a δ-cover of each $E_i$ with sum at most $\mathcal{H}^s_\delta(E_i) + \varepsilon 2^{-i}$. Together they form a δ-cover of $E$, so $\mathcal{H}^s_\delta(E) \le \sum_i \mathcal{H}^s_\delta(E_i) + \varepsilon \le \sum_i \mathcal{H}^s(E_i) + \varepsilon$. Let $\varepsilon \to 0$, then $\delta \to 0$.

(2) Let $\operatorname{dist}(A, B) > \delta$. A set of diameter at most $\delta$ cannot meet both $A$ and $B$. So each δ-cover of $A \cup B$ splits into a δ-cover of $A$ and one of $B$, and $\mathcal{H}^s_\delta(A \cup B) \ge \mathcal{H}^s_\delta(A) + \mathcal{H}^s_\delta(B)$. Let $\delta \to 0$, and use @thm:haus-metric-borel.

(3) The closure $\overline{U}$ of a set has the same diameter as $U$.
:::

For $s = 1$ in the plane, $\mathcal{H}^1$ is the linear measure of @exr:omeas-caratheodory-linear. The outer measures $\mathcal{H}^s_\delta$ need not add on distant sets (@exr:haus-delta-not-metric), so the limit is needed in (2).

::: proposition prop:haus-counting
$\mathcal{H}^0(E)$ is the number of points of $E$ if $E$ is finite, and $\infty$ if $E$ is infinite.
:::

::: proof
$\mathcal{H}^0_\delta(E)$ is the least number of sets of diameter at most $\delta$ that cover $E$. If $E$ has $k$ points and $\delta$ is less than the least distance between two of them, each such set holds at most one point. So $\mathcal{H}^0_\delta(E) = k$, with the $k$ points as the cover. An infinite $E$ has subsets of $k$ points for every $k$, so $\mathcal{H}^0(E) \ge k$ for every $k$.
:::

A map $f$ from $E \subseteq X$ to a metric space $Y$ is Lipschitz with constant $L > 0$ if $d(f(x), f(y)) \le L \, d(x, y)$ for all $x, y \in E$. It is an isometry if $d(f(x), f(y)) = d(x, y)$, and a similarity of ratio $r > 0$ if $d(f(x), f(y)) = r \, d(x, y)$.

::: proposition prop:haus-lipschitz
Let $f : E \to Y$ be Lipschitz with constant $L$ and $s \ge 0$. Then $\mathcal{H}^s(f(E)) \le L^s \, \mathcal{H}^s(E)$. If $f$ is an isometry, then $\mathcal{H}^s(f(E)) = \mathcal{H}^s(E)$.
:::

::: proof
If $\{U_j\}$ is a δ-cover of $E$, the sets $f(U_j \cap E)$ form an $L\delta$-cover of $f(E)$ with $\operatorname{diam} f(U_j \cap E) \le L \operatorname{diam} U_j$. So $\mathcal{H}^s_{L\delta}(f(E)) \le L^s \sum_j (\operatorname{diam} U_j)^s$, hence $\mathcal{H}^s_{L\delta}(f(E)) \le L^s \mathcal{H}^s_\delta(E)$. Let $\delta \to 0$. An isometry has an inverse $f(E) \to E$ that is also an isometry, which gives the other inequality.
:::

::: proposition prop:haus-scaling
If $f : E \to Y$ is a similarity of ratio $r$, then $\mathcal{H}^s(f(E)) = r^s \, \mathcal{H}^s(E)$. In particular $\mathcal{H}^s(rE + x) = r^s \, \mathcal{H}^s(E)$ for $E \subseteq \mathbb{R}^n$, $r > 0$ and $x \in \mathbb{R}^n$.
:::

::: proof
Use @prop:haus-lipschitz for $f$ with $L = r$, and for its inverse with $L = 1/r$.
:::

Now we compare $\mathcal{H}^n$ with Lebesgue measure $m_n$. Let $\alpha_n = \pi^{n/2}/\Gamma(\frac n2 + 1)$ be the volume of the unit ball in $\mathbb{R}^n$ ($\Gamma$ is Euler's gamma function), so $\alpha_1 = 2$ and $\alpha_2 = \pi$.

::: proposition prop:haus-lebesgue-line
1. On $\mathbb{R}$, $\mathcal{H}^1(E) = m^*(E)$ for every set $E$.
2. On $\mathbb{R}^n$ with the Euclidean distance, $\mathcal{H}^n = \kappa_n m_n$ on the Borel sets, for a constant $\kappa_n = \mathcal{H}^n((0, 1]^n)$ with $1 \le \kappa_n \le n^{n/2}$.
:::

::: proof
(1) A set $U \subseteq \mathbb{R}$ lies in an interval of length $\operatorname{diam} U$, so $m^*(U) \le \operatorname{diam} U$. For each δ-cover of $E$, $m^*(E) \le \sum_j m^*(U_j) \le \sum_j \operatorname{diam} U_j$, so $m^*(E) \le \mathcal{H}^1_\delta(E)$. Conversely, take open intervals $I_k$ that cover $E$ with $\sum_k \ell(I_k) \le m^*(E) + \varepsilon$ (@eq:omeas-outer). Cut each $I_k$ into finitely many intervals of length at most $\delta$. They form a δ-cover with the same sum, so $\mathcal{H}^1_\delta(E) \le m^*(E) + \varepsilon$.

(2) Translations are isometries, so $\mathcal{H}^n$ is a translation invariant Borel measure by @thm:haus-properties and @prop:haus-lipschitz. Let $Q = (0, 1]^n$. Cut $Q$ into $k^n$ cubes of side $1/k$ and diameter $\sqrt n/k$. This gives $\mathcal{H}^n_{\sqrt n/k}(Q) \le k^n (\sqrt n/k)^n = n^{n/2}$, so $\kappa_n \le n^{n/2}$. A set $U$ of diameter $d$ lies in a closed cube of side $d$, so $m_n^*(U) \le d^n$. For each cover of $Q$, $1 = m_n(Q) \le \sum_j (\operatorname{diam} U_j)^n$, so $\kappa_n \ge 1$. Now @thm:omeas-translation-unique gives $\mathcal{H}^n = \kappa_n m_n$.
:::

The exact constant is $\kappa_n = 2^n/\alpha_n$, so $\kappa_1 = 1$ and $\kappa_2 = 4/\pi \approx 1.273$. We state this without proof. One half follows from the isodiametric inequality, which we also state without proof [@mattila1995, Chapter 4]: a Borel set $U \subseteq \mathbb{R}^n$ has $m_n(U) \le \alpha_n (\operatorname{diam} U/2)^n$, the volume of a ball of the same diameter. For a cover by closed sets $U_j$ it gives $\sum_j (\operatorname{diam} U_j)^n \ge \frac{2^n}{\alpha_n} \sum_j m_n(U_j)$, so $\kappa_n \ge 2^n/\alpha_n$. The other half needs a covering theorem of the kind proved in Chapter 10. Books that want $\mathcal{H}^n = m_n$ on $\mathbb{R}^n$ multiply @def:haus-measure by $\alpha_n/2^n$, as [@mattila1995] does.

The constant depends on the distance. With $d_\infty(x, y) = \max_i |x_i - y_i|$ on $\mathbb{R}^n$, a set of diameter $t$ still lies in a cube of side $t$, and a cube of side $1/k$ has diameter $1/k$. The proof of (2) then gives $1 \le \kappa_n \le 1$, so $\mathcal{H}^n = m_n$ exactly. This is the case that Mathlib proves (see the notes).

::: example ex:haus-segment
A segment $S$ of length $\ell$ in $\mathbb{R}^n$ is the image of $[0, \ell]$ under an isometry. By @prop:haus-lipschitz and @prop:haus-lebesgue-line, $\mathcal{H}^1(S) = m([0, \ell]) = \ell$.
:::

::: check chk:haus-measure
1. Find $\mathcal{H}^0(\{0, \frac12, 1\})$ and $\mathcal{H}^1(\{0, \frac12, 1\})$.
2. Find $\mathcal{H}^1$ of the boundary of the unit square in $\mathbb{R}^2$.
3. With the Euclidean distance, find $\mathcal{H}^2$ of the unit disc, using $\kappa_2 = 4/\pi$.
:::
