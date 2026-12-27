---
title: The theorem
---

::: theorem thm:unfm-uniformization (Uniformization theorem) {lean="none: Mathlib has no uniformization theorem and does not make the Riemann sphere a complex manifold"}
Each simply connected Riemann surface $X$ is biholomorphic to exactly one of $\mathbb{P}^1$, $\mathbb{C}$ and $\mathbb{D}$. It is biholomorphic to $\mathbb{P}^1$ if and only if it is compact, and to $\mathbb{D}$ if and only if it has a Green's function.
:::

We call @thm:unfm-uniformization the **uniformization theorem**. The proof fills the rest of this section. By @thm:unfm-green there are two cases: $X$ has Green's functions, or $X$ has small cutoffs.

## Surfaces with a Green's function

Let $X$ be simply connected with Green's functions $G_p$, for all $p \in X$. The proof of this case takes Steps 1 to 3.

*Step 1: A map from the potential.* We look for a holomorphic function $f_p \colon X \to \mathbb{D}$ with
$$ |f_p| = e^{- G_p} \ \text{ on } X \setminus \{ p \} , \qquad f_p(p) = 0 . $$ {#eq:unfm-green-map}
The natural formula is $e^{- (G_p + i G_p^*)}$ with a conjugate harmonic function $G_p^*$. But $X \setminus \{ p \}$ is not simply connected, and $G_p^*$ exists only up to multiples of $2 \pi$. So we solve the problem in small discs and then join the solutions.

Let $U \subset X$ be a coordinate disc. If $p \notin U$, then $G_p$ has a conjugate $G_p^*$ on $U$ (@thm:harm-conjugate-exists), and $F = e^{- (G_p + i G_p^*)}$ is holomorphic on $U$ with $|F| = e^{- G_p}$. If $p$ is the centre of $U$ in the chart $z$, then $k = G_p + \log |z|$ is harmonic on $U$ with a conjugate $k^*$, and $F = z \, e^{- (k + i k^*)}$ has the modulus $|z| e^{-k} = e^{- G_p}$ and a simple zero at $p$. Two solutions $F_1$ and $F_2$ on a connected open set have a quotient of modulus $1$, which is constant by the open mapping theorem. So all solutions on $U$ are the functions $c F$ with $|c| = 1$.

Let $E$ be the set of all pairs $(x, [F])$, where $x \in X$ and $[F]$ is the germ at $x$ of a solution $F$ near $x$. For a solution $F$ on an open set $V$, the set of the pairs $(x, [F])$ with $x \in V$ is taken as an open set of $E$. Over a coordinate disc $U$ as above, $E$ is the disjoint union of the sheets given by the functions $c F$ with $|c| = 1$. So $E \to X$ is a covering map (@def:covr-covering). Since $X$ is simply connected, the identity $X \to X$ has a lift $X \to E$ (@cor:covr-simply-connected-lift). The lift chooses at each $x$ a germ, and near each point these germs belong to one solution. Let $f_p(x)$ be the value of the germ at $x$. Then $f_p$ is holomorphic and satisfies @eq:unfm-green-map. Since $G_p > 0$, its values are in $\mathbb{D}$. Its only zero is $p$, and this zero is simple.

@fig:unfm-green-map shows the map for a plane region.

::: figure fig:unfm-green-map {fig=g6-unfm-green-map width=0.95}
The map $f_p = e^{- (G_p + i G_p^*)}$. (a) A simply connected region with the pole $p = 0$. The solid closed curves are level curves of $G_p$, the dashed curves are level curves of $G_p^*$. (b) Their images in $\mathbb{D}$ are circles round $0$ and radii.
:::

*Step 2: The map is injective.* Let $q \neq p$ and $a = f_p(q)$. Then $a \neq 0$. Put
$$ \varphi(w) = \frac{w - a}{1 - \bar{a} w} , \qquad F = \varphi \circ f_p \colon X \to \mathbb{D} , \qquad h = - \log |F| . $$
Let $Z$ be the set of zeros of $F$. It contains $q$, its points are isolated, and $h$ is positive and harmonic on $X \setminus Z$. We must show that $Z = \{ q \}$. We do not know this yet, nor that the zero at $q$ is simple.

First we show $G_q \leq h$. Let $v \in \mathcal{F}_q$, in the notation of @thm:unfm-green, and $\varepsilon > 0$. If $F$ has a zero of order $m \geq 1$ at $q$ and $z$ is a chart with $z(q) = 0$, then $h = - m \log |z| + O(1)$, and $v \leq - \log |z| + O(1)$ near $q$. So $v - (1 + \varepsilon) h \to - \infty$ at $q$. At the other points of $Z$ the function $v$ is continuous and $h \to \infty$. Outside a compact set $v = 0$ and $h > 0$. So by the comparison principle on $\Omega \setminus Z$, for a large set $\Omega$ of an exhaustion, $v \leq (1 + \varepsilon) h$. Let $\varepsilon \to 0$ and take the supremum over $v$. This gives $G_q \leq h$ on $X \setminus Z$.

At $p$ we have $F(p) = \varphi(0) = - a$. So $p \notin Z$, and
$$ G_q(p) \leq h(p) = - \log |a| = - \log |f_p(q)| = G_p(q) . $$ {#eq:unfm-green-symmetry}
Here $p$ and $q$ were any two points. Exchange them: $G_p(q) \leq G_q(p)$. So there is equality in @eq:unfm-green-symmetry. The function $h - G_q \geq 0$ is harmonic on the connected set $X \setminus Z$ and has the value $0$ at $p$. By @prop:unfm-maximum it is $0$, so $h = G_q$ on $X \setminus Z$. But $h$ tends to $\infty$ at each point of $Z$, and $G_q$ is finite and continuous on $X \setminus \{ q \}$. So $Z = \{ q \}$.

That is, $f_p(x) = f_p(q)$ only for $x = q$. This holds for each $q \neq p$, and $f_p(x) = 0$ only for $x = p$. So $f_p$ is injective.

*Step 3: The image.* The map $f_p$ is open (@thm:rsurf-open-mapping) and injective. By @thm:rsurf-local-normal-form its inverse is holomorphic, so $X$ is biholomorphic to the region $f_p(X) \subseteq \mathbb{D}$. This region is simply connected and not $\mathbb{C}$. By @thm:rmt-riemann-mapping it is biholomorphic to $\mathbb{D}$.

## Surfaces without a Green's function

Now the dipole takes the place of the point charge.

::: proposition prop:unfm-dipole (The dipole function) {lean="none: the proof uses the method of Perron and differentials with given singularities, which Mathlib does not have"}
Let $X$ be a simply connected Riemann surface, $p \in X$, and $z$ a chart with $z(p) = 0$.

1. There is a meromorphic function $f_p$ on $X$ whose only pole is $p$, such that $f_p - \frac{1}{z}$ is holomorphic near $p$ and $df_p$ has finite norm outside each neighbourhood of $p$.
2. If $X$ has small cutoffs, then $f_p$ is bounded outside each neighbourhood of $p$.
:::

::: proof
1. By @thm:hodg-singularities with $n = 1$ there is a holomorphic differential $\sigma$ on $X \setminus \{ p \}$ such that $\sigma - d(\frac{1}{z})$ is holomorphic near $p$. It is $\sigma = \frac{1}{2} (\tau + i \star \tau)$, where $\tau$ has finite norm outside each neighbourhood of $p$, and $\star$ keeps the norm. So $\sigma$ also has finite norm there. Let $\chi$ be a smooth function with compact support in the chart and $\chi = 1$ near $p$. Then $\sigma - d(\frac{\chi}{z})$ extends to a smooth closed form on $X$. Since $X$ is simply connected, this form is $dS$ for a smooth function $S$ (@thm:sdf-period-map). Let $f_p = S + \frac{\chi}{z}$. Then $df_p = \sigma$, so $f_p$ is holomorphic off $p$. Near $p$ the function $f_p - \frac{1}{z} = S$ has the holomorphic differential $dS$, so it is holomorphic.
2. Let $D = \{ |z| \leq r \}$ be a closed coordinate disc, and let $u$ be one of $\pm \operatorname{Re} f_p$, $\pm \operatorname{Im} f_p$. Let $M$ be the maximum of $u$ on $\partial D$ and $\delta > 0$. We show that $u \leq M + \delta$ on $X \setminus D$. Take a bounded smooth function $\gamma \colon \mathbb{R} \to \mathbb{R}$ with $\gamma(t) = 0$ for $t \leq M + \delta$ and $\gamma'(t) > 0$ for $t > M + \delta$. Let $K$ be compact, let $\varepsilon > 0$, and let $\chi$ be a small cutoff: it has compact support and values in $[0, 1]$, it is $1$ on $K \cup D$, and $\| d\chi \| < \varepsilon$. Near $\partial D$ we have $\gamma(u) = 0$. So the form $\chi \, \gamma(u) \star du$ on $X \setminus D$, continued by $0$, is smooth on $X$ with compact support. By Stokes's theorem and $d \star du = 0$,
$$ \int_{X \setminus D} \chi \, \gamma'(u) \, du \wedge \star du = - \int_{X \setminus D} \gamma(u) \, d\chi \wedge \star du \leq \varepsilon \, \sup \gamma \cdot \| du \|_{X \setminus D} . $$ {#eq:unfm-dipole-bound}
By part 1 the last norm is finite. Let $\varepsilon \to 0$. The integral of $\gamma'(u) \, du \wedge \star du$ over $K \setminus D$ is $0$, for each compact $K$. So $du = 0$ on the open set $\{ u > M + \delta \} \setminus D$. If this set were not empty, $f_p$ would be constant near one of its points, and constant by @prop:rsurf-identity. But $f_p$ has a pole. So $u \leq M + \delta$ on $X \setminus D$ for each $\delta > 0$. The four choices of $u$ give the claim.
:::

A bounded energy and small cutoffs replace the boundary at which $f_p$ could be large. Let $X$ now be simply connected with small cutoffs. Steps 4 and 5 treat this case, and Step 6 ends the proof of the theorem.

*Step 4: The dipole function is injective.* Let $p \neq q$ be points of $X$, and take functions $f_p$ and $f_q$ as in @prop:unfm-dipole. Put $a = f_p(q)$ and $b = f_q(p)$, and
$$ P = (f_p - a)(f_q - b) . $$ {#eq:unfm-dipole-product}
At $p$ the first factor has a simple pole and the second a zero. At $q$ it is the other way round. So $P$ is holomorphic on $X$. Outside a neighbourhood of $\{ p, q \}$ both factors are bounded, and on a compact neighbourhood of $\{ p, q \}$ the continuous function $P$ is bounded. So $P$ is a bounded holomorphic function, and it is a constant $C$ by @lem:unfm-liouville. Neither factor is identically $0$, so $C \neq 0$. For $x \neq p, q$ the number $f_q(x) - b$ is finite, so $f_p(x) - a$ is not $0$. Also $f_p(p) = \infty$. So $f_p$ takes the value $f_p(q)$ only at $q$. This holds for each $q \neq p$, so $f_p \colon X \to \mathbb{P}^1$ is injective.

*Step 5: The image.* As in Step 3, $X$ is biholomorphic to the open connected set $U = f_p(X) \subseteq \mathbb{P}^1$, which is simply connected. Suppose that $\mathbb{P}^1 \setminus U$ has at least two points. An automorphism of $\mathbb{P}^1$ moves one of them to $\infty$, and then $U$ is a simply connected region in $\mathbb{C}$ and not $\mathbb{C}$. By @thm:rmt-riemann-mapping there is a biholomorphic map $U \to \mathbb{D}$. This gives a bounded holomorphic function on $X$ that is not constant, against @lem:unfm-liouville. So $\mathbb{P}^1 \setminus U$ has at most one point. If it is empty, $X \cong \mathbb{P}^1$. If it has one point, move it to $\infty$, and $X \cong \mathbb{C}$.

*Step 6: Exactly one model.* By @prop:unfm-models no two models are biholomorphic, and only $\mathbb{P}^1$ is compact. The disc has a Green's function by @prop:unfm-green-disc, and $\mathbb{P}^1$ and $\mathbb{C}$ have none by @prop:unfm-compact-no-green. This proves @thm:unfm-uniformization.

::: example ex:unfm-dipole-plane (The dipoles of the plane)
On $\mathbb{C}$ let $f_p(x) = \frac{1}{x - p}$. Then $a = \frac{1}{q - p}$ and $b = \frac{1}{p - q}$, and
$$ f_p(x) - a = \frac{q - x}{(x - p)(q - p)} , \qquad f_q(x) - b = \frac{p - x}{(x - q)(p - q)} , \qquad P = - \frac{1}{(p - q)^2} . $$
So @eq:unfm-dipole-product is constant, as Step 4 says.
:::

The proof uses that $X$ is simply connected in Step 1 and in @prop:unfm-dipole, to join local solutions. A torus has small cutoffs, but no function with one simple pole. There $\sigma$ has periods that are not $0$. For a compact $X$ the theorem says that a surface homeomorphic to the sphere is biholomorphic to $\mathbb{P}^1$. The Riemann-Roch theorem gives a second proof of this case (@thm:rroc-genus-zero).

::: check chk:unfm-theorem
1. Why does the proof of Step 2 not assume that $F$ has a simple zero at $q$?
2. Let $X \subset \mathbb{C}$ be simply connected, and let $f \colon X \to \mathbb{D}$ be a Riemann map with $f(p) = 0$. What is $G_p$?
3. On the torus $\mathbb{C}/\Lambda$, which step of the proof for surfaces with small cutoffs fails first?
:::
