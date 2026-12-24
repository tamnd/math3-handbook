---
title: Excess and Lipschitz approximation
---

From now on $m < n$. The goal of this section and the next is the theorem of Allard. If an integral varifold with bounded mean curvature is close to a plane with multiplicity $1$ in a ball, then it is a smooth graph in a smaller ball. We need a number that measures "close to a plane". There are two good choices: the tilt of the tangent planes and the height above the plane. @fig:vrfd-excess shows that they can differ.

::: definition def:vrfd-excess (Tilt excess) {lean="none: Mathlib has no varifolds"}
Let $V$ be a varifold in $U$, let $B(x, r) \subset U$ and $T \in \mathbf{G}(n, m)$. The **tilt excess** of $V$ in $B(x, r)$ with respect to $T$ is
$$ E(x, r, T) = r^{-m} \int_{B(x, r) \times \mathbf{G}(n, m)} |P_S - P_T|^2 \, dV(y, S) . $$ {#eq:vrfd-excess}
:::

If the weight of the ball is finite, then $E(x, r, T)$ is continuous in $T$, so it has a minimum over the compact set $\mathbf{G}(n, m)$ (@exr:vrfd-best-plane). The excess does not change under dilations: $V$ in $B(x, r)$ and $(\eta_{x,r})_\# V$ in $B(0, 1)$ have the same. If $B(y, s) \subset B(x, r)$, then $E(y, s, T) \le (\frac rs)^m E(x, r, T)$. A mean curvature bounded by $\Lambda$ becomes $\Lambda r$ after the dilation. So we can take $x = 0$ and $r = 1$ in proofs.

::: figure fig:vrfd-excess {fig=n20-vrfd-excess width=0.95}
(a) A nearly flat curve in a ball, and a line $T$. Up to a factor the excess is the average of $|P_S - P_T|^2 = 2 \sin^2 \beta$, where $\beta$ is the angle between the tangent and $T$. (b) A height that is small everywhere, with tangents that are steep. For surfaces with bounded mean curvature @lem:vrfd-caccioppoli excludes this.
:::

::: example ex:vrfd-saddle (The excess of a saddle)
Let $M$ be the graph of $u = \varepsilon x_1 x_2$ in $\mathbb{R}^3$ and let $T$ be the plane $x_3 = 0$. With the unit normal $N = \frac{(-\nabla u, 1)}{\sqrt{1 + |\nabla u|^2}}$ we get $|P_S - P_T|^2 = 2 - 2 N_3^2 = \frac{2 |\nabla u|^2}{1 + |\nabla u|^2}$. The area element is $\sqrt{1 + |\nabla u|^2}$, and $|\nabla u| = \varepsilon |x|$. So
$$ E(0, r, T) = r^{-2} \int_{\{ |x|^2 + u^2 < r^2 \}} \frac{2 \varepsilon^2 |x|^2}{\sqrt{1 + \varepsilon^2 |x|^2}} \, dx \approx r^{-2} \cdot 2 \varepsilon^2 \cdot 2\pi \frac{r^4}{4} = \pi \varepsilon^2 r^2 $$ {#eq:vrfd-saddle}
to first order in $\varepsilon^2$. For $r = 1$ the program `SaddleExcess` gives $0.9943 \, \pi \varepsilon^2$ for $\varepsilon = 0.1$ and $1.0000 \, \pi \varepsilon^2$ for $\varepsilon = 0.01$. The factor $r^2$ is typical for a smooth surface and its tangent plane. In the next section we find nearly this rate of decay for all surfaces with small excess.
:::

## The tilt is bounded by the height

::: lemma lem:vrfd-caccioppoli (Inequality of Caccioppoli) {lean="none: Mathlib has no varifolds"}
Let $V$ have mean curvature bounded by $\Lambda$ in $B(x, r)$. For every $T \in \mathbf{G}(n, m)$ and $z \in \mathbb{R}^n$
$$ E \big( x, \tfrac r2, T \big) \le 2^m \Big( \frac{146}{r^{m+2}} \int_{B(x, r)} |P_{T^\perp}(y - z)|^2 \, d\lVert V \rVert(y) + 2 \Lambda^2 r^2 \cdot \frac{\lVert V \rVert(B(x, r))}{r^m} \Big) . $$ {#eq:vrfd-caccioppoli}
:::

::: proof
Let $\varphi \in C_c^1(B(x, r))$ with $0 \le \varphi \le 1$, $\varphi = 1$ on $B(x, \frac r2)$ and $|\nabla \varphi| \le \frac3r$. Let $w(y) = P_{T^\perp}(y - z)$, and take the field $X = \varphi^2 w$. Its derivative is $\varphi^2 P_{T^\perp} + 2 \varphi \, w \otimes \nabla \varphi$. By @eq:vrfd-plane-distance
$$ \operatorname{div}_S X = \varphi^2 \operatorname{tr}(P_S P_{T^\perp}) + 2 \varphi \, \nabla \varphi \cdot P_S w = \tfrac12 \varphi^2 |P_S - P_T|^2 + 2 \varphi \, \nabla \varphi \cdot P_S w . $$ {#eq:vrfd-height-field}
Since $P_T w = 0$, we have $P_S w = (P_S - P_T) w$ and $|P_S w| \le |P_S - P_T| \, |w|$. With @eq:vrfd-bounded-curvature this gives
$$ \begin{aligned} \tfrac12 \int \varphi^2 |P_S - P_T|^2 \, dV &\le 2 \int \varphi |\nabla \varphi| \, |P_S - P_T| \, |w| \, dV + \Lambda \int \varphi^2 |w| \, d\lVert V \rVert \\ &\le \tfrac14 \int \varphi^2 |P_S - P_T|^2 \, dV + 4 \int |\nabla \varphi|^2 |w|^2 \, d\lVert V \rVert + \Lambda \int \varphi^2 |w| \, d\lVert V \rVert . \end{aligned} $$
Subtract the first term on the right, multiply by $4$, and use $4 \Lambda |w| \le 2 \Lambda^2 r^2 + 2 r^{-2} |w|^2$. The integral of $\varphi^2 |P_S - P_T|^2$ is at most $(144 + 2) r^{-2} \int_{B(x, r)} |w|^2 \, d\lVert V \rVert + 2 \Lambda^2 r^2 \lVert V \rVert(B(x, r))$. Divide by $(\frac r2)^m$.
:::

The proof is the one for harmonic functions, with $w$ in place of the solution. For a graph with small slope the height is the solution. @eq:vrfd-height-field shows why the square of the tilt appears without an error: the coordinate functions are harmonic on a stationary varifold.

## Nearly flat balls

The next lemma collects what we need from compactness. It says that a varifold with a small excess and little mass looks like a disc, for the eye that ignores details of size $\varepsilon r$. Its constant $\delta$ is not explicit.

::: lemma lem:vrfd-flat (Nearly flat balls) {lean="none: Mathlib has no varifolds"}
For each $\varepsilon \in (0, \frac14)$ there is a $\delta = \delta(n, m, \varepsilon) \in (0, 1)$ with the following property. Let $V$ be an integral varifold in $B(x, r)$ with mean curvature bounded by $\Lambda$. Let $M$ be the support of $\lVert V \rVert$, let $x \in M$, and
$$ \Lambda r \le \delta , \qquad \lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m , \qquad E(x, r, T) \le \delta . $$ {#eq:vrfd-flat-hypothesis}

1. If $y \in M$ and $|y - x| \le (1 - \varepsilon) r$, then $|P_{T^\perp}(y - x)| \le \varepsilon r$.
2. If $z \in x + T$ and $|z - x| \le (1 - \varepsilon) r$, then there is a $y \in M$ with $|y - z| \le \varepsilon r$.
3. If $y \in M$ with $|y - x| \le \frac34 r$ and $0 < s \le \frac r8$, then $\lVert V \rVert(B(y, s)) \le (1 + \varepsilon) \, \omega_m s^m$.
:::

::: proof
Take $x = 0$ and $r = 1$, and rotate so that $T$ is always the same plane. Suppose that there is no $\delta$ for some $\varepsilon$. Then there are varifolds $V_j$ with @eq:vrfd-flat-hypothesis for $\delta = \frac1j$ for which one of the three claims fails, and we can assume that it is always the same. Let $\mu_j = \lVert V_j \rVert$ and let $M_j$ be its support.

*The limit.* By @thm:vrfd-compactness a subsequence converges in $B(0, 1)$ to a stationary varifold $V$. For $\psi \in C_c(B(0, 1))$ with $0 \le \psi \le 1$ we have $\int \psi |P_S - P_T|^2 \, dV_j \le \frac1j$. So $\int \psi |P_S - P_T|^2 \, dV = 0$, and $V = \mu \otimes \delta_T$. The weight satisfies $\mu(B(0, 1)) \le \liminf_j \mu_j(B(0, 1)) \le \omega_m$. For $s < r < 1$ the bound @eq:vrfd-lower-mass gives $\mu(B(0, r)) \ge \mu(\overline{B}(0, s)) \ge \limsup_j \mu_j(\overline{B}(0, s)) \ge \omega_m s^m$. Let $s \to r$. Then @lem:vrfd-one-direction says that $\mu = \mathcal{H}^m \llcorner (T \cap B(0, 1))$.

*Points of $M_j$ tend to $T$.* Let $y_j \in M_j$ with $y_j \to y$ and $|y| < 1$. For small $s > 0$ and large $j$ we have $\mu(\overline{B}(y, 2s)) \ge \limsup_j \mu_j(B(y_j, s)) \ge \omega_m s^m$ by @eq:vrfd-lower-mass. So $y$ lies in the support of $\mu$, that is, in $T$.

*Claim 1.* If it fails for all $j$, there are $y_j \in M_j$ with $|y_j| \le 1 - \varepsilon$ and $|P_{T^\perp} y_j| > \varepsilon$. The limit $y$ of a subsequence has $|P_{T^\perp} y| \ge \varepsilon$ and lies in $T$. This is a contradiction.

*Claim 2.* If it fails, there are $z_j \in T$ with $|z_j| \le 1 - \varepsilon$ and $\mu_j(B(z_j, \varepsilon)) = 0$. For the limit $z$ of a subsequence $\mu(B(z, \frac\varepsilon2)) \le \liminf_j \mu_j(B(z, \frac\varepsilon2)) = 0$. But $z \in T$, a contradiction.

*Claim 3.* If it fails, take a subsequence with $y_j \to y$. Then $y \in T$ and $|y| \le \frac34$. For $t > \frac18$ we get $\limsup_j \mu_j(B(y_j, \frac18)) \le \mu(\overline{B}(y, t)) = \omega_m t^m$. So $\mu_j(B(y_j, \frac18)) \le (1 + \frac\varepsilon2) \omega_m 8^{-m}$ for large $j$. By @thm:vrfd-monotonicity the bound $\mu_j(B(y_j, s)) \le e^{1/j} (1 + \frac\varepsilon2) \omega_m s^m$ holds for all $s \le \frac18$. For large $j$ this is less than $(1 + \varepsilon) \omega_m s^m$, a contradiction.
:::

By claim 3 the density is at most $1 + \varepsilon$ on $M$ near $x$. It is at least $1$, and it is a whole number almost everywhere. So the multiplicity is $1$ almost everywhere in $B(x, \frac34 r)$.

## Most of the varifold is a graph

A small excess in one ball does not exclude small steep parts. We throw away the points around which the excess is large at some scale. By a covering argument these points have little weight. The other points lie on a graph. @fig:vrfd-approximation shows the picture.

::: figure fig:vrfd-approximation {fig=n20-vrfd-approximation width=0.95}
A curve that is a graph of small slope over most of the disc $D$. In the shaded parts the excess is large at some scale. There the curve is replaced by the graph of a Lipschitz function $f$ (dashed). The shaded parts have a total length of at most a constant times the excess.
:::

::: lemma lem:vrfd-lipschitz-approximation (Lipschitz approximation) {lean="none: Mathlib has no varifolds"}
Let $0 < L \le 1$ and $0 < h \le \frac{1}{16}$. There are numbers $\eta > 0$ and $C$ that depend only on $n, m, L$, and a $\delta > 0$ that depends on $n, m, L, h$, with the following property. Let $V$ be an integral varifold in $B(0, r)$ that satisfies the hypotheses of @lem:vrfd-flat with $x = 0$ and this $\delta$. Let $E = E(0, r, T)$, $D = \{ z \in T : |z| < \frac r4 \}$ and $Z = \{ y : |P_T y| < \frac r4 , \, |P_{T^\perp} y| < \frac r4 \}$. Let
$$ G = \Big\{ y \in M \cap \overline{B} \big( 0, \tfrac r2 \big) : E(y, s, T) \le \eta \text{ for all } 0 < s \le \tfrac{r}{16} \Big\} . $$ {#eq:vrfd-good-set}
Then $G$ is compact, and there is a function $f \colon T \to T^\perp$ with $\operatorname{Lip}(f) \le L$ and $|f| \le h r$ such that:

1. $y = P_T y + f(P_T y)$ for all $y \in G$;
2. $\lVert V \rVert \big( \overline{B}(0, \frac r2) \setminus G \big) \le C E r^m$ and $\mathcal{H}^m(D \setminus P_T(G)) \le C E r^m$;
3. $V$ has the multiplicity $1$ almost everywhere in $B(0, \frac r2)$, and at almost every $y \in G$ the tangent plane of $V$ is the tangent plane of the graph of $f$;
4. $|P_{T^\perp} y| \le h r$ for all $y \in M \cap Z$;
5. if $G = M \cap \overline{B}(0, \frac r2)$, then $M \cap Z = \{ z + f(z) : z \in D \}$.
:::

::: proof
Let $r = 1$ and $\mu = \lVert V \rVert$. Choose $\varepsilon = \min(\frac L4, \frac{1}{16})$, let $\delta_1 = \delta(n, m, \varepsilon)$ be the number of @lem:vrfd-flat, and let $\eta = \delta_1$. Then choose $\varepsilon_1 \le \min(h, \frac{L}{128}, \frac{1}{200}, \delta_1)$. The final $\delta$ is at most $\delta(n, m, \varepsilon_1)$ and at most $\delta_1$, and we make it smaller once more in Step 3. So the three claims of @lem:vrfd-flat hold in $B(0, 1)$ with $\varepsilon_1$. In particular
$$ \mu(B(y, s)) \le (1 + \delta_1) \, \omega_m s^m \qquad \text{for } y \in M \cap \overline{B} \big( 0, \tfrac12 \big) , \ 0 < s \le \tfrac18 . $$ {#eq:vrfd-mass-all-scales}
For $y \in G$ and $s \le \frac{1}{16}$ the ball $B(y, s)$ satisfies the hypotheses of @lem:vrfd-flat for $\varepsilon$. Claim 4 is claim 1 of that lemma, since $Z \subset B(0, \frac12)$. The first half of claim 3 was shown above.

*Step 1: the rest is small.* The set $M \cap \overline{B}(0, \frac12)$ is compact. If $y_j \in G$ and $y_j \to y$, then the lemma of Fatou gives $E(y, s, T) \le \eta$, because the balls are open. So $G$ is compact. For each $y \in M \cap \overline{B}(0, \frac12) \setminus G$ there is an $s \le \frac{1}{16}$ with $\int_{B(y, s) \times \mathbf{G}(n, m)} |P_S - P_T|^2 \, dV > \eta s^m$. By @thm:ldiff-vitali-lemma there are countably many disjoint balls $B(y_i, s_i)$ of this kind such that the balls $B(y_i, 5 s_i)$ cover this set. By monotonicity in the balls $B(y_i, \frac12)$ we have $\mu(B(y_i, 5s_i)) \le C s_i^m$ with $C = C(n, m)$. Hence
$$ \mu \big( \overline{B}(0, \tfrac12) \setminus G \big) \le C \sum_i s_i^m \le \frac C\eta \sum_i \int_{B(y_i, s_i) \times \mathbf{G}(n, m)} |P_S - P_T|^2 \, dV \le \frac C\eta \, E . $$

*Step 2: $G$ is a graph.* Let $y, y' \in G$ and $d = |y - y'| > 0$. If $2d \le \frac{1}{16}$, then claim 1 of @lem:vrfd-flat in $B(y, 2d)$ gives $|P_{T^\perp}(y - y')| \le 2 \varepsilon d \le \frac L2 d$. If $d > \frac{1}{32}$, then the same claim in $B(0, 1)$ gives $|P_{T^\perp}(y - y')| \le 2 \varepsilon_1 \le 64 \varepsilon_1 d \le \frac L2 d$. In both cases $|P_T(y - y')| \ge (1 - \frac L2) d \ge \frac d2$, and so
$$ |P_{T^\perp}(y - y')| \le L \, |P_T(y - y')| . $$ {#eq:vrfd-graph-slope}
So $G$ is the graph of a function on $P_T(G)$ with the Lipschitz constant $L$ and with values in the ball of radius $\varepsilon_1 \le h$. By @thm:lipf-kirszbraun it extends to $T$ with the same constant. The nearest point projection onto the closed ball of radius $h$ in $T^\perp$ has the Lipschitz constant $1$. The composition is $f$, and claim 1 holds. The second half of claim 3 is @cor:rcfb-locality for $M$ and the graph of $f$.

*Step 3: the shadow of $G$.* Let $z \in D$. By claim 2 of @lem:vrfd-flat with $\varepsilon_1$ there is a $y_1 \in M$ with $|y_1 - z| \le \varepsilon_1$. The ball $B(y_1, \varepsilon_1)$ has at least the weight $e^{-1} \omega_m \varepsilon_1^m$ by @eq:vrfd-lower-mass. If $\delta$ is so small that $\frac C\eta \delta$ is less than this number, then the ball contains a point of $G$. So the distance $\rho$ of $z$ from the compact set $P_T(G)$ is at most $2 \varepsilon_1 \le \frac{1}{100}$.

Let $\rho > 0$, and choose $y \in G$ with $|P_T y - z| = \rho$. The point $z' = y + (z - P_T y)$ lies in $y + T$, and $P_T z' = z$. Use claim 2 of @lem:vrfd-flat in $B(y, 4\rho)$ with $\varepsilon \le \frac{1}{16}$. It gives a $y'' \in M$ with $|y'' - z'| \le \frac\rho4$. The ball $B(y'', \frac\rho4)$ lies in $B(0, \frac12)$, and $P_T$ maps it into $\{ z_1 \in T : |z_1 - z| < \frac\rho2 \}$. This disc does not meet $P_T(G)$. So the ball does not meet $G$, and
$$ \mu \Big( \big\{ y \in \overline{B}(0, \tfrac12) \setminus G : |P_T y - z| < \tfrac\rho2 \big\} \Big) \ge e^{-1} \omega_m \big( \tfrac\rho4 \big)^m . $$ {#eq:vrfd-hole}
Cover $D \setminus P_T(G)$ by these discs. By @thm:ldiff-vitali-lemma there are disjoint discs with the radii $\frac{\rho_i}{2}$ such that the discs with the radii $\frac{5 \rho_i}{2}$ still cover. The sum of their measures is at most $C \sum_i \rho_i^m$. By @eq:vrfd-hole this is at most $C \mu(\overline{B}(0, \frac12) \setminus G) \le \frac C\eta E$. This is claim 2.

*Step 4: no bad points.* If $G = M \cap \overline{B}(0, \frac12)$, then the left side of @eq:vrfd-hole is $0$. So no $z \in D$ has a distance $\rho > 0$ from $P_T(G)$, and $D \subset P_T(G)$. For $z \in D$ the point $z + f(z)$ lies in $G \subset M$. Conversely, $M \cap Z \subset G$ lies on the graph.
:::

We need two bounds for $f$. Let $A = Df(z)$ at a point $z = P_T y$ with $y \in G$ where claim 3 holds, and let $a_1, a_2, \dots$ be the singular values of $A$. The tangent plane is $S = \{ v + Av : v \in T \}$. The planes $S$ and $T$ have the angles $\arctan a_i$, so
$$ |P_S - P_T|^2 = 2 \sum_i \frac{a_i^2}{1 + a_i^2} , \qquad |A|^2 \le |P_S - P_T|^2 \le 2 |A|^2 , $$ {#eq:vrfd-slope-tilt}
where the lower bound uses $a_i \le L \le 1$. The projection $P_T$ from the graph to $T$ does not increase measure. On $D \setminus P_T(G)$ we have $|Df|^2 \le m$. So claim 2 gives
$$ \int_D |Df|^2 \, dz \le E r^m + m \, \mathcal{H}^m(D \setminus P_T(G)) \le C E r^m . $$ {#eq:vrfd-energy}

::: check chk:vrfd-excess
1. Where does the proof of @lem:vrfd-caccioppoli use that $V$ is nearly stationary?
2. Two parallel planes with a small distance have the excess $0$. Which hypothesis of @lem:vrfd-flat fails for a ball around a point of one of them, and which claim?
3. Why is $\eta$ chosen before $\varepsilon_1$ and $\delta$ in the proof of @lem:vrfd-lipschitz-approximation?
:::
