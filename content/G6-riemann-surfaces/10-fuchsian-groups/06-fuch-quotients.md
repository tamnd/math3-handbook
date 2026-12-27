---
title: Quotients and modular curves
---

We now make $H/\Gamma$ a Riemann surface, also at the elliptic points. For subgroups of the modular group we add the cusps and get a compact surface. Then we can count its genus.

## Charts

Let $\Gamma \subset \operatorname{PSL}(2, \mathbb{Z})$ be a subgroup of finite index. The parabolic elements of $\operatorname{PSL}(2, \mathbb{Z})$ fix points of $\mathbb{P}^1(\mathbb{Q}) = \mathbb{Q} \cup \{ \infty \}$, by the quadratic equation in the proof of @prop:fuch-trace-types. Each such point is $\sigma \infty$ with $\sigma \in \operatorname{PSL}(2, \mathbb{Z})$, since $\frac{a}{c}$ in lowest terms is the image of $\infty$ under a matrix with the first column $(a, c)$. Some power of $\sigma T \sigma^{-1}$ lies in $\Gamma$. So $\mathbb{P}^1(\mathbb{Q})$ is the set of cusps of $\Gamma$. The least $h \geq 1$ with $\sigma T^h \sigma^{-1} \in \Gamma$ is the *width* of the cusp $\sigma \infty$. Let $X(\Gamma) = (H \cup \mathbb{P}^1(\mathbb{Q}))/\Gamma$. With $U_A = \{ \operatorname{Im} z > A \}$ the sets $\sigma(U_A) \cup \{ \sigma \infty \}$, $A \geq 1$, are the basic neighbourhoods of $\sigma \infty$ in $H \cup \mathbb{P}^1(\mathbb{Q})$, and $X(\Gamma)$ has the quotient topology.

::: theorem thm:fuch-quotient (Quotients of the half-plane) {lean="none: Mathlib has no complex structure on a quotient of the upper half-plane at the elliptic points and at the cusps"}
1. Let $\Gamma$ be a Fuchsian group. Then $H/\Gamma$ is a Riemann surface and $q \colon H \to H/\Gamma$ is holomorphic. If $|\Gamma_p| = m$ and $w$ is a disc coordinate with $w(p) = 0$, then $w^m$ is a chart at $q(p)$, and $q$ has the ramification index $m$ at $p$.
2. Let $\Gamma$ have finite index in $\operatorname{PSL}(2, \mathbb{Z})$. Then $X(\Gamma)$ is a compact Riemann surface that contains $H/\Gamma$. At a cusp $\sigma \infty$ of width $h$ the function $e^{2 \pi i \sigma^{-1}(z)/h}$ is a chart.
:::

::: proof
1. The map $q$ is open (@prop:spq-orbit-open), so $H/\Gamma$ is connected with a countable base. It is Hausdorff, as we saw in the proof of @thm:fuch-poincare-polygon for every Fuchsian group. Take $U$ round $p$ from @thm:fuch-discrete. Two points of $U$ are in one orbit exactly when a rotation $w \mapsto \zeta w$ with $\zeta^m = 1$ moves one to the other, that is, when $w^m$ is the same. So $w^m$ is a homeomorphism from $q(U)$ onto a disc. Away from the centres a change of charts is locally a composition of holomorphic maps: a branch of an $m$th root, an element of $\Gamma$, and a power. At a centre it is continuous, so it is holomorphic by @thm:laur-riemann-removable.

2. *Cusps.* Let $M \in \operatorname{PSL}(2, \mathbb{Z})$ have $c \neq 0$. By @eq:fuch-imaginary-part
$$ \operatorname{Im}(Mz) \leq \frac{\operatorname{Im} z}{c^2 (\operatorname{Im} z)^2} \leq \frac{1}{\operatorname{Im} z} . $$ {#eq:fuch-horoball}
So $M U_1 \cap U_1 = \varnothing$ unless $M \infty = \infty$, and then $M$ is a power of $T$. If $\sigma \infty$ and $\tau \infty$ are not in one orbit, apply this to $M = \tau^{-1} \gamma \sigma$. It shows that no $\gamma \in \Gamma$ makes $\sigma U_1$ meet $\tau U_1$. If $K \subset H$ is compact, then by @eq:fuch-horoball the imaginary part is bounded on the union of all $MK$. So $\gamma K$ does not meet $\sigma U_A$ for large $A$. So $X(\Gamma)$ is Hausdorff. Two points of $\sigma U_1$ are in one $\Gamma$-orbit exactly when $\sigma T^{hk} \sigma^{-1}$ moves one to the other, for some $k \in \mathbb{Z}$. This means that $e^{2 \pi i \sigma^{-1}(z)/h}$ is the same. So this function, with the value $0$ at $\sigma \infty$, is a homeomorphism from a neighbourhood onto a disc. On $H$ it is locally biholomorphic in $z$, so the changes of charts are holomorphic.

*Compactness.* Let $\sigma_1, \dots, \sigma_\mu$ represent the cosets $\Gamma \sigma$. By @prop:fuch-modular-domain the sets $\gamma \sigma_i F$ cover $H$. So $X(\Gamma)$ is the union of the images of the compact sets $\sigma_i(F \cap \{ \operatorname{Im} z \leq 2 \})$ and of the sets $\sigma_i(\{ \operatorname{Im} z \geq 2 \} \cup \{ \infty \})$. The latter are closed discs in the charts at the cusps. These are finitely many compact sets.
:::

So the Fuchsian groups without elliptic elements give all hyperbolic surfaces, as Section 10.2 promised.

::: definition def:fuch-modular-curve (Modular curve) {lean="none: the definition uses the complex structure on a quotient of the upper half-plane at the elliptic points and at the cusps, which Mathlib does not have"}
Let $\Gamma \subset \operatorname{PSL}(2, \mathbb{Z})$ be a subgroup that contains the image of $\Gamma(N)$ for some $N$. The compact Riemann surface $X(\Gamma)$ is the **modular curve** of $\Gamma$. For $\Gamma(1)$, $\Gamma_0(N)$ and $\Gamma(N)$ we write $X(1)$, $X_0(N)$ and $X(N)$.
:::

::: proposition prop:fuch-j-invariant (The curve $X(1)$) {lean="none: the statement uses the modular curve and the Riemann sphere as complex manifolds, which Mathlib does not have"}
The function $j$ of @def:ell-j-invariant gives a biholomorphic map $X(1) \to \mathbb{P}^1$ with $j(i) = 1728$, $j(\rho) = 0$ and $j(\infty) = \infty$.
:::

::: proof
N5 proves that $j$ is holomorphic and invariant, and finds the values at $i$ and $\rho$. *$j$ is injective on $H/\operatorname{PSL}(2, \mathbb{Z})$.* Let $j(\Lambda) = j(\Lambda')$. The invariant $g_2$ vanishes exactly for $j = 0$, and $g_3$ exactly for $j = 1728$. So by @eq:ell-scaling we can scale $\Lambda'$ such that both lattices have the same $g_2$ and $g_3$. If $g_2 \neq 0$, first make $g_2$ equal. Then $g_3^2$ agrees, since $j$ does, and the factor $c = i$ changes the sign of $g_3$ and keeps $g_2$. If $g_2 = 0$, it is $0$ for both lattices, and we make $g_3$ equal. By @prop:ell-wp-laurent the series is $\wp(z) = z^{-2} + \sum_{n \geq 1} a_n z^{2n}$, with $a_1 = \frac{g_2}{20}$ and $a_2 = \frac{g_3}{28}$. The coefficient of $z^{2n - 2}$ in $\wp'' = 6 \wp^2 - \frac{1}{2} g_2$ (@eq:ell-wp-second) gives for $n \geq 3$
$$ \big( 2n (2n - 1) - 12 \big) a_n = 6 \sum_{k = 1}^{n - 2} a_k a_{n - 1 - k} . $$
So $g_2$ and $g_3$ determine all $a_n$. The two functions $\wp$ agree near $0$, hence everywhere, and they have the same poles. So $\Lambda = \Lambda'$ after the scaling. By @prop:ell-similar-lattices the points are in one orbit.

*The cusp.* In the chart at $\infty$ the function $j$ is injective on a punctured disc $D^*$. It omits there the values that it takes on an open set of $H/\operatorname{PSL}(2, \mathbb{Z})$ away from $D^*$. By @thm:laur-casorati-weierstrass the singularity is not essential. So $j$ is a holomorphic map $X(1) \to \mathbb{P}^1$. Each value except $j(\infty)$ is taken at most once, and such a value that is not a branch point has as many preimages as the degree says. So the degree is $1$ (@thm:brc-degree), and $j$ is biholomorphic. It is finite on $H$ and takes the value $\infty$, so $j(\infty) = \infty$.
:::

This also proves what @thm:ell-uniformization states without proof, that $j$ maps $H$ onto $\mathbb{C}$ and separates the orbits.

## The genus

::: theorem thm:fuch-genus-formula (Genus of a modular curve) {lean="none: the proof uses the Riemann-Hurwitz formula and the modular curve as a surface, which Mathlib does not have"}
Let $\Gamma$ have the finite index $\mu$ in $\operatorname{PSL}(2, \mathbb{Z})$. Let $\nu_2$ and $\nu_3$ be the numbers of points of $H/\Gamma$ that come from elliptic points of order $2$ and $3$, and $\nu_\infty$ the number of points of $X(\Gamma)$ that come from cusps. The genus of $X(\Gamma)$ is
$$ g = 1 + \frac{\mu}{12} - \frac{\nu_2}{4} - \frac{\nu_3}{3} - \frac{\nu_\infty}{2} . $$ {#eq:fuch-genus}
:::

::: proof
Let $\pi \colon X(\Gamma) \to X(1)$ be induced by the identity of $H$. By the charts it is holomorphic. If $z \in H$ has a trivial stabilizer in $\operatorname{PSL}(2, \mathbb{Z})$, its orbit consists of $\mu$ orbits of $\Gamma$. So $\pi$ has the degree $\mu$. At the image of $z$ the ramification index is the order of the stabilizer of $z$ in $\operatorname{PSL}(2, \mathbb{Z})$ divided by $|\Gamma_z|$, and at a cusp it is the width $h$.

Over $j = 1728$ the index is $1$ at $\nu_2$ points and $2$ at all others. So $\sum (e - 1) = \frac{1}{2} (\mu - \nu_2)$ there. Over $j = 0$ it is $1$ at $\nu_3$ points and $3$ at the others, and $\sum (e - 1) = \frac{2}{3} (\mu - \nu_3)$. Over $\infty$ the sum is $\mu - \nu_\infty$. The genus of $X(1)$ is $0$, so @thm:brc-riemann-hurwitz gives
$$ 2g - 2 = - 2 \mu + \frac{\mu - \nu_2}{2} + \frac{2 (\mu - \nu_3)}{3} + \mu - \nu_\infty = \frac{\mu}{6} - \frac{\nu_2}{2} - \frac{2 \nu_3}{3} - \nu_\infty . $$
:::

For $\Gamma(7)$ we have $\mu = 168$ and no elliptic points. The group is normal, and $T^h \in \Gamma(7)$ exactly for $7 \mid h$. So each cusp has the width $7$, and $\nu_\infty = \frac{168}{7} = 24$. So $X(7)$ has the genus $1 + 14 - 12 = 3$. It is known that $X(7)$ is the Klein quartic $x^3 y + y^3 z + z^3 x = 0$ [@klein1879; @elkies1999]. We state this without proof here, and @exr:fuch-klein-modular leads to a proof.

For $\Gamma_0(N)$ the numbers can be counted in a finite set. Let $\mathbb{P}^1(\mathbb{Z}/N)$ be the set of the classes $(c : d)$ of pairs $c, d \in \mathbb{Z}/N$ with $\gcd(c, d, N) = 1$, where $(uc : ud) = (c : d)$ for the units $u$ of $\mathbb{Z}/N$.

::: proposition prop:fuch-x011 (The curves $X_0(N)$) {lean="none: the statement uses the modular curves X0(N) as compact surfaces, which Mathlib does not have"}
1. The map that sends $M$ to its second row $(c : d)$ gives a bijection from the cosets $\Gamma_0(N) M$ onto $\mathbb{P}^1(\mathbb{Z}/N)$. The number $\nu_2$ is the number of points with $(d : -c) = (c : d)$, and $\nu_3$ is the number of points with $(d : d - c) = (c : d)$. The number $\nu_\infty$ is the number of cycles of $(c : d) \mapsto (c : c + d)$, whose lengths are the widths.
2. Let $N = p$ be prime. Then $\mu = p + 1$ and $\nu_\infty = 2$, with the cusps $\infty$ of width $1$ and $0$ of width $p$. The numbers $\nu_2$ and $\nu_3$ are the numbers of solutions of $x^2 + 1 = 0$ and $x^2 - x + 1 = 0$ in $\mathbb{F}_p$.
3. $X_0(11)$ has $\mu = 12$, $\nu_2 = \nu_3 = 0$, $\nu_\infty = 2$ and genus $1$.
:::

::: proof
1. The lower left entry of $M' M^{-1}$ is $c'd - d'c$. It is $0$ modulo $N$ exactly when $(c : d) = (c' : d')$. Indeed, let it be $0$ and $xc + yd = 1$, and put $u = xc' + yd'$. Then $uc = c'$ and $ud = d'$ modulo $N$, and $u$ is a unit, since $\gcd(c', d') = 1$. The converse is clear. Each class occurs. For $c \in \{ 1, \dots, N \}$ and $d$ with $\gcd(c, d, N) = 1$ choose $k$ such that no prime divisor of $c$ divides $d + kN$. This is possible by the Chinese remainder theorem, since the primes that divide $c$ and $N$ do not divide $d$. Then $c$ and $d + kN$ are the second row of a matrix.

The points of $X(\Gamma)$ over $j = 1728$ are the orbits of the points $Mi$. They correspond to the orbits of the stabilizer $\{ 1, S \}$ of $i$ on the cosets $\Gamma M$, by $\Gamma M \mapsto \Gamma M S$. The point $Mi$ is elliptic for $\Gamma$ exactly when $M S M^{-1} \in \Gamma$, that is, $\Gamma M S = \Gamma M$. Multiplication by $S$ moves the row $(c, d)$ to $(d, - c)$. In the same way we use $ST$, which fixes $\rho$ and moves $(c, d)$ to $(d, d - c)$. For the cusp $M \infty$ we use $T$, which moves $(c, d)$ to $(c, c + d)$, and the width is the least $h$ with $\Gamma M T^h = \Gamma M$.

2. The $p + 1$ points are $(0 : 1)$ and $(1 : x)$ with $x \in \mathbb{F}_p$. The map of $T$ fixes $(0 : 1)$, the point of $M = 1$, and moves $x$ to $x + 1$, one cycle of length $p$ that contains the point $(1 : 0)$ of $M = S$. The map of $S$ is $x \mapsto - \frac{1}{x}$ and that of $ST$ is $x \mapsto \frac{x - 1}{x}$. They move $(0 : 1)$ to $(1 : 0)$ and to $(1 : 1)$.
3. The squares in $\mathbb{F}_{11}$ are $0, 1, 3, 4, 5, 9$. So $-1 = 10$ is not a square, and neither is the discriminant $-3 = 8$ of $x^2 - x + 1$. The genus is $1 + 1 - 0 - 0 - 1 = 1$.
:::

@fig:fuch-x011 shows the $12$ copies of $F$.

::: figure fig:fuch-x011 {fig=g6-fuch-x011 width=0.95}
A fundamental domain of $\Gamma_0(11)$ that consists of $12$ images of the modular domain $F$: the set $F$ itself (dark) and the sets $S T^k(F)$ with $-5 \leq k \leq 5$, which reach the real axis at the cusp $0$.
:::

By [@cremona1997] the curve $X_0(11)$ has the equation $y^2 + y = x^3 - x^2 - 10x - 20$. We do not prove this.

::: algorithm alg:fuch-genus (The genus of $X_0(N)$)
Input: an integer $N \geq 1$.

Output: $\mu$, $\nu_2$, $\nu_3$, $\nu_\infty$ and the genus $g$ of $X_0(N)$.
1. List the points $(c : d)$ of $\mathbb{P}^1(\mathbb{Z}/N)$. Let $\mu$ be their number.
2. Let $\nu_2$ and $\nu_3$ be the numbers of points with $(d : -c) = (c : d)$ and with $(d : d - c) = (c : d)$.
3. Let $\nu_\infty$ be the number of cycles of $(c : d) \mapsto (c : c + d)$.
4. Return these numbers and $g$ from @eq:fuch-genus.
:::

::: lean alg:fuch-genus
:::

It finds the genus $0$ for $N = 1$ to $10$, $12$, $13$, $16$, $18$ and $25$, and the genus $1$ for $N = 11$, $14$, $15$, $17$, $19$, $20$, $21$, $24$, $27$, $32$, $36$ and $49$. For all other $N \leq 100$ the genus is at least $2$, for example $2$ for $N = 37$. The counts have closed forms [@diamond2005, Chapter 3], such as $\mu = N \prod_{p \mid N} (1 + \frac{1}{p})$. The tests compare them with the program for $N \leq 100$.

::: check chk:fuch-quotients
1. Find the genus of $X_0(13)$ by hand.
2. Why does $\Gamma(1)$ have only one cusp in $X(1)$, and what is its width?
3. Let $\Gamma \subset \operatorname{PSL}(2, \mathbb{Z})$ have the index $\mu$ and no elliptic elements. Show that $\mu$ is divisible by $6$.
:::
