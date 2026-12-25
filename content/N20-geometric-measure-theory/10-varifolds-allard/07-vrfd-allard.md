---
title: Allard's theorem
---

The Lipschitz function $f$ of the last section is nearly harmonic. A harmonic function has a tangent plane at $0$, and near $0$ it leaves this plane at a rate of second order. So the varifold has a much smaller excess in a small ball, with respect to a slightly different plane. This step can be repeated, and that is the whole proof. The scheme is the one for the partial regularity of elliptic systems in N11, Section 12.7.

## The function is nearly harmonic

::: lemma lem:vrfd-nearly-harmonic (Nearly harmonic) {lean="none: Mathlib has no varifolds"}
Let $V$, $E$, $D$ and $f$ be as in @lem:vrfd-lipschitz-approximation, with $r = 1$ and $L = 1$. There is a $C = C(n, m)$ such that for every unit vector $e \in T^\perp$ and every $\zeta \in C_c^1(D)$
$$ \Big| \int_D \nabla (f \cdot e) \cdot \nabla \zeta \, dz \Big| \le C (E + \Lambda) \sup |\nabla \zeta| . $$ {#eq:vrfd-nearly-harmonic}
:::

::: proof
Let $\chi \in C_c^1(T^\perp)$ be $1$ for $|w| \le \frac18$ and $0$ for $|w| \ge \frac{3}{16}$. The field $X(y) = \zeta(P_T y) \chi(P_{T^\perp} y) e$ has compact support in $Z$. By claim 4 of @lem:vrfd-lipschitz-approximation $\chi = 1$ near $M \cap Z$. There $DX = e \otimes \nabla \zeta$, and $\nabla \zeta \in T$, so
$$ \operatorname{div}_S X = \nabla \zeta \cdot P_S e = \nabla \zeta \cdot (P_S - P_T) e . $$ {#eq:vrfd-vertical-field}

*On the good set.* At almost every $y \in G$ the plane is $S = \{ v + Av \}$ with $A = Df(P_T y)$. The part of $P_S e$ in $T$ is $(1 + A^T A)^{-1} A^T e$: the vector $v$ for which $e - v - Av$ is orthogonal to $S$ satisfies $A^T e = v + A^T A v$. The area element of the graph is $\sqrt{\det(1 + A^T A)}$. Since $|A|$ is bounded, the matrix $\sqrt{\det(1 + A^T A)} \, (1 + A^T A)^{-1}$ differs from the unit matrix by at most $C |A|^2$. And $A^T e = \nabla(f \cdot e)$. The multiplicity is $1$, so
$$ \Big| \int_{G \times \mathbf{G}(n, m)} \operatorname{div}_S X \, dV - \int_{D \cap P_T(G)} \nabla (f \cdot e) \cdot \nabla \zeta \, dz \Big| \le C \sup |\nabla \zeta| \int_D |Df|^2 \, dz \le C E \sup |\nabla \zeta| $$
by @eq:vrfd-energy.

*On the rest.* On $Z \setminus G$ the integrand @eq:vrfd-vertical-field is at most $C |\nabla \zeta|$, and on $D \setminus P_T(G)$ we have $|\nabla (f \cdot e)| \le 1$. Both sets have the measure at most $C E$. So $\int_D \nabla(f \cdot e) \cdot \nabla \zeta \, dz$ and $\delta V(X)$ differ by at most $C E \sup |\nabla \zeta|$. Finally $|\delta V(X)| \le \Lambda \int |X| \, d\lVert V \rVert \le C \Lambda \sup |\zeta| \le C \Lambda \sup |\nabla \zeta|$.
:::

The next proofs use facts on harmonic functions from N9. For $m = 1$ harmonic functions are affine, and these facts are clear.

::: lemma lem:vrfd-harmonic-approximation (Harmonic approximation) {lean="none: a compactness argument in a Sobolev space of a disc, which Mathlib does not have in 2026"}
Let $D$ be an open disc in $\mathbb{R}^m$ and $k \ge 1$. For each $\tau > 0$ there is a $\kappa > 0$ with the following property. Let $u \colon D \to \mathbb{R}^k$ be Lipschitz with $\int_D |Du|^2 \le 1$ and
$$ \Big| \int_D \nabla u_i \cdot \nabla \zeta \, dz \Big| \le \kappa \sup |\nabla \zeta| \qquad \text{for all } \zeta \in C_c^1(D) , \ i \le k . $$ {#eq:vrfd-almost-weak}
Then there is a harmonic function $h \colon D \to \mathbb{R}^k$ with $\int_D |Dh|^2 \le 1$ and $\int_D |u - h|^2 \le \tau$.
:::

::: proof
Suppose that there is no $\kappa$ for some $\tau$. Then there are functions $u_j$ with @eq:vrfd-almost-weak for $\kappa = \frac1j$ that have no such $h$. Subtract a constant from $u_j$, so that its mean over $D$ is $0$; it is no loss, since we can add it to $h$ again. By @cor:esm-sobolev-poincare the functions are bounded in $W^{1,2}(D)$, and by @thm:esm-rellich-kondrachov a subsequence converges in $L^2(D)$ to a function $h$. For $\varphi \in C_c^\infty(D)$
$$ \int_D h_i \, \Delta \varphi \, dz = \lim_j \int_D u_{j,i} \, \Delta \varphi \, dz = - \lim_j \int_D \nabla u_{j,i} \cdot \nabla \varphi \, dz = 0 . $$
By @thm:plp-weyl we can change $h$ on a null set so that it is harmonic. For a matrix function $g \in C_c^\infty(D)$ we have $\int_D Dh : g = \lim_j \int_D Du_j : g \le (\int_D |g|^2)^{1/2}$, by partial integration on both sides of the limit. So $\int_D |Dh|^2 \le 1$. For large $j$ the function $h$ satisfies $\int_D |u_j - h|^2 \le \tau$, a contradiction.
:::

@fig:vrfd-harmonic compares a minimal graph with a harmonic function.

::: figure fig:vrfd-harmonic {fig=n20-vrfd-harmonic width=0.95}
(a) The function $u = \log \frac{\cos x_2}{\cos x_1}$, whose graph is a minimal surface, along a diameter of a disc of radius $1.3$. The dashed curve is the harmonic function with the same values on the circle. (b) The difference of the two functions, for three sizes of the disc. It falls much faster than the functions themselves.
:::

## The excess decays

::: theorem thm:vrfd-decay (Decay of the excess) {lean="none: Mathlib has no varifolds"}
Let $0 < \alpha < 1$. There are numbers $\theta \in (0, \frac{1}{16}]$, $\delta > 0$, $K \ge 1$ and $C$ that depend only on $n, m, \alpha$, with the following property. Let $V$ be an integral varifold in $B(x, r)$ with mean curvature bounded by $\Lambda$, let $x$ be in the support of $\lVert V \rVert$, and let $\Lambda r \le \delta$, $\lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m$ and $E(x, r, T) \le \delta$. Put
$$ \Phi(x, r, T) = E(x, r, T) + K (\Lambda r)^2 . $$ {#eq:vrfd-phi}
Then there is a $T' \in \mathbf{G}(n, m)$ with
$$ \Phi(x, \theta r, T') \le \theta^{2\alpha} \, \Phi(x, r, T) , \qquad |P_{T'} - P_T| \le C \, \Phi(x, r, T)^{1/2} . $$ {#eq:vrfd-decay}
:::

If $E(x, r, T) \ge K (\Lambda r)^2$, then $E(x, \theta r, T') \le 2 \theta^{2\alpha} E(x, r, T)$. If the excess is smaller than this, it can grow, but it stays below $2 K (\Lambda r)^2$, a number that itself falls with $r^2$. For a stationary varifold the excess falls by the factor $\theta^{2\alpha}$ in each step.

::: proof
Let $x = 0$ and $r = 1$. Write $E$ and $\Phi$ for the numbers at $r = 1$. If $\Phi = 0$, take $T' = T$. So let $\Phi > 0$. The constants $C, C_1, C_2$ in this proof depend only on $n$ and $m$. We fix $\theta$ first, then a number $\tau$, then $K$, then $h$, and at last $\delta$.

*The harmonic function.* Take $f$ from @lem:vrfd-lipschitz-approximation with $L = 1$ and $h$. By @eq:vrfd-energy there is a $C_1 \ge 1$ with $\int_D |Df|^2 \le a^2$ for $a = (C_1 \Phi)^{1/2}$. The function $u = \frac fa$ satisfies $\int_D |Du|^2 \le 1$. By @lem:vrfd-nearly-harmonic it satisfies @eq:vrfd-almost-weak with
$$ \kappa = \frac{C (E + \Lambda)}{a} \le C (E^{1/2} + K^{-1/2}) , $$
since $a^2 \ge E$ and $a^2 \ge K \Lambda^2$. For large $K$ and small $\delta$ this is as small as @lem:vrfd-harmonic-approximation needs for the given $\tau \le 1$. So there is a harmonic $H \colon D \to T^\perp$ with $\int_D |DH|^2 \le 1$ and $\int_D |u - H|^2 \le \tau$.

*Its tangent plane.* Let $l(z) = H(0) + DH(0) z$. The derivatives of $H$ are harmonic. By @thm:plp-mean-value and @prop:plp-gradient the first and second derivatives of $H$ are bounded by $C$ in the disc of radius $\frac18$. So $|H - l| \le C \theta^2$ for $|z| < 2\theta \le \frac18$, and
$$ \int_{\{ |z| < 2\theta \}} |f - a l|^2 \, dz \le 2 a^2 \tau + C a^2 \theta^{m + 4} . $$ {#eq:vrfd-affine-error}
Also $a |H(0)| \le C (h + a)$, since $|f| \le h$. Let $p = a H(0) \in T^\perp$ and $T' = \{ v + a DH(0) v : v \in T \}$. By @eq:vrfd-slope-tilt $|P_{T'} - P_T| \le \sqrt2 \, a |DH(0)| \le C a$. This is the second part of @eq:vrfd-decay.

*The height.* For $y \in B(0, 2\theta)$ let $v = P_T y$. The vector $v + a DH(0) v$ lies in $T'$, and it differs from $y - p$ by $P_{T^\perp} y - a l(v)$. So
$$ |P_{T'^\perp}(y - p)| \le |P_{T^\perp} y - a l(P_T y)| . $$ {#eq:vrfd-new-height}
For $y \in G$ the right side is $|f - al|$ at $P_T y$. For other $y \in M$ it is at most $C(h + a)$, and these points have at most the weight $C E \le C a^2$. The area element of the graph is bounded. With @eq:vrfd-affine-error we get
$$ \int_{B(0, 2\theta)} |P_{T'^\perp}(y - p)|^2 \, d\lVert V \rVert \le C a^2 \big( \tau + \theta^{m+4} + h^2 + a^2 \big) . $$ {#eq:vrfd-height-small}

*Back to the tilt.* By monotonicity $\lVert V \rVert(B(0, 2\theta)) \le C \theta^m$. Now @lem:vrfd-caccioppoli in the ball $B(0, 2\theta)$ with $z = p$ gives
$$ E(0, \theta, T') \le C \theta^{-m-2} a^2 \big( \tau + \theta^{m+4} + h^2 + a^2 \big) + C \Lambda^2 \theta^2 . $$
Let $\tau = \theta^{m+4}$, $h^2 \le \theta^{m+4}$ and $a^2 \le \theta^{m+4}$. The last bound holds for small $\delta$, since $a^2 \le C_1(\delta + K \delta^2)$. Then $E(0, \theta, T') \le C_2 \theta^2 (\Phi + \Lambda^2)$, and
$$ \Phi(0, \theta, T') \le C_2 \theta^2 \Phi + (C_2 + K) \theta^2 \Lambda^2 \le (2 C_2 + 1) \, \theta^2 \Phi , $$
because $K \ge 1$ and $K \Lambda^2 \le \Phi$. Since $\alpha < 1$, we can choose $\theta$ at the start so small that $(2 C_2 + 1) \theta^2 \le \theta^{2\alpha}$. The constant $C_2$ does not depend on $\theta$ or $K$.
:::

@fig:vrfd-decay shows the decay for three examples. A smooth surface has the rate $r^2$. Every exponent below $2$ is reached by @thm:vrfd-decay, and a rate better than $r^2$ is false for the saddle of @ex:vrfd-saddle. At a point where the varifold has a corner the excess does not fall at all.

::: figure fig:vrfd-decay {fig=n20-vrfd-decay width=0.8}
The excess in $B(0, r)$ against $r$, both on logarithmic scales, with the best plane for each $r$. A minimal graph has the slope $2$. The graph of $|x|^{3/2}$ has the slope $1$, and its curvature is not bounded. For three segments with angles of $120°$ the excess is constant.
:::

## The theorem

::: theorem thm:vrfd-allard (Allard) {lean="none: Mathlib has no varifolds"}
Let $0 < \alpha < 1$. There are $\delta > 0$ and $C$ that depend only on $n, m, \alpha$, with the following property. Let $V$ be an integral varifold in $B(x, r)$ with mean curvature bounded by $\Lambda$, and let $x$ be in the support $M$ of $\lVert V \rVert$. Suppose that for some $T \in \mathbf{G}(n, m)$
$$ \Lambda r \le \delta , \qquad \lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m , \qquad E(x, r, T) \le \delta . $$ {#eq:vrfd-allard-hypothesis}
Let $D = \{ z \in x + T : |z - x| < \frac r4 \}$ and $Z = \{ y : |P_T(y - x)| < \frac r4 , \, |P_{T^\perp}(y - x)| < \frac r4 \}$. Then there is a function $f \colon D \to T^\perp$ of class $C^{1, \alpha}$ with
$$ M \cap Z = \{ z + f(z) : z \in D \} , $$ {#eq:vrfd-allard-graph}
$V$ has the multiplicity $1$ in $Z$, and for all $z, z' \in D$
$$ |Df(z)| + r^\alpha \, \frac{|Df(z) - Df(z')|}{|z - z'|^\alpha} \le C \big( E(x, r, T) + (\Lambda r)^2 \big)^{1/2} . $$ {#eq:vrfd-allard-bound}
:::

This is **Allard's regularity theorem** for a bounded mean curvature. The theorem in [@allard1972] allows a mean curvature in $L^p$ for the weight, with $p > m$.

::: proof
Let $x = 0$, $r = 1$, $\mu = \lVert V \rVert$ and $\Phi_0 = E(0, 1, T) + \Lambda^2$. Let $\theta, \delta_1, K$ be the constants of @thm:vrfd-decay. The constants $C$ depend on $n, m, \alpha$.

*Step 1: decay at every point.* Let $y \in M \cap \overline{B}(0, \frac12)$ and $r_i = \frac18 \theta^i$. If $\delta$ is small, claim 3 of @lem:vrfd-flat gives $\mu(B(y, s)) \le (1 + \delta_1) \omega_m s^m$ for all $s \le \frac18$. So the hypothesis on the mass holds at $y$ for all $r_i$. Put $T_0 = T$. Then $E(y, \frac18, T) \le 8^m E(0, 1, T)$ and $\Phi(y, r_0, T_0) \le C \Phi_0$. For small $\delta$ this is at most $\delta_1$. So @thm:vrfd-decay gives planes $T_1, T_2, \dots$, one after the other, with
$$ \Phi(y, r_i, T_i) \le C \theta^{2 \alpha i} \Phi_0 , \qquad |P_{T_{i+1}} - P_{T_i}| \le C \theta^{\alpha i} \Phi_0^{1/2} . $$ {#eq:vrfd-iteration}
The first bound shows that the excess stays below $\delta_1$, so the iteration does not stop. The second one gives a geometric series. So the $T_i$ converge to a plane $T(y)$ with $|P_{T(y)} - P_{T_i}| \le C \theta^{\alpha i} \Phi_0^{1/2}$. A radius $s \le \frac18$ lies between $r_{i+1}$ and $r_i$ for some $i$. Hence
$$ E(y, s, T(y)) \le C s^{2\alpha} \Phi_0 \quad \text{for } 0 < s \le \tfrac18 , \qquad |P_{T(y)} - P_T| \le C \Phi_0^{1/2} . $$ {#eq:vrfd-all-scales}

*Step 2: a Lipschitz graph.* From @eq:vrfd-all-scales we get $E(y, s, T) \le C \Phi_0$ for all $y \in M \cap \overline{B}(0, \frac12)$ and $0 < s \le \frac18$. For small $\delta$ this is at most the number $\eta$ of @lem:vrfd-lipschitz-approximation for $L = 1$ and $h = \frac{1}{16}$. So the good set is all of $M \cap \overline{B}(0, \frac12)$. By claims 5 and 3 of that lemma $M \cap Z$ is the graph over $D$ of a function $f$ with $\operatorname{Lip}(f) \le 1$, and the multiplicity is $1$.

*Step 3: the tangent planes.* By @cor:hcov-lebesgue-points almost every $y \in M \cap Z$ is a Lebesgue point of the bounded function $y' \mapsto P_{T_{y'}M}$. The mean of $|P_{T_{y'}M} - P_{T(y)}|^2$ over $B(y, s)$ tends to $0$ by @eq:vrfd-all-scales. So $T_yM = T(y)$ for almost every $y \in M \cap Z$.

*Step 4: Hölder continuity.* Let $y, y' \in M \cap Z$ and $d = |y - y'| \le \frac{1}{16}$. Then $B(y, d) \subset B(y', 2d)$, and $\mu(B(y, d)) \ge c d^m$ with $c = c(m) > 0$ by @eq:vrfd-lower-mass. Integrate the inequality $|P_{T(y)} - P_{T(y')}|^2 \le 2 |P_S - P_{T(y)}|^2 + 2 |P_S - P_{T(y')}|^2$ over $B(y, d)$:
$$ |P_{T(y)} - P_{T(y')}|^2 \le C \big( E(y, d, T(y)) + 2^m E(y', 2d, T(y')) \big) \le C d^{2\alpha} \Phi_0 . $$ {#eq:vrfd-holder-planes}
For $d > \frac{1}{16}$ the same bound follows from the second part of @eq:vrfd-all-scales. For $y = z + f(z)$ the plane $T(y)$ is close to $T$, so it is the graph $\{ v + A(z) v : v \in T \}$ of a linear map $A(z)$. For planes near $T$ this map is a smooth function of the projection, and it is $0$ for $T$. We have $d \le 2 |z - z'|$. So
$$ |A(z)| \le C \Phi_0^{1/2} , \qquad |A(z) - A(z')| \le C |z - z'|^\alpha \Phi_0^{1/2} \qquad \text{for } z, z' \in D . $$

*Step 5: the derivative.* The function $f$ is Lipschitz, and by Step 3 $Df = A$ almost everywhere in $D$. The mollified functions $f_\varepsilon$ have the derivatives $A_\varepsilon$, and $A_\varepsilon \to A$ uniformly on compact subsets of $D$, since $A$ is continuous. So $f$ is of class $C^1$ with $Df = A$ at every point.
:::

The estimate at each point of $M$ near $x$, and not only at $x$, is what makes the proof work. The mass bound passes to these points by monotonicity and compactness, with a slightly larger constant.

If $V$ is stationary, then $f$ is a weak solution of the minimal surface system with a Hölder continuous gradient. The theory of linear elliptic equations then shows that $f$ is of class $C^\infty$. We do not need this.

::: pitfall pit:vrfd-hypotheses (Mass, multiplicity and curvature are needed)
*Mass.* Two planes with a small distance have the excess $0$ and are no graph over one plane. Two planes through $0$ with a small angle have a small excess, and $0$ is a singular point. In both cases the mass is about $2 \omega_m r^m$.

*Whole multiplicity.* Let $V$ be the two planes with the multiplicity $\frac12$. The mass is about $\omega_m r^m$ now, $V$ is stationary, and the conclusion fails. The proof uses the density at least $1$ on the support, in @eq:vrfd-lower-mass.

*Mean curvature.* A plane with many small spheres of radius $\rho$ placed on it has mass and excess close to those of the plane if the spheres have a small total area. The bound $\Lambda r \le \delta$ excludes them, since a sphere has $|\vec H| = \frac m\rho$.
:::

The condition on the excess can be left out. If the mass is at most $(1 + \delta) \omega_m r^m$, then a plane with small excess exists. We state this form.

::: theorem thm:vrfd-allard-mass (Allard, only with the mass) {lean="none: Mathlib has no varifolds"}
Let $0 < \alpha < 1$. There is a $\delta > 0$ that depends only on $n, m, \alpha$ such that the following holds. Let $V$ be an integral varifold in $B(x, r)$ with mean curvature bounded by $\Lambda$, with $x$ in its support, $\Lambda r \le \delta$ and $\lVert V \rVert(B(x, r)) \le (1 + \delta) \, \omega_m r^m$. Then the support of $\lVert V \rVert$ in $B(x, \frac r2)$ is a part of the graph of a function of class $C^{1,\alpha}$ over an $m$-dimensional plane.
:::

Proofs are in [@allard1972] and, with other methods, in [@dephilippisgasparettoschulze2024]. The lecture notes [@delellis2018] prove a form with bounded mean curvature and small excess. One way from this form to ours uses @thm:vrfd-integral-compactness. A sequence of counterexamples has a stationary integral limit whose quotient is constant $1$, and one shows that this limit is a plane.

::: check chk:vrfd-allard
1. In the proof of @thm:vrfd-decay, why does the plane have to change from $T$ to $T'$?
2. Which step of the proof of @thm:vrfd-allard fails for $\alpha = 1$?
3. A stationary integral varifold in $B(0, 1)$ has the density $1$ at $0$. Does it follow that $0$ has a neighborhood in which $V$ is a graph of class $C^1$?
:::
