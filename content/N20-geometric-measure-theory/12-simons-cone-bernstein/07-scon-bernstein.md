---
title: Entire minimal graphs
---

An affine function on $\mathbb{R}^m$ solves the minimal surface equation (@def:eql-minimal-surface)

$$ \operatorname{div} \frac{\nabla u}{\sqrt{1 + \lvert \nabla u \rvert^2}} = 0 . $$ {#eq:scon-mse}

Are there other solutions on *all* of $\mathbb{R}^m$? The graph of a solution $u \in C^2(\mathbb{R}^m)$ is called an **entire minimal graph**. For harmonic functions the answer is different: $x_1 x_2$ is harmonic on $\mathbb{R}^2$ and not affine. In 1915 Bernstein proved that for $m = 2$ every solution of @eq:scon-mse on the whole plane is affine [@bernstein1915]. The question for which $m$ this holds is the **Bernstein problem**. The answer uses the number $8$ of the last sections.

## From far away

Let $u$ be a solution on $\mathbb{R}^m$, let $n = m + 1$, and let

$$ E = \{ (x', x_n) \in \mathbb{R}^m \times \mathbb{R} : x_n < u(x') \} $$

be the region under its graph. By @thm:mnsr-graph-minimizes with $G = \mathbb{R}^m$ the set $E$ is a perimeter minimizer in $\mathbb{R}^n$. We look at it from farther and farther away: $\frac1r E$ is the region under the graph of $\frac1r u(r x')$, see @fig:scon-blowdown. For a suitable sequence $r_j \to \infty$ there is a limit, and it is a cone $C$ (@thm:mnsr-cones). The cone may be steeper than a graph, but it keeps one property. Let $e = e_n$ be the vertical direction. If we move $E$ down, it stays in $E$, so $C - te \subset C$ for $t > 0$.

::: figure fig:scon-blowdown {fig=n20-scon-blowdown width=0.95}
Two graphs seen from farther and farther away: $\frac1r u(r x)$ for $r = 1, 3, 10$. (a) $u = \frac{x}{2} + \sin x$ tends to a line. (b) $u = \sqrt{1 + x^2}$ tends to a cone with a corner. The functions show the scaling only and do not solve @eq:scon-mse.
:::

::: lemma lem:scon-degiorgi-step (Cones that can be moved down) {lean="none: Mathlib has no sets of finite perimeter"}
Let $n \ge 3$, and let $C$ be a perimeter minimizer in $\mathbb{R}^n$ that is a cone with vertex $0$ and has $0$ on its boundary. Suppose that $\operatorname{sing} C \subset \{0\}$, and that there is a unit vector $e$ such that $C - te$ is contained in $C$ up to a null set for all $t > 0$. Then $C$ is a half-space, up to a null set.
:::

::: proof
Let $M$ be the boundary of $C$ without $0$, with the outer normal $\nu$. It is a minimal hypersurface, the cone over a nonempty compact hypersurface $\Sigma$ of $S^{n-1}$, as in the proof of @prop:scon-no-cone. Let $w = \nu \cdot e$. If $w(x) < 0$ at some point, then $-e$ would point out of $C$ at $x$, and for small $t$ points of $C$ near $x$ would leave $C$ under the translation by $-te$. So $w \ge 0$.

*The function $w$ is locally constant.* By @eq:scon-translation $\Delta w + \lvert A \rvert^2 w = 0$. The function $w$ is constant on each ray, so $\nabla w$ is orthogonal to the radial direction. Let $\psi \in C_c^1((0, \infty))$ with $\psi \ge 0$. We multiply by $\psi(r)$ and integrate by parts. The gradient of $\psi(r)$ is radial, so

$$ \int_M \psi(r) \, \lvert A \rvert^2 w = - \int_M \psi(r) \, \Delta w = \int_M \nabla \psi(r) \cdot \nabla w = 0 . $$

Both factors are nonnegative and $\psi$ is arbitrary, so $\lvert A \rvert^2 w = 0$ and $\Delta w = 0$. In the same way $\int_M \psi(r) \lvert \nabla w \rvert^2 = - \int_M \psi(r) \, w \, \Delta w - \int_M w \, \nabla \psi(r) \cdot \nabla w = 0$. So $w$ is constant on each component of $M$.

*Case 1: $w > 0$ on a component $M'$.* Then $A = 0$ on $M'$. As in the proof of @thm:scon-stable-cones $M' = P \setminus \{0\}$ with a hyperplane $P = \{ x \cdot a = 0 \}$. Suppose that there is another component $M''$. It does not meet $P$, so $x \cdot a$ has a fixed sign on it and is never $0$. On a minimal hypersurface $\Delta (x \cdot a) = \operatorname{div}_M (a - (a \cdot \nu) \nu) = - (a \cdot \nu) H = 0$. The radial derivative of $x \cdot a$ is $\frac{x \cdot a}{r}$. We multiply by $\psi(r)$ and integrate by parts on $M''$, the cone over a component $\Sigma''$ of $\Sigma$:

$$ 0 = \int_{M''} \psi'(r) \, \frac{x \cdot a}{r} = \int_0^\infty \psi'(r) \, r^{n-2} \, dr \cdot \int_{\Sigma''} \sigma \cdot a \, d\sigma . $$

The first factor is $-(n-2) \int \psi(r) \, r^{n-3} \, dr$, which is not $0$ for $\psi \ne 0$. The second is not $0$ because of the fixed sign. This is a contradiction. So $M = P \setminus \{0\}$, and $C$ is a half-space.

*Case 2: $w = 0$ on $M$.* Then $e$ is a tangent vector of $M$ at every point. So the line $t \mapsto x + te$ through a point $x \in M$ stays in $M$ as long as it does not meet $0$, because $M$ is closed in $\mathbb{R}^n \setminus \{0\}$. Since $\dim M = n - 1 \ge 2$, there are points $x \in M$ that do not lie on the line $\mathbb{R} e$. For such an $x$ and $t > 0$ the point $\frac1t x + e = \frac1t (x + te)$ lies in $M$. For $t \to \infty$ it converges to $e$, so $e \in M$, and $e$ is a regular point. The vector $x$ is $t$ times the difference of this point and $e$. So $x$ belongs to the tangent space $T$ of $M$ at $e$. The points of $M$ on the line $\mathbb{R} e$ also lie in $T$, since $e \in T$. So $M \subset T \setminus \{0\}$. The set $M$ is open in $T$ and closed in $\mathbb{R}^n \setminus \{0\}$, hence $M = T \setminus \{0\}$, and $C$ is a half-space.
:::

::: theorem thm:scon-bernstein (Bernstein's theorem up to dimension seven) {lean="none: Mathlib has no sets of finite perimeter"}
Let $1 \le m \le 7$, and let $u \in C^2(\mathbb{R}^m)$ solve @eq:scon-mse on $\mathbb{R}^m$. Then $u$ is affine.
:::

::: proof
For $m = 1$ the equation says that $u' / \sqrt{1 + u'^2}$ is constant. So $u'$ is constant.

Let $2 \le m \le 7$ and $n = m + 1$, so that $3 \le n \le 8$. We may subtract a constant and take $u(0) = 0$. Let $E$ be the region under the graph, and let $C$ be a limit of $\frac{1}{r_j} E$ in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ for a sequence $r_j \to \infty$. By @thm:mnsr-cones there is such a limit, $C$ is a perimeter minimizer and a cone with vertex $0$, and $0$ is on its boundary. The inclusion $E - te \subset E$ holds for all $t > 0$, so it holds for $\frac{1}{r_j} E$ and for $C$, up to a null set.

By @thm:scon-regularity $\operatorname{sing} C$ is empty for $n \le 7$. For $n = 8$ it has no limit point, and it is a cone, so it is contained in $\{0\}$. Now @lem:scon-degiorgi-step says that $C$ is a half-space. By @cor:mnsr-regular-cone $E$ is a half-space, too. It is the region under the graph of a function with finite values, so its boundary hyperplane is not vertical. Hence $u$ is affine.
:::

The proof loses no dimension: a graph over $\mathbb{R}^7$ lives in $\mathbb{R}^8$, where a singular cone exists, but no cone with one singular point can be moved down. The lemma is a form of a step of De Giorgi. In 1965 he showed that a solution on $\mathbb{R}^m$ that is not affine gives a singular minimizing cone in $\mathbb{R}^m$, one dimension less than the space of the graph [@degiorgi1965]. We need the lemma only for cones with an isolated singular point.

Moser found a proof for all dimensions under one more hypothesis.

::: theorem thm:scon-moser (Moser) {lean="none: needs the Harnack inequality for bounded measurable coefficients"}
Let $m \ge 1$, and let $u \in C^2(\mathbb{R}^m)$ solve @eq:scon-mse on $\mathbb{R}^m$. If $\lvert \nabla u \rvert$ is bounded, then $u$ is affine.
:::

::: proof
The case $m = 1$ is done. Let $m \ge 2$ and $\lvert \nabla u \rvert \le K$. Let $g(p) = p / \sqrt{1 + \lvert p \rvert^2}$ for $p \in \mathbb{R}^m$. Its derivative is the symmetric matrix

$$ Dg(p) = \frac{1}{\sqrt{1 + \lvert p \rvert^2}} \Bigl( I - \frac{p \, p^{\mathsf T}}{1 + \lvert p \rvert^2} \Bigr) , $$

with the eigenvalues $(1 + \lvert p \rvert^2)^{-3/2}$ in the direction $p$ and $(1 + \lvert p \rvert^2)^{-1/2}$ in the directions orthogonal to $p$. For $\lvert p \rvert \le K$ they lie between $(1 + K^2)^{-3/2}$ and $1$.

Fix $h \in \mathbb{R}^m$ and let $v(x) = u(x + h) - u(x)$. Both $u$ and $u(\cdot + h)$ solve the equation $\operatorname{div} g(\nabla u) = 0$. The difference of the equations is

$$ \operatorname{div} (B \nabla v) = 0, \qquad B(x) = \int_0^1 Dg \bigl( \nabla u(x) + \tau \nabla v(x) \bigr) \, d\tau . $$

The vectors $\nabla u(x) + \tau \nabla v(x)$ lie on the segment from $\nabla u(x)$ to $\nabla u(x + h)$, so their length is at most $K$. Hence $B$ is a continuous symmetric matrix with all eigenvalues between $(1 + K^2)^{-3/2}$ and $1$, and it satisfies @eq:ewk-elliptic. The function $v$ is of class $C^2$ and $\lvert v \rvert \le K \lvert h \rvert$. By the theorem of Liouville for such equations (@cor:edg-liouville) $v$ is constant. So $\nabla u(x + h) = \nabla u(x)$ for all $x$ and $h$, and $\nabla u$ is constant.
:::

This was one of the applications that Moser gave for his inequality of Harnack [@moser1961]. The bound on the coefficients is all that the proof has, because nothing is known about their continuity at infinity.

## The answer

::: remark rem:scon-nonaffine (Dimension eight and more)
For $m = 8$ the theorem is false. Bombieri, De Giorgi and Giusti constructed a solution of @eq:scon-mse on $\mathbb{R}^8$ that is not affine [@bombieri1969]. We do not prove this. Their construction starts from the cone over $S^3 \times S^3$. For $m > 8$ the same function, constant in the other variables, is a solution on $\mathbb{R}^m$. So every entire minimal graph over $\mathbb{R}^m$ is a hyperplane if and only if $m \le 7$. By @thm:scon-moser the gradient of the solution on $\mathbb{R}^8$ is not bounded.
:::

::: check chk:scon-bernstein
1. Why does a blow-down of the region under a graph contain its own translates downward?
2. Let $C$ be the half-space $\{ x_1 < 0 \}$ in $\mathbb{R}^3$ and $e = e_3$. Which case of the proof of @lem:scon-degiorgi-step is this?
3. Which step of the proof of @thm:scon-moser fails without a bound for $\nabla u$?
:::
