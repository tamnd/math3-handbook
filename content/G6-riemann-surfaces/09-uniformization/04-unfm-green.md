---
title: Green's function
---

This section decides on which surfaces the potential of a point charge exists. The answer depends on the surface at infinity, and not on the position of the charge. When there is no such potential, bounded holomorphic functions are constant.

## Green's function and the disc

Let $X$ be a Riemann surface, $p \in X$, and $z$ a chart with $z(p) = 0$. A harmonic function $h$ on $X \setminus \{ p \}$ has a *logarithmic pole* at $p$ if $h + \log |z|$ extends to a harmonic function near $p$. For another chart $z'$ with $z'(p) = 0$ the quotient $z'/z$ is holomorphic and not $0$ near $p$, so $\log |z'| - \log |z|$ is harmonic there. The property does not depend on the chart.

::: definition def:unfm-green (Green's function)
The **Green's function of a Riemann surface** $X$ with the pole $p$ is the least positive harmonic function $G_p$ on $X \setminus \{ p \}$ with a logarithmic pole at $p$. That is, $G_p > 0$, and $G_p \leq h$ for each positive harmonic function $h$ on $X \setminus \{ p \}$ with a logarithmic pole at $p$.
:::

::: lean def:unfm-green
:::

There is at most one such function, and there may be none. By definition a biholomorphic map $F \colon X \to Y$ carries one Green's function to the other, $G_{F(p)} \circ F = G_p$.

::: proposition prop:unfm-green-disc (Green's function of the disc) {lean="none: Mathlib has no Green function of a domain or of a Riemann surface"}
Let $a \in \mathbb{D}$. The Green's function of $\mathbb{D}$ with the pole $a$ is
$$ G_a(z) = - \log \left| \frac{z - a}{1 - \bar{a} z} \right| . $$ {#eq:unfm-green-disc}
:::

::: proof
The map $\varphi(z) = \frac{z - a}{1 - \bar{a} z}$ is an automorphism of $\mathbb{D}$ with $\varphi(a) = 0$ (@thm:conf-disc-automorphisms). So $G_a$ is positive and harmonic off $a$, with a logarithmic pole at $a$. Let $h$ be another such function and $\varepsilon > 0$. The function $G_a - (1 + \varepsilon) h$ tends to $- \infty$ at $a$. Since $G_a(z) \to 0$ as $|z| \to 1$ and $h > 0$, its $\limsup$ at each point of the unit circle is at most $0$. By the comparison principle on $\mathbb{D} \setminus \{ a \} \subset \mathbb{C}$, $G_a \leq (1 + \varepsilon) h$. Let $\varepsilon \to 0$.
:::

@fig:unfm-green-disc shows level curves for the disc and for an annulus. On the annulus there is no simple formula, but the theorem of this section shows that the function exists.

::: figure fig:unfm-green-disc {fig=g6-unfm-green-disc width=0.95}
Level curves of Green's functions, for the values $0.1$, $0.25$, $0.5$, $1$ and $2$. (a) The unit disc with the pole $0$. The curves are circles. (b) The annulus $\frac{1}{4} < |z| < 1$ with the pole $0.6$. Each of these curves goes round the pole and not round the hole.
:::

## Small cutoffs

To see whether $G_p$ exists, we try to switch a function off at a low cost. For a smooth real function $\chi$ with compact support, $\| d\chi \|^2 = \int_X d\chi \wedge \star d\chi$ is its Dirichlet integral (@def:sdf-inner-product). We say that $X$ *has small cutoffs* if for each compact set $K \subset X$ and each $\varepsilon > 0$ there is a smooth $\chi \colon X \to [0, 1]$ with compact support, $\chi = 1$ on $K$ and $\| d\chi \| < \varepsilon$. A compact surface has small cutoffs, since $\chi = 1$ is allowed.

Fix a smooth increasing function $\beta \colon \mathbb{R} \to [0, 1]$ with $\beta(t) = 0$ for $t \leq \frac{1}{8}$ and $\beta(t) = 1$ for $t \geq \frac{1}{2}$ (@lem:pou-step), and let $c$ be the maximum of $\beta'$.

::: proposition prop:unfm-compact-no-green (Compact surfaces with finitely many points removed) {lean="none: the proof needs cutoff functions with small Dirichlet energy around each removed point, and Mathlib has no Dirichlet energy on a surface"}
Let $Y$ be a compact Riemann surface and $E \subset Y$ a finite set, possibly empty. Then $Y \setminus E$ has small cutoffs.
:::

::: proof
Choose charts $z_e$ centred at the points $e \in E$, with images that contain the closed unit disc, such that the sets $\{ |z_e| \leq 1 \}$ are disjoint. For $0 < \delta < 1$ let
$$ \chi_\delta = 1 - \beta \Big( \frac{\log |z_e|}{\log \delta} \Big) \ \text{ for } 0 < |z_e| \leq 1 , \qquad \chi_\delta = 1 \ \text{ elsewhere} . $$ {#eq:unfm-log-cutoff}
It is $1$ for $|z_e| \geq \delta^{1/8}$ and $0$ for $|z_e| \leq \delta^{1/2}$. So it is smooth, its support is compact, and it is $1$ on a given compact subset of $Y \setminus E$ if $\delta$ is small. With polar coordinates,
$$ \| d\chi_\delta \|^2 \leq \sum_{e \in E} \int_{\delta}^{1} \frac{c^2}{(\log \delta)^2} \cdot \frac{1}{\rho^2} \, 2 \pi \rho \, d\rho = \frac{2 \pi c^2 \, |E|}{|\log \delta|} , $$
which tends to $0$ as $\delta \to 0$.
:::

So $\mathbb{P}^1$, $\mathbb{C}$, $\mathbb{C} \setminus \{ 0, 1 \}$ and each torus have small cutoffs.

::: lemma lem:unfm-liouville (Bounded functions are constant) {lean="none: the proof integrates by parts with cutoff functions on the surface, and Mathlib has no integration by parts on a manifold"}
Let $X$ have small cutoffs. Let $S$ be a bounded smooth real function on $X$ with $\Delta S \geq 0$ in each chart. Then $S$ is constant. In particular, each bounded holomorphic function on $X$ is constant.
:::

::: proof
In a chart $d \star dS = \Delta S \, dx \wedge dy$. Let $|S| \leq M$, and let $\chi$ be a smooth function with compact support and values in $[0, 1]$. The form $\chi^2 (S + M) \star dS$ has compact support, so by Stokes's theorem (@thm:stk-stokes)
$$ 0 = \int_X \chi^2 \, dS \wedge \star dS + \int_X 2 \chi (S + M) \, d\chi \wedge \star dS + \int_X \chi^2 (S + M) \, d \star dS . $$
The last integral is not negative. So by the Cauchy-Schwarz inequality
$$ \| \chi \, dS \|^2 \leq 4 M \, \| d\chi \| \, \| \chi \, dS \| , \qquad \text{that is} \quad \| \chi \, dS \| \leq 4 M \| d\chi \| . $$
Let $K$ be compact. With $\chi = 1$ on $K$ and $\| d\chi \| < \varepsilon$ we get $\int_K dS \wedge \star dS \leq (4 M \varepsilon)^2$ for each $\varepsilon > 0$. So $dS = 0$ on each $K$. For a holomorphic function apply this to its real and imaginary parts, which are harmonic.
:::

## The theorem

::: theorem thm:unfm-green (Existence of Green's function) {lean="none: the proof uses the method of Perron, the potentials of discs and the lemma that bounded harmonic functions are constant, which Mathlib does not have"}
Let $X$ be a Riemann surface and $p \in X$. Then $X$ has a Green's function with the pole $p$ if and only if $X$ does not have small cutoffs. So if Green's function exists for one pole, it exists for each pole. Let $\mathcal{F}_p$ be the set of all subharmonic functions $v \geq 0$ on $X \setminus \{ p \}$ that are $0$ outside a compact subset of $X$ and for which $v + \log |z|$ is bounded above near $p$. It is a Perron family, and if $G_p$ exists, it is the envelope of $\mathcal{F}_p$.
:::

The second condition on $v$ keeps the family away from the boundary, and the third limits the charge at $p$.

::: proof
*Small cutoffs exclude Green's function.* Suppose that $X$ has small cutoffs, and let $h$ be a positive harmonic function on $X \setminus \{ p \}$ with a logarithmic pole at $p$. Then $S = e^{- 2h}$, with $S(p) = 0$, is a smooth function on $X$, since near $p$ it is $|z|^2 e^{-2k}$ with a harmonic function $k$. Also $0 \leq S \leq 1$. From $dS = - 2 e^{-2h} \, dh$ and $d \star dh = 0$ we get
$$ d \star dS = 4 e^{- 2h} \, dh \wedge \star dh $$
off $p$. So $\Delta S \geq 0$, also at $p$ by continuity. By @lem:unfm-liouville, $S = S(p) = 0$, which is impossible.

*The setting for the converse.* Suppose that $X$ does not have small cutoffs. Then $X$ is not compact. Let the image of the chart $z$ contain $\{ |z| \leq R \}$. Fix $r < r' < R$, let $D = \{ |z| \leq r \}$, and take an exhaustion $(\Omega_n)$ and $\omega = \lim \omega_{\Omega_n}$ as in @eq:unfm-omega.

*Claim: $\omega < 1$ on $X \setminus D$.* The set $X \setminus D$ is connected, as in the proof of @lem:unfm-potential. So by @prop:unfm-maximum the claim holds unless $\omega = 1$ everywhere. Suppose that $\omega = 1$. We construct small cutoffs. Choose $r < r_1 < r_2 < R$, a compact set $K$, and $0 < \varepsilon < \frac{1}{2}$. The convergence is uniform on compact subsets of $X \setminus \operatorname{int} D$. So there is an $\Omega = \Omega_n$ that contains $K$, such that $w = \omega_\Omega$ satisfies $w \geq 1 - \varepsilon$ on $K \setminus D$ and for $r \leq |z| \leq r_2$. Put
$$ \chi = 1 \text{ on } D , \qquad \chi = \beta(w) \text{ on } \Omega \setminus D , \qquad \chi = 0 \text{ on } X \setminus \Omega . $$
Then $\chi = 1$ on $K$ and for $|z| \leq r_2$, and $\chi = 0$ near $\partial \Omega$, where $w$ tends to $0$. So $\chi$ is smooth with compact support.

Let $\varphi \colon X \to [0, 1]$ be smooth, $0$ for $|z| \leq r_1$ and $1$ outside $\{ |z| < r_2 \}$, and let $\mathrm{B}(t) = \int_0^t \beta'(s)^2 \, ds$. Then $\mathrm{B}(t) = 0$ for $t \leq \frac{1}{8}$, and $\mathrm{B}(t) = \mathrm{B}(1) \leq c^2$ for $t \geq \frac{1}{2}$. Where $\varphi \neq 1$ on $\Omega \setminus D$ we have $\beta'(w) = 0$. The form $\varphi \, \mathrm{B}(w) \star dw$ has compact support in $\Omega \setminus D$, and $d \star dw = 0$. By Stokes's theorem
$$ \| d\chi \|^2 = \int \varphi \, \beta'(w)^2 \, dw \wedge \star dw = - \int \mathrm{B}(w) \, d\varphi \wedge \star dw = - \mathrm{B}(1) \int d\varphi \wedge \star dw , $$
since $w \geq \frac{1}{2}$ on the support of $d\varphi$. Now $d\varphi \wedge \star dw = d(w - 1) \wedge \star d\varphi$, and by Stokes's theorem again
$$ \| d\chi \|^2 = \mathrm{B}(1) \int (w - 1) \, d \star d\varphi \leq c^2 \varepsilon \int_{r_1 \leq |z| \leq r_2} |\Delta \varphi| \, dx \, dy . $$ {#eq:unfm-cutoff-energy}
The choice of $\varphi$ depends only on $r_1$ and $r_2$, and not on $K$ and $\varepsilon$. So $\| d\chi \|$ is as small as we like, and $X$ has small cutoffs, a contradiction.

*A bound for the family.* Let $q$ be the maximum of $\omega$ on the circle $|z| = r'$. By the claim $q < 1$. Let $v \in \mathcal{F}_p$, let $M$ be its maximum on the circle $|z| = r$, and let $\Omega = \Omega_n$ contain a compact set outside which $v = 0$. By the comparison principle on $\Omega \setminus D$, $v \leq M \omega_\Omega \leq M \omega$ there. So $v \leq M q$ for $|z| = r'$. For each $\eta > 0$ the function $v + \log |z| + \eta \log(|z|/r')$ is subharmonic for $0 < |z| < r'$. It tends to $- \infty$ at $p$, and it is at most $M q + \log r'$ for $|z| = r'$. By the comparison principle, with $\eta \to 0$,
$$ v + \log |z| \leq M q + \log r' \qquad (0 < |z| \leq r') . $$ {#eq:unfm-green-bound}
At a point with $|z| = r$ and $v = M$ this gives $M + \log r \leq M q + \log r'$, so
$$ M \leq M_0 = \frac{\log(r'/r)}{1 - q} . $$

*The envelope.* The set $\mathcal{F}_p$ is a Perron family on the connected set $X \setminus \{ p \}$. By the last bound its envelope $G$ is finite on $|z| = r$, so it is harmonic by @thm:unfm-perron. The function $\max(0, \log(R/|z|))$, continued by $0$, is in $\mathcal{F}_p$. With @eq:unfm-green-bound we get $\log R \leq G + \log |z| \leq M_0 q + \log r'$ near $p$. So $k = G + \log |z|$ is bounded and harmonic for $0 < |z| < r$. Let $k_1$ be the harmonic function on $|z| < r$ with the same values on the circle. For $\eta > 0$ the comparison principle gives $|k - k_1| \leq - \eta \log(|z|/r)$, so $k = k_1$, and $G$ has a logarithmic pole at $p$. We have $G \geq 0$, and $G$ is not constant, so $G > 0$ by @prop:unfm-maximum.

*The least function.* Let $h$ be a positive harmonic function on $X \setminus \{ p \}$ with a logarithmic pole at $p$, let $v \in \mathcal{F}_p$ and $\eta > 0$. The function $v - (1 + \eta) h$ tends to $- \infty$ at $p$, and it is negative outside a compact set. By the comparison principle on $\Omega_n \setminus \{ p \}$ for a large $n$, it is at most $0$. With $\eta \to 0$ we get $v \leq h$. So $G \leq h$, and $G = G_p$.
:::

By @prop:unfm-compact-no-green a compact surface has no Green's function, and $\mathbb{C}$ and $\mathbb{C} \setminus \{ 0, 1 \}$ have none either. Many books call $X$ hyperbolic when it has a Green's function, and parabolic when it is not compact and has none. We do not use these words here. In this volume *hyperbolic* means that $X$ is covered by the disc, and Section 9.6 shows that $\mathbb{C} \setminus \{ 0, 1 \}$ is hyperbolic in this sense.

::: check chk:unfm-green
1. Find Green's function of $H$ with the pole $i$.
2. Show from @eq:unfm-green-disc that $G_a(b) = G_b(a)$.
3. Let $X \subset \mathbb{C}$ be a bounded region. Show that $X$ has a Green's function, without computing it.
:::
