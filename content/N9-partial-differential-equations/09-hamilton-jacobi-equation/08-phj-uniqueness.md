---
title: Which solution
---

The Hopf-Lax formula gives a Lipschitz function that takes the data and satisfies the equation almost everywhere. Is it the only one?

::: example ex:phj-two-solutions (Two solutions with the data 0)
Let $n = 1$, $H(p) = \frac12 p^2$ and $g = 0$. The Hopf-Lax formula gives $u = 0$. But the function
$$ v(x, t) = \min\big( 0, \; |x| - \tfrac t2 \big) $$ {#eq:phj-second}
is also Lipschitz with $v(x, 0) = 0$. For $|x| > \frac t2$ it is $0$. For $0 < |x| < \frac t2$ it has $v_t = -\frac12$ and $v_x = \pm 1$, so $v_t + \frac12 (v_x)^2 = 0$. So the equation holds almost everywhere. @fig:phj-two-solutions shows both functions.
:::

::: figure fig:phj-two-solutions {fig=n9-phj-two-solutions width=0.95}
Two Lipschitz solutions of $u_t + \frac12 (u_x)^2 = 0$ almost everywhere with the data $0$. (a) In the $(x, t)$ plane, $v = \min(0, |x| - \frac t2)$ is negative in the shaded wedge $|x| < \frac t2$. The thin lines are characteristics, and the numbers are the slopes $v_x$. (b) The graphs at the time $t = 2$. The Hopf-Lax solution is $0$. The graph of $v$ has a corner at $x = 0$ that points down.
:::

Compare the corners. The solution $-|x| - \frac t2$ has a corner that points up, and the characteristics run into it from both sides. The corner of $v$ points down. Characteristics leave it, and nothing in the data prescribes what they carry. The next condition forbids such corners.

::: definition def:phj-semiconcave (Semiconcave function)
A continuous function $f \colon \mathbb{R}^n \to \mathbb{R}$ is **semiconcave** with the constant $C \ge 0$ if
$$ f(x + z) - 2f(x) + f(x - z) \le C|z|^2 \qquad \text{for all } x, z \in \mathbb{R}^n . $$ {#eq:phj-semiconcave}
:::

::: lean def:phj-semiconcave
:::

If $f$ is of class $C^2$, this means that all eigenvalues of $D^2f$ are at most $C$. A corner that points up is allowed, and $-|x|$ has the constant $0$. The function $|x|$ is not semiconcave, since at $x = 0$ the left side is $2|z|$.

We need more from $H$. A function $H \in C^2(\mathbb{R}^n)$ is [uniformly convex]{.idx} with the constant $\theta > 0$ if $w \cdot D^2H(p)w \ge \theta|w|^2$ for all $p, w \in \mathbb{R}^n$. Then $H(p) \ge H(0) + DH(0) \cdot p + \frac\theta2 |p|^2$ by Taylor's formula, so $H$ is convex and superlinear.

::: proposition prop:phj-semiconcave (The Hopf-Lax solution is semiconcave) {lean="none: needs the Hopf-Lax formula with a uniformly convex Hamiltonian, which Mathlib does not have"}
Let $H \in C^2(\mathbb{R}^n)$ be uniformly convex with the constant $\theta$, let $g$ be Lipschitz, and let $u$ be the function @eq:phj-hopf-lax. Then for $t > 0$ the function $u(\cdot, t)$ is semiconcave with the constant $\frac{1}{\theta t}$.
:::

::: proof
Let $\bar p = \frac12 (p_1 + p_2)$. Taylor's formula at $\bar p$ gives $H(p_i) \ge H(\bar p) + DH(\bar p) \cdot (p_i - \bar p) + \frac\theta2 |p_i - \bar p|^2$. The mean of the two inequalities is
$$ H(\bar p) \le \tfrac12 H(p_1) + \tfrac12 H(p_2) - \tfrac\theta8 |p_1 - p_2|^2 . $$ {#eq:phj-midpoint}
Now let $q_1, q_2 \in \mathbb{R}^n$ and $\bar q = \frac12 (q_1 + q_2)$, and let $p_i$ be a maximum point for $L(q_i)$. Since $p_1 \cdot q_1 + p_2 \cdot q_2 = 2\bar p \cdot \bar q + \frac12 (p_1 - p_2) \cdot (q_1 - q_2)$,
$$ \begin{aligned} \tfrac12 L(q_1) + \tfrac12 L(q_2) &= \tfrac12 (p_1 \cdot q_1 + p_2 \cdot q_2) - \tfrac12 H(p_1) - \tfrac12 H(p_2) \\ &\le \bar p \cdot \bar q - H(\bar p) + \tfrac14 (p_1 - p_2) \cdot (q_1 - q_2) - \tfrac\theta8 |p_1 - p_2|^2 \\ &\le L(\bar q) + \tfrac{1}{8\theta} |q_1 - q_2|^2 . \end{aligned} $$
The last step uses $\frac14 ab \le \frac\theta8 a^2 + \frac{1}{8\theta} b^2$.

Let $y$ be a minimum point for $u(x, t)$. We use the same $y$ for $x + z$ and $x - z$, with $q_1 = \frac{x + z - y}{t}$, $q_2 = \frac{x - z - y}{t}$ and $\bar q = \frac{x - y}{t}$:
$$ u(x + z, t) - 2u(x, t) + u(x - z, t) \le t \big( L(q_1) - 2L(\bar q) + L(q_2) \big) \le \frac{t}{4\theta} \Big| \frac{2z}{t} \Big|^2 = \frac{|z|^2}{\theta t} . $$
:::

The constant is sharp: for $H = \frac12 p^2$ and $g = |x|$ we found $u = \frac{x^2}{2t}$ near $x = 0$, with $u_{xx} = \frac1t$. It does not depend on $g$.

::: theorem thm:phj-unique (Uniqueness) {lean="none: needs the Hopf-Lax formula and the semiconcavity estimate, which Mathlib does not have"}
Let $H \in C^2(\mathbb{R}^n)$ be uniformly convex, and let $g \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz. Then there is exactly one Lipschitz function $u$ on $\mathbb{R}^n \times [0, \infty)$ with these three properties:

1. $u(x, 0) = g(x)$ for all $x$;
2. $u_t + H(\nabla u) = 0$ at almost every point of $\mathbb{R}^n \times (0, \infty)$;
3. there is a $C$ such that $u(\cdot, t)$ is semiconcave with the constant $C(1 + \frac1t)$ for each $t > 0$.

It is the function @eq:phj-hopf-lax.
:::

::: proof
The function @eq:phj-hopf-lax has these properties, by @thm:phj-hopf-lax, @prop:phj-rademacher and @prop:phj-semiconcave. Now let $u$ and $v$ be two functions with the properties, with a common Lipschitz constant $K$ and a common $C$ in property 3. Let $w = u - v$. It satisfies a linear transport equation whose coefficient has a divergence that is bounded from above. This bound controls an integral of $w$ over a cone.

Step 1: a linear equation for $w$. At almost every point $u$ and $v$ are differentiable and satisfy the equation. There
$$ w_t = -\big( H(\nabla u) - H(\nabla v) \big) = -b \cdot \nabla w , \qquad b = \int_0^1 DH\big( r\nabla u + (1 - r)\nabla v \big) \, dr , $$
because the derivative of $H(r\nabla u + (1 - r)\nabla v)$ in $r$ is $DH(\dots) \cdot \nabla w$. Since $|\nabla u|, |\nabla v| \le K$, we have $|b| \le R$ with $R = 1 + \max_{|p| \le K} |DH(p)|$.

Step 2: smoothing. Let $\varphi_\varepsilon$ be a mollifier in $x$, and let $u^\varepsilon(x, t) = \int \varphi_\varepsilon(y)u(x - y, t) \, dy$. For $t > 0$ this has the following properties, and $v^\varepsilon$ has them too.

- $u^\varepsilon$ is smooth in $x$, with $|\nabla u^\varepsilon| \le K$. Its derivatives in $x$ are continuous in $(x, t)$, since they can be put on $\varphi_\varepsilon$.
- $D^2u^\varepsilon \le C(1 + \frac1t)I$, in the sense that all eigenvalues are at most this number. In fact @eq:phj-semiconcave for $u(\cdot, t)$ is inherited by the mean $u^\varepsilon(\cdot, t)$ with the same constant. Semiconcavity enters here.
- For almost every $t$, $\nabla u^\varepsilon(x, t) \to \nabla u(x, t)$ for almost every $x$ as $\varepsilon \to 0$. By Fubini's theorem $u$ is, for almost every $t$, differentiable at $(x, t)$ for almost every $x$. For such a $t$ the difference quotients of $u(\cdot, t)$ are bounded by $K$, so dominated convergence gives $\nabla u^\varepsilon = \varphi_\varepsilon * \nabla u$. This tends to $\nabla u$ at each Lebesgue point, so almost everywhere (@prop:ldiff-approximate-identity).

Let $b_\varepsilon = \int_0^1 DH(r\nabla u^\varepsilon + (1 - r)\nabla v^\varepsilon) \, dr$. Then $|b_\varepsilon| \le R$, and $b_\varepsilon \to b$ wherever both gradients converge, since $DH$ is continuous and bounded for $|p| \le K$. Because $H$ is of class $C^2$, we may differentiate under the integral (@lem:li-differentiate-under):
$$ \operatorname{div} b_\varepsilon = \int_0^1 \operatorname{tr}(AM) \, dr , \qquad A = D^2H(r\nabla u^\varepsilon + (1 - r)\nabla v^\varepsilon) , \quad M = rD^2u^\varepsilon + (1 - r)D^2v^\varepsilon . $$
Let $m = C(1 + \frac1t)$. The matrices $A$ and $mI - M$ have no negative eigenvalues: $A$ because $H$ is convex, and $mI - M$ by the bound above. The trace of a product of two such matrices is not negative. So $\operatorname{tr}(AM) \le m\operatorname{tr}A \le mn\Lambda$, where $\Lambda$ is the largest eigenvalue of $D^2H(p)$ for $|p| \le K$. It is finite because $H$ is of class $C^2$. With $C_1 = Cn\Lambda$ we have
$$ \operatorname{div} b_\varepsilon \le C_1 \big( 1 + \tfrac1t \big) . $$ {#eq:phj-divergence}

Step 3: an integral over a cone. Let $\phi \in C^1(\mathbb{R})$ with $\phi \ge 0$, and let $W = \phi(w)$. It is Lipschitz on bounded sets, and by the chain rule $W_t + b \cdot \nabla W = 0$ almost everywhere. Fix $x_0$ and $t_0 > 0$. The weight $\psi(x, t) = \max( 0, R(t_0 - t) - |x - x_0| )$ vanishes outside the cone $|x - x_0| < R(t_0 - t)$. It is Lipschitz, and inside the cone $\psi_t = -R$ and $|\nabla\psi| = 1$ for $x \ne x_0$. So $\psi_t + R|\nabla\psi| = 0$ almost everywhere. Let $e(t) = \int \psi(x, t)W(x, t) \, dx$ for $0 \le t \le t_0$. The function $\psi W$ is Lipschitz and vanishes outside a bounded set. So $e$ is Lipschitz. For almost every $t$ the difference quotients of $\psi W$ in $t$ converge for almost every $x$, and they are bounded, so by dominated convergence $e'(t) = \int (\psi_tW + \psi W_t) \, dx$. We insert $W_t = -b_\varepsilon \cdot \nabla W + (b_\varepsilon - b) \cdot \nabla W$. For fixed $t$ the Lipschitz function $\psi Wb_\varepsilon$ has compact support, so the integral of its divergence is $0$: integrate each term first along its own variable and use @thm:ldiff-ftc. Hence $-\int \psi b_\varepsilon \cdot \nabla W = \int W(\psi \operatorname{div} b_\varepsilon + b_\varepsilon \cdot \nabla\psi)$ and
$$ e'(t) = \int W(\psi_t + b_\varepsilon \cdot \nabla\psi) \, dx + \int \psi W \operatorname{div} b_\varepsilon \, dx + \int \psi (b_\varepsilon - b) \cdot \nabla W \, dx . $$
The first integral is at most $\int W(\psi_t + R|\nabla\psi|) = 0$, since $W \ge 0$. The second is at most $C_1(1 + \frac1t)e(t)$ by @eq:phj-divergence, since $\psi W \ge 0$.

Step 4: the limit $\varepsilon \to 0$. For almost every $t$ the third integral tends to $0$ as $\varepsilon \to 0$, by dominated convergence. The integrand tends to $0$ for almost every $x$, and its absolute value is at most $2R \, \psi|\nabla W|$, a bounded function with bounded support. The other terms no longer contain $\varepsilon$. So
$$ e'(t) \le C_1 \big( 1 + \tfrac1t \big) e(t) \qquad \text{for almost every } t \in (0, t_0) . $$ {#eq:phj-gronwall}

Step 5: $w = 0$. The factor $\frac1t$ is not integrable at $0$, so we need $e = 0$ for small $t$. Since $w(x, 0) = 0$ and $w$ has the Lipschitz constant $2K$, $|w(x, t)| \le 2Kt$. Let $0 < \sigma < t_0$ and take $\phi(w) = \max(0, |w| - 2K\sigma)^2$. Then $W = 0$ for $t \le \sigma$, and $e(\sigma) = 0$. For $\sigma \le t \le t_0$ let $c = C_1(1 + \frac1\sigma)$. By @eq:phj-gronwall the Lipschitz function $e^{-ct}e(t)$ has a derivative at most $0$ almost everywhere, so it does not grow, and $e(t) \le 0$. Therefore $W = 0$ in the cone, that is $|w| \le 2K\sigma$ there. This holds for every small $\sigma$, so $w = 0$ in the cone. The point $(x_0, t_0)$ was arbitrary, and the cones cover $\mathbb{R}^n \times (0, \infty)$.
:::

The hypotheses on $H$ have separate tasks. The bound $\theta$ from below on $D^2H$ gives the semiconcave solution. For the comparison of two such solutions, $D^2H \ge 0$ and the bound $\Lambda$ from above are enough. For $H$ that is not convex, Crandall and Lions defined viscosity solutions [@crandalllions1983]. N17 presents them.

The problem @eq:phj-cauchy is now well posed in the sense of @def:pcl-well-posed. For bounded Lipschitz data there is exactly one solution of this class, and it depends continuously on $g$ in the distance $\sup |g - g_1|$ (@exr:phj-stability).

::: check chk:phj-uniqueness
1. Is $\min(x, -2x)$ semiconcave on $\mathbb{R}$? Is $\cos x$? Give constants.
2. At which points does $v$ of @ex:phj-two-solutions violate @eq:phj-semiconcave for every $C$?
:::
