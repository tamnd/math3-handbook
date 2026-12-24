---
title: Slicing
---

A plane cuts a surface in a curve. A current has no points to intersect, but we can cut it with a set $\{f \le r\}$. The new part of the boundary is the slice.

In this section $T \in \mathcal{D}_m(U)$ is a normal current with $m \ge 1$, and $f \colon U \to \mathbb{R}$ is a Lipschitz function with the constant $L$.

::: definition def:curr-slice (Slice)
The **slice of a current** $T$ by $f$ at the value $r$ is the current
$$ \langle T, f, r \rangle = \partial \big( T \llcorner \{ f \le r \} \big) - (\partial T) \llcorner \{ f \le r \} $$ {#eq:curr-slice}
of dimension $m - 1$.
:::

The second term removes the old boundary. For the sign let $f$ be smooth. By @eq:curr-product-rule the slice is the limit of $T \llcorner (\frac1h df)$ on the thin layers $\{r < f \le r + h\}$. So $df$ comes first and the slice second, as the outer normal comes first in the boundary.

::: example ex:curr-disc-slices (Slices of a disc)
Let $D$ be the unit disc in $\mathbb{R}^2$, $T = [\![D]\!]$ and $f(x, y) = x$. Let $|r| < 1$ and $s = \sqrt{1 - r^2}$. The boundary of $T \llcorner \{x \le r\}$ consists of an arc of the circle and of the chord at $x = r$, with the outer normal $e_1$. The arc is $(\partial T) \llcorner \{x \le r\}$. So
$$ \langle T, f, r \rangle = [\![(r, -s), (r, s)]\!] , \qquad \int_{-1}^1 \mathbf{M}(\langle T, f, r \rangle) \, dr = \int_{-1}^1 2 \sqrt{1 - r^2} \, dr = \pi = \mathbf{M}(T) . $$
In @fig:curr-slice the chord runs up. The arc runs from $(r, s)$ over the left side to $(r, -s)$, so $\langle \partial T, f, r \rangle = [\![(r, -s)]\!] - [\![(r, s)]\!]$. This is minus the boundary of the chord.
:::

::: figure fig:curr-slice {fig=n20-curr-slice width=0.95}
(a) The disc, cut at $x = r$. The chord is the slice, and the arc belongs to $\partial [\![D]\!]$. (b) The length of the slice as a function of $r$.
:::

::: theorem thm:curr-slicing (Slicing) {lean="none: Mathlib has no currents"}
Let $T$ and $f$ be as above.

1. $\operatorname{supp} \langle T, f, r \rangle \subset \operatorname{supp} T \cap \{f = r\}$, and $\partial \langle T, f, r \rangle = - \langle \partial T, f, r \rangle$ if $m \ge 2$.
2. For each $r$, $\mathbf{M}(\langle T, f, r \rangle) \le L \liminf_{h \to 0, \, h > 0} \frac1h \lVert T \rVert \big( \{ r < f \le r + h \} \big)$.
3. The function $r \mapsto \mathbf{M}(\langle T, f, r \rangle)$ is measurable, and for $a < b$
$$ \int_a^b \mathbf{M}(\langle T, f, r \rangle) \, dr \le L \, \lVert T \rVert \big( \{ a < f \le b \} \big) . $$ {#eq:curr-slicing}
In particular $\int_{-\infty}^\infty \mathbf{M}(\langle T, f, r \rangle) \, dr \le L \, \mathbf{M}(T)$, and almost every slice is a normal current.
:::

::: proof
1. Let the support of $\omega$ not meet $\{f = r\}$. Then $\mathbf{1}_{\{f \le r\}} \, \omega$ is smooth, and $\langle T, f, r \rangle(\omega) = T(d(\mathbf{1}_{\{f \le r\}} \omega)) - \partial T(\mathbf{1}_{\{f \le r\}} \omega) = 0$. If the support of $\omega$ does not meet $\operatorname{supp} T$, both terms in @eq:curr-slice are $0$. For the boundary, let $A = \{f \le r\}$. Since $\partial \partial = 0$,
$$ \partial \langle T, f, r \rangle = - \partial \big( (\partial T) \llcorner A \big) = - \Big( \partial \big( (\partial T) \llcorner A \big) - (\partial \partial T) \llcorner A \Big) = - \langle \partial T, f, r \rangle . $$

2. Let $\omega \in \mathcal{D}^{m-1}(U)$ with $\sup \lVert \omega \rVert \le 1$, and let $h, \kappa > 0$. Take a smooth decreasing $\gamma \colon \mathbb{R} \to [0, 1]$ that is $1$ for $s \le r + \delta$ and $0$ for $s \ge r + h - \delta$, with a small $\delta > 0$ and $|\gamma'| \le (1 + \kappa)/h$. Near $\operatorname{supp} \omega$ let $f_\varepsilon$ be the mollifications of $f$. They converge uniformly to $f$ on $\operatorname{supp} \omega$, with $|df_\varepsilon| \le L$. By @eq:curr-product-rule
$$ T(\gamma(f_\varepsilon) \, d\omega) - \partial T(\gamma(f_\varepsilon) \, \omega) = - T(\gamma'(f_\varepsilon) \, df_\varepsilon \wedge \omega) . $$
By part 4 of @prop:curr-comass-rules the right side is at most $(1 + \kappa) \frac{L}{h}$ times the measure $\lVert T \rVert$ of the part of $\operatorname{supp} \omega$ with $r + \delta \le f_\varepsilon \le r + h - \delta$. For small $\varepsilon$ this part lies in $\{r < f \le r + h\}$. Let $\varepsilon \to 0$ on the left, by dominated convergence:
$$ T(\gamma(f) \, d\omega) - \partial T(\gamma(f) \, \omega) \le (1 + \kappa) \frac{L}{h} \, \lVert T \rVert \big( \{ r < f \le r + h \} \big) . $$
Now let $h \to 0$ along a sequence for the lower limit, with $\kappa \to 0$. Then $\gamma(f) \to \mathbf{1}_{\{f \le r\}}$ at each point, and the left side converges to $\langle T, f, r \rangle(\omega)$.

3. For fixed $\omega$ the number $\langle T, f, r \rangle(\omega)$ is a difference of two integrals over $\{f \le r\}$, so it is measurable in $r$. Let $\mathcal{B}$ be the set of the $\omega \in \mathcal{D}^{m-1}(U)$ with $\sup \lVert \omega \rVert \le 1$. With the norm of $C^1$ it is a separable metric space. If $\omega_j \to \omega$ in this norm, then $\langle T, f, r \rangle(\omega_j) \to \langle T, f, r \rangle(\omega)$, because $T$ and $\partial T$ have finite mass. So the mass of the slice is the supremum over a countable dense subset of $\mathcal{B}$, and it is measurable. The function $F(r) = \lVert T \rVert(\{f \le r\})$ is increasing and bounded. Part 2 gives $\mathbf{M}(\langle T, f, r \rangle) \le L F'(r)$ wherever $F$ is differentiable. By @thm:ldiff-monotone this is almost everywhere, and $\int_a^b F' \, dr \le F(b) - F(a)$. Finally let $a \to -\infty$ and $b \to \infty$. By part 1 the boundary of a slice is, up to sign, a slice of $\partial T$, so for almost every $r$ it has finite mass too.
:::

The inequality can be strict: a curve in a level of $f$ has only slices $0$. For rectifiable currents the coarea formula says what is lost.

::: proposition prop:curr-integral-slices (Slices of integral currents) {lean="none: Mathlib has no currents and no coarea formula"}
Let $T$ be rectifiable and normal, given by $E, \theta, \tau$. Let $\nabla^E f(x) \in T_xE$ be the gradient of $f$ along $E$. For almost every $r$ the slice $\langle T, f, r \rangle$ is the rectifiable current on $E_r = \{x \in E : f(x) = r, \ \nabla^E f(x) \ne 0\}$ with the multiplicity $\theta$ and the orientation $\tau_r$ that satisfies
$$ \frac{\nabla^E f}{|\nabla^E f|} \wedge \tau_r = \tau . $$ {#eq:curr-slice-orientation}
Moreover $\int_{-\infty}^\infty \mathbf{M}(\langle T, f, r \rangle) \, dr = \int_E |\nabla^E f| \, \theta \, d\mathcal{H}^m$. If $T$ is integral, then almost every slice is integral.
:::

::: proof
Let $\omega \in \mathcal{D}^{m-1}(U)$ and $\psi \in C_c^\infty(\mathbb{R})$, and put $\Psi(s) = \int_s^\infty \psi(r) \, dr$. Then $\int \psi(r) \mathbf{1}_{\{f(x) \le r\}} \, dr = \Psi(f(x))$. By Fubini's theorem
$$ \int_{-\infty}^\infty \psi(r) \, \langle T, f, r \rangle(\omega) \, dr = T(\Psi(f) \, d\omega) - \partial T(\Psi(f) \, \omega) . $$
Let $f_j$ be mollifications of $f$ near $\operatorname{supp} \omega$. For them the right side is $T(\psi(f_j) \, df_j \wedge \omega)$ by @eq:curr-product-rule, because $\Psi' = -\psi$. We claim that for $j \to \infty$
$$ T(\psi(f_j) \, df_j \wedge \omega) \to \int_E \psi(f) \, \langle d^E f \wedge \omega, \tau \rangle \, \theta \, d\mathcal{H}^m . $$ {#eq:curr-slice-limit}
On a piece $K = g(A)$ of $E$ the left side is a sum of terms $\int_A \partial_i(f_j \circ g) \, \psi(f_j \circ g) \, b_i \, du$ with functions $b_i \in L^1(A)$ that do not depend on $j$. The functions $f_j \circ g$ converge uniformly, so $\psi(f_j \circ g) \, b_i$ converges in $L^1$. They have one Lipschitz constant, so their derivatives converge weak-star in $L^\infty$ to those of $f \circ g$, by integration by parts against $C_c^\infty$ functions, which are dense in $L^1$. So each term converges. The sum over the pieces converges, because the parts far out in the sum have small mass.

By the computation in @eq:curr-wedge-one, $\langle d^E f \wedge \omega, \tau \rangle = |\nabla^E f| \, \langle \omega, \tau_r \rangle$. The Jacobian of $f$ along $E$ is $|\nabla^E f|$. So the coarea formula (@thm:rcfb-coarea with $k = 1$) turns the limit in @eq:curr-slice-limit into
$$ \int_{-\infty}^\infty \psi(r) \int_{E_r} \langle \omega, \tau_r \rangle \, \theta \, d\mathcal{H}^{m-1} \, dr . $$
This holds for every $\psi$. So for almost every $r$ the slice at $\omega$ is the inner integral. First take all $\omega$ in a countable set that is dense in $\mathcal{D}^{m-1}(U)$ in the norm of $C^1$. For almost every $r$ both sides have finite mass or are continuous in this norm, so the equation holds for all $\omega$. By @thm:rcfb-coarea, $E_r$ is $(m-1)$-rectifiable with $T_xE_r = \ker d^E f(x)$ for almost every $r$. The plane of $\tau_r$ is this kernel. For $m = 1$ the set $E_r$ is finite for almost every $r$, because $\int \sum_{E_r} \theta \, dr < \infty$. The formula for the mass is @eq:rcfb-coarea with $h = \theta$. If $T$ is integral, then by part 1 of @thm:curr-slicing the boundary of a slice is minus a slice of the rectifiable current $\partial T$, which has the boundary $0$.
:::

Chapter 9 uses slices for induction on the dimension. With $f(x) = |x - a|$ the inequality @eq:curr-slicing finds balls that cut $T$ in a small slice.

::: check chk:curr-slicing
1. Compute the slices of $[\![ [0, 1]^2 ]\!]$ by $f(x, y) = x + y$ for $0 < r < 1$, with the orientation. Compare the integral of the masses over $0 < r < 2$ with $L \, \mathbf{M}(T)$.
2. What is $\langle T, f, r \rangle$ if $f \le r$ on $\operatorname{supp} T$?
3. Which sign changes if we replace $\{f \le r\}$ by $\{f > r\}$ in @eq:curr-slice?
:::
