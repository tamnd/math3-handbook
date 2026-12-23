---
title: Marstrand's theorem
---

Can we find an $s$-uniform measure on the line for $s = \log 2/\log 3$? Its support $S$ is not the whole line, so $S$ has an end point $y$ of a gap. A blow-up at $y$ gives an $s$-uniform measure on a half-line that begins at $0$. Now $0$ is a point whose neighbors in the support are all on one side. We shall see that this is impossible, unless the measure is a single point. The proof in $\mathbb{R}^n$ does the same, with a hyperplane in place of the point $0$, and it takes away one dimension at each step.

## Blow-ups of uniform measures

::: lemma lem:mdns-uniform-blow-up (Blow-ups stay uniform)
Let $\nu$ be $s$-uniform on $\mathbb{R}^n$ with the constant $c$ and $s > 0$, let $y \in \operatorname{supp} \nu$ and $\varrho_j \to 0$. Then a subsequence of $\nu_j = \varrho_j^{-s} \nu_{y,\varrho_j}$ converges weak-star to a measure $\tau$ that is $s$-uniform with the same constant $c$, and $0 \in \operatorname{supp} \tau$. For each $w \in \operatorname{supp} \tau$ there are points $w_j \in \operatorname{supp} \nu$ with $\frac{w_j - y}{\varrho_j} \to w$ along this subsequence.
:::

::: proof
By @eq:mdns-blow-up-rules each $\nu_j$ is $s$-uniform with the constant $c$, and its support contains $0$. So $\nu_j(\overline{B}(0, R)) = c R^s$ for all $R$, and a subsequence converges to some $\tau$. By @prop:hcov-weak-limits $\tau(\overline{B}(0, R)) \ge c R^s$, so $\tau \ne 0$ and $0 \in \operatorname{supp} \tau$.

Let $w \in \operatorname{supp} \tau$ and $\delta > 0$. Then $\liminf_j \nu_j(B(w, \delta)) \ge \tau(B(w, \delta)) > 0$. So the support of $\nu_j$ meets $B(w, \delta)$ for large $j$, and there are $z_j \in \operatorname{supp} \nu_j$ with $z_j \to w$. The points $w_j = y + \varrho_j z_j$ are in $\operatorname{supp} \nu$. With $\delta_j = |z_j - w|$ and $\varrho > 0$ we get
$$ \tau(B(w, \varrho)) \le \liminf_j c \, (\varrho + \delta_j)^s = c \varrho^s , \qquad \tau(\overline{B}(w, \varrho)) \ge \limsup_j c \, (\varrho - \delta_j)^s = c \varrho^s . $$
The first bound for the radii $\varrho' > \varrho$ gives $\tau(\overline{B}(w, \varrho)) \le c \varrho^s$.
:::

## The center of mass

Let $\nu$ be $s$-uniform with the constant $c$, and let $0 \in \operatorname{supp} \nu$. The *center of mass* of $\nu$ in the ball with radius $r$ is
$$ b(r) = \frac{1}{c r^s} \int_{\overline{B}(0, r)} z \, d\nu(z) . $$ {#eq:mdns-center}
For a plane through $0$ it is $0$. If $\nu$ lives on one side of a hyperplane through $0$, then $b(r)$ points to this side, as in @fig:mdns-center. The uniformity bounds $b(r) \cdot y$ for the points $y$ of the support, since the ball around $y$ must carry the same mass as the ball around $0$.

::: figure fig:mdns-center {fig=n20-mdns-center width=0.95}
(a) A measure on one side of a line, with its center of mass $b(r)$. (b) The two balls in the proof of @lem:mdns-half-space. The two shells lie outside the smaller balls with the radius $r - |y|$, so they carry little mass.
:::

::: lemma lem:mdns-half-space (One-sided uniform measures)
Let $\nu$ be $s$-uniform on $\mathbb{R}^n$ with the constant $c$, $s > 0$ and $0 \in \operatorname{supp} \nu$.

1. For every $y \in \operatorname{supp} \nu$ and every $r \ge |y|$
$$ |2 \, b(r) \cdot y| \le 5 \max(1, s) \, |y|^2 . $$ {#eq:mdns-center-bound}
2. Let $e$ be a unit vector with $z \cdot e \ge 0$ for all $z \in \operatorname{supp} \nu$. Then every $\tau \in \operatorname{Tan}(\nu, 0)$ has its support in the hyperplane $e^\perp = \{ z : z \cdot e = 0 \}$.
:::

::: proof
*Part 1.* Let $h = |y|$ and $0 < h \le r$. For $x \in \operatorname{supp} \nu$ the layer-cake formula (@prop:fub-layer-cake) shows that
$$ \int_{\overline{B}(x, r)} (r^2 - |z - x|^2) \, d\nu(z) = \int_0^r 2t \, \nu(\overline{B}(x, t)) \, dt $$
is the same number for all $x$. Let $B = \overline{B}(0, r)$, $B' = \overline{B}(y, r)$ and $g(z) = r^2 - |z - y|^2 = (r^2 - |z|^2) + 2 z \cdot y - h^2$. Integrate $g$ over $B$. The first term gives the same number as $g$ over $B'$. So
$$ 2 c r^s \, b(r) \cdot y = h^2 c r^s + \int_{B \setminus B'} g \, d\nu - \int_{B' \setminus B} g \, d\nu . $$ {#eq:mdns-center-identity}
In $B \setminus B'$ we have $g < 0$, and in $B' \setminus B$ we have $g \ge 0$. So the right side is at most $h^2 c r^s$.

For the lower bound we estimate the two integrals. In $B \setminus B'$ we have $r < |z - y| \le r + h$, so $|g| \le h(2r + h) \le 3rh$. In $B' \setminus B$ we have $|z - y| \ge |z| - h > r - h$, so $0 \le g \le r^2 - (r - h)^2 \le 2rh$. The set $B \cap B'$ contains the balls of radius $r - h$ around $0$ and around $y$. So each of the two shells has at most the mass
$$ c \, \big( r^s - (r - h)^s \big) \le c \max(1, s) \, r^{s-1} h . $$ {#eq:mdns-shell}
For $s \ge 1$ this is the mean value theorem, and for $s < 1$ it follows from $(1 - u)^s \ge 1 - u$ with $u = h/r$. Together the two integrals are at most $5 c \max(1, s) \, r^s h^2$ in absolute value. After division by $c r^s$ the lower bound is $h^2 - 5 \max(1, s) h^2$. This proves part 1. For $y = 0$ both sides are $0$.

*Part 2.* By @prop:mdns-tangent-exists and @lem:mdns-uniform-blow-up, $\tau$ is a multiple of a limit of measures $\nu_j = \varrho_j^{-s} \nu_{0,\varrho_j}$ that is $s$-uniform with the constant $c$. A factor does not change the support, so let $\tau$ be this limit. Let $w \in \operatorname{supp} \tau$, and take $w_j \in \operatorname{supp} \nu$ with $w_j/\varrho_j \to w$. Fix $r > 0$. For large $j$ part 1 gives $|2 \, b(r) \cdot w_j| \le 5 \max(1, s) |w_j|^2$. Divide by $\varrho_j$ and let $j \to \infty$. The right side tends to $0$, so
$$ b(r) \cdot w = 0 \qquad \text{for all } w \in \operatorname{supp} \tau \text{ and all } r > 0 . $$ {#eq:mdns-center-orthogonal}

Let $b_\tau(r)$ be the center of mass of $\tau$. The substitution $z = \varrho_j w$ gives
$$ \frac{b(\varrho_j r)}{\varrho_j} = \frac{1}{c r^s} \int_{\overline{B}(0, r)} w \, d\nu_j(w) \to b_\tau(r) . $$
For the limit, note that $\tau(\overline{B}(0, t)) = c t^s$ is continuous in $t$, so spheres around $0$ are null sets of $\tau$. Apply @prop:hcov-weak-limits to the measures $f \, \nu_j$, where $f$ is the positive or the negative part of a coordinate of $w$. By @eq:mdns-center-orthogonal with $\varrho_j r$ in place of $r$, also $b_\tau(r) \cdot w = 0$ for all $w \in \operatorname{supp} \tau$. Integrate this over $\overline{B}(0, r)$ with respect to $\tau$. The result is $|b_\tau(r)|^2 = 0$, so
$$ \int_{\overline{B}(0, r)} w \cdot e \, d\tau(w) = 0 \qquad \text{for all } r > 0 . $$
The support of $\tau$ lies in the closed half-space $\{ w \cdot e \ge 0 \}$, because its points are limits of the points $w_j/\varrho_j$. So $w \cdot e = 0$ for $\tau$-almost every $w$, and by continuity on the support.
:::

The hypothesis of one side cannot be left out. The light cone of the next section carries a $3$-uniform measure in $\mathbb{R}^4$, and its tangent measures at $0$ lie in no hyperplane.

## The theorem

::: theorem thm:mdns-marstrand (Marstrand's theorem)
Let $s > 0$, and let $\mu$ be a Radon measure on $\mathbb{R}^n$, $n \ge 1$. Suppose that the density $\Theta^s(\mu, x)$ exists with $0 < \Theta^s(\mu, x) < \infty$ for all $x$ in a set of positive measure $\mu$. Then $s$ is a whole number and $1 \le s \le n$.
:::

This is **Marstrand's density theorem**. The statement has no hypothesis on $\mu$ outside the set of positive measure.

::: proof
By @prop:mdns-uniform there is a point $a$ at which all tangent measures of $\mu$ are $s$-uniform, and by @prop:mdns-tangent-exists there is at least one. So $\mathbb{R}^n$ carries an $s$-uniform measure. We prove by induction on $n \ge 0$: *if $\mathbb{R}^n$ carries an $s$-uniform measure with $s > 0$, then $s \in \{1, \dots, n\}$.*

*Start.* The space $\mathbb{R}^0$ is one point, and all balls have the same mass. This is not $c r^s$ with $s > 0$. So there is no such measure, and the statement holds for $n = 0$.

*Step, first case.* Let $n \ge 1$, and let $\nu$ be $s$-uniform on $\mathbb{R}^n$ with $\operatorname{supp} \nu = \mathbb{R}^n$. Divide the unit cube $Q$ into $N^n$ cubes with the side $\frac1N$. A ball of radius $\frac{\sqrt{n}}{N}$ around its center covers a small cube, and the ball of radius $\frac{1}{4N}$ around its center lies in its interior. So
$$ N^n \, c \, \Big( \frac{1}{4N} \Big)^s \le \nu(Q) \le N^n \, c \, \Big( \frac{\sqrt{n}}{N} \Big)^s \qquad \text{for all } N \ge 1 . $$ {#eq:mdns-cube-count}
If $s < n$, then the left side tends to $\infty$, but $\nu(Q)$ is finite. If $s > n$, then the right side tends to $0$, but $\nu(Q) > 0$. So $s = n$.

*Step, second case.* Let $\nu$ be $s$-uniform with $\operatorname{supp} \nu \ne \mathbb{R}^n$. Take a point $p$ outside the support, and a point $y$ of the closed set $\operatorname{supp} \nu$ with the smallest distance $R > 0$ from $p$. After a translation $y = 0$. For $z \in \operatorname{supp} \nu$ we have $|z - p|^2 \ge R^2 = |p|^2$, so $2 z \cdot p \le |z|^2$. Let $\tau$ be a blow-up of $\nu$ at $0$ as in @lem:mdns-uniform-blow-up. For $w \in \operatorname{supp} \tau$ there are $w_j \in \operatorname{supp} \nu$ with $w_j/\varrho_j \to w$, and
$$ 2 \, \frac{w_j}{\varrho_j} \cdot p \le \varrho_j \, \frac{|w_j|^2}{\varrho_j^2} \to 0 . $$
So $w \cdot p \le 0$. The support of $\tau$ lies in the half-space $\{ w \cdot e \ge 0 \}$ with $e = -p/R$, and it contains $0$. This is the picture of @fig:mdns-touching.

Now $\tau$ is $s$-uniform and one-sided. Take a blow-up $\sigma$ of $\tau$ at $0$. It is $s$-uniform by @lem:mdns-uniform-blow-up, and by @lem:mdns-half-space its support lies in $e^\perp$. A ball of $\mathbb{R}^n$ around a point of $e^\perp$ meets $e^\perp$ in a ball of $e^\perp$ with the same radius. So $\sigma$ is an $s$-uniform measure on a space that is isometric to $\mathbb{R}^{n-1}$. By the induction hypothesis $s \in \{1, \dots, n - 1\}$.
:::

::: figure fig:mdns-touching {fig=n20-mdns-touching width=0.95}
(a) A ball around $p$ that contains no point of the support in its interior and touches the support at $y$. (b) After a blow-up at $y$ the ball becomes a half-space, and the support lies on the other side of the hyperplane.
:::

::: corollary cor:mdns-no-density (No density in fractional dimensions)
Let $s > 0$ be not a whole number, and let $E \subset \mathbb{R}^n$ be a Borel set with $0 < \mathcal{H}^s(E) < \infty$. Then $\Theta_*^s(\mathcal{H}^s \llcorner E, x) < \Theta^{*s}(\mathcal{H}^s \llcorner E, x)$ for $\mathcal{H}^s$-almost every $x \in E$.
:::

::: proof
By @cor:hcov-density-bounds the upper density lies between $2^{-s}$ and $1$ at almost every point of $E$. If the two densities were equal on a set of positive measure, then the density would exist there with a value in $[2^{-s}, 1]$. This contradicts @thm:mdns-marstrand.
:::

So the question of @sec:mdns-opening has the answer no. There is no set of dimension $\log 2/\log 3$ whose quotient has a limit at almost every point, however we arrange its gaps.

::: pitfall pit:mdns-zero-density (The density must be positive and finite)
Without this condition the theorem is false. Lebesgue measure on $\mathbb{R}^n$ has $\Theta^s = 0$ at every point for $s < n$, and $\Theta^s = \infty$ for $s > n$. These limits exist for every $s$. The theorem also says nothing about null sets: for each $s > 0$ the measure $|x|^{s-1} dx$ on the line has the density $\frac{2}{s \, \omega_s}$ of dimension $s$ at the point $0$.
:::

::: check chk:mdns-marstrand
1. In which place does the proof of @thm:mdns-marstrand use $s > 0$?
2. The proof makes two blow-ups in one step of the induction. What does each of them do?
3. Which of the two terms in @eq:mdns-center-bound would be larger for small $|y|$ if $b(r) \cdot y$ were a fixed multiple of $|y|$?
:::
