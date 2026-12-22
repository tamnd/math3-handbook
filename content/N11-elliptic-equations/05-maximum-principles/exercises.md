---
title: Exercises
---

$U$ is a nonempty open subset of $\mathbb{R}^n$, and $L$ is the operator @eq:emx-operator. If nothing else is said, solutions are of class $C^2$ on $U$ and continuous on $\bar U$.

::: exercise exr:emx-ellipse {level=1}
Let $U$ be the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} < 1$. Find the solution of $-\Delta u = 1$ in $U$ with $u = 0$ on $\partial U$, and its largest value. What is the limit for $a \to \infty$ and fixed $b$?
:::

::: exercise exr:emx-signs {level=1}
Let $U$ be the unit ball in $\mathbb{R}^n$, and let $u$ be a solution with $u = 0$ on $\partial U$. For which of these equations does @thm:emx-weak give $u = 0$?

1. $-\Delta u + 3u = 0$
2. $\Delta u + u = 0$
3. $-\Delta u + x_1 u = 0$
4. $\Delta u - |x|^2 u = 0$
5. $-\Delta u + u^3 = 0$

For the others, use @exr:emx-narrow.
:::

::: exercise exr:emx-not-unique {level=1}
Give two solutions of $-\Delta u - u = 0$ with $u = 0$ on $\partial U$, first in a square in the plane and then in a ball in $\mathbb{R}^3$. For the ball try $\frac{\sin |x|}{|x|}$.
:::

::: exercise exr:emx-two-domains {level=1}
Let $V \subset U$ be bounded. Let $-\Delta u = 1$ in $U$ and $-\Delta v = 1$ in $V$, with $u = 0$ on $\partial U$ and $v = 0$ on $\partial V$. Show that $v \le u$ in $V$. Use this and two discs to bound $u(0)$ for the square $U = (-1, 1)^2$ from both sides.
:::

::: exercise exr:emx-narrow {level=2}
Let $U$ be bounded with $0 < x_1 < d$ in $U$. Let $A$ and $c$ be bounded, $b = 0$ and $c \ge -\gamma$ with $\gamma > 0$.

1. Let $d < \pi \sqrt{a_0 / \gamma}$. Show with a cosine that $Lu \le 0$ in $U$ and $u \le 0$ on $\partial U$ give $u \le 0$ in $U$.
2. Let $L = -\Delta - \gamma$ and $d > \pi / \sqrt \gamma$. Find a bounded $U$ in the strip $0 < x_1 < d$ for which this is false.
:::

::: exercise exr:emx-strip {level=2}
Let $S = \{ x \in \mathbb{R}^n : 0 < x_1 < d \}$ with $n \ge 2$. Let $u$ be *bounded* with $-\Delta u \le 0$ in $S$ and $u \le 0$ on $\partial S$. Show that $u \le 0$ in $S$. Use a positive harmonic function that is large where $|x|$ is large. Then show that the word bounded cannot be dropped.
:::

::: exercise exr:emx-corner {level=2}
1. Let $U = \{ x_1 > 0, x_2 > 0, |x| < 1 \}$ and $u = -x_1 x_2$. Then $u$ is harmonic with $u < u(0)$ in $U$. Show that @eq:emx-hopf fails at $x_0 = 0$ for every unit vector $\nu$ such that $-t\nu \in U$ for small $t > 0$.
2. Do the same for a sector with the angle $\omega \in (0, 2\pi)$ and a function $-r^\alpha \sin \alpha \theta$. For which $\omega$ is the limit in @eq:emx-hopf positive?
:::

::: exercise exr:emx-cubic {level=2}
Let $U$ be bounded, and let $f$ be bounded on $U$ and $g$ continuous on $\partial U$. Show that the problem $-\Delta u + u^3 = f$ in $U$, $u = g$ on $\partial U$ has at most one solution. Show also that $|u| \le \max \big( \max |g|, \, \sup |f|^{1/3} \big)$. Why can this bound be true without the size of $U$?
:::

::: exercise exr:emx-large-drift {level=2}
Let $U$ be bounded with $|x_1| < R$ in $U$. Let $|b| \le \beta$ with $\beta > 0$, and let $-\Delta u + b \cdot \nabla u = f$ in $U$ with $u = 0$ on $\partial U$ and $|f| \le 1$.

1. Use a multiple of $e^{kR} - e^{k x_1}$ with $k = 2 \beta$ to show $|u| \le \frac{1}{2\beta^2} ( e^{4\beta R} - 1 )$.
2. Suppose that $b_1 \ge \beta_1 > 0$ in $U$. Show that $|u| \le \frac{2R}{\beta_1}$. Compare with @ex:emx-outward.
:::

::: exercise exr:emx-touching {level=3}
Let $U$ be connected.

1. Let $u \ge 0$ with $Lu \ge 0$, bounded coefficients and $c$ of any sign, and let $u(x_1) = 0$ for some $x_1 \in U$. Deduce $u = 0$ from the case $c \ge 0$ of @thm:emx-strong alone.
2. Let $f(x, s, p)$ be of class $C^1$ on $U \times \mathbb{R} \times \mathbb{R}^n$, and let $u \le v$ be two solutions of $-\Delta u = f(x, u, \nabla u)$. Show that $u = v$, or $u < v$ in $U$.
3. Let $n = 1$. Which theorem on ordinary differential equations gives part 2, and even more?
:::

::: exercise exr:emx-convex-direction {level=3}
Let $U$ be bounded, symmetric in the plane $x_1 = 0$ and convex in the direction $x_1$: with two points $x, y$ that differ only in the first coordinate, $U$ contains the segment between them. Let $f$ be Lipschitz on bounded intervals. Let $u$ be of class $C^2$ on $\bar U$ with $-\Delta u = f(u)$ and $u > 0$ in $U$, and $u = 0$ on $\partial U$. Show that $u$ is symmetric in $x_1$, and that $\partial_1 u < 0$ for $x_1 > 0$. Which steps of the proof of @thm:emx-moving-planes change? The caps need not be connected.
:::

::: exercise exr:emx-serrin {level=3}
Let $U$ be bounded and connected with a boundary of class $C^2$. Let $u$ be of class $C^2$ on $\bar U$ with $-\Delta u = 1$ in $U$, $u = 0$ and $\partial_\nu u = -\kappa$ on $\partial U$, where $\kappa$ is a constant. Serrin proved that $U$ is a ball. Move the plane $x_1 = \lambda$ from the right. You may use this fact: the mirror image $\Sigma_\lambda'$ of the cap $\Sigma_\lambda = U \cap \{ x_1 > \lambda \}$ stays in $U$ until, for the first time at some $\lambda^*$, (a) $\bar \Sigma_{\lambda^*}'$ touches $\partial U$ at a point with $x_1 < \lambda^*$, or (b) the plane is orthogonal to $\partial U$ at some point.

1. Let $w(x) = u(x^{\lambda^*}) - u(x)$ in the cap. Show that $w$ is harmonic and $w \ge 0$. In each component of the cap $w > 0$ or $w = 0$.
2. Show with Hopf's lemma that in case (a) $w = 0$ in some component.
3. In case (b) let the point be $0$, $\lambda^* = 0$, and let $U$ be $\{ x_n > \psi(x') \}$ near $0$ with $\nabla \psi(0) = 0$. Show that all derivatives of $w$ of the first and second order are $0$ at $0$. If $w > 0$ in the component at $0$, compare $w$ with $x_1 \big( e^{-k|x - y|^2} - e^{-kr^2} \big)$ in half of a ring, $y = r e_n$, and find $w(t, 0, \dots, 0, t) \ge \varepsilon t^2$ with $\varepsilon > 0$. This is a contradiction.
4. Conclude that $U$ is symmetric in the plane $x_1 = \lambda^*$, and then that $U$ is a ball.
:::

::: exercise exr:emx-logistic-unique {level=3}
Let $U$ be bounded and connected, and let $\mu > \lambda_1$.

1. Show that @eq:emx-logistic has only one weak solution $u \ge 0$, $u \ne 0$. First compare a solution with $u_{\max}$ from @thm:emx-iteration for the pair $0$, $1$. Then test the equation of each with the other.
2. Let $u_\mu$ be this solution. Show that $\int_U u_\mu \varphi_1 \, dx \le \big( 1 - \frac{\lambda_1}{\mu} \big) \int_U \varphi_1 \, dx$. What happens for $\mu \to \lambda_1$?
:::

::: exercise exr:emx-cube {level=3}
Let $Q = \{ |x_i| < d, \ i = 1, \dots, n \}$, and let $-\Delta u = f$ in $Q$ with $|u| \le M$ and $|f| \le F$. Show that
$$ |\partial_n u(0)| \le \frac{n}{d} \, M + \frac d2 \, F . $$
Consider $\varphi(x) = \frac12 \big( u(x', x_n) - u(x', -x_n) \big)$ in the half $x_n > 0$ of the cube. Compare it with $\frac{M}{d^2} \big( |x'|^2 + x_n ( nd - (n-1) x_n ) \big) + \frac F2 x_n (d - x_n)$.
:::

::: exercise exr:emx-gidas {level=4 source=gidas1979}
The paper of Gidas, Ni and Nirenberg treats more than balls. Let $f$ be Lipschitz on bounded intervals.

1. Let $A = \{ \rho < |x| < R \}$, and let $u$ be of class $C^2$ on $\bar A$ with $-\Delta u = f(u)$ and $u > 0$ in $A$, and $u = 0$ for $|x| = R$. Nothing is assumed for $|x| = \rho$. Show that the radial derivative of $u$ is negative for $\frac{\rho + R}2 \le |x| < R$. Where does the solution in @fig:emx-annulus (b) have its maximum?
2. Let $f(r, s)$ be continuous, decreasing in $r$ in the weak sense, and Lipschitz in $s$ with one constant for all $r \in [0, R]$ and $s$ in a bounded interval. Prove @thm:emx-moving-planes for $-\Delta u = f(|x|, u)$.
:::

::: exercise exr:emx-sliding {level=4 source=berestyckinirenberg1991}
Berestycki and Nirenberg also slide a function in place of reflecting it. Let $\omega \subset \mathbb{R}^{n-1}$ be bounded, open and connected, and $U = (-a, a) \times \omega$. Let $f$ be Lipschitz on $[-1, 1]$. Let $u$ and $v$ be of class $C^2$ on $\bar U$ with $-\Delta u = f(u)$, $-\Delta v = f(v)$ and $-1 < u, v < 1$ in $U$, and with the same boundary values: $-1$ for $x_1 = -a$, $1$ for $x_1 = a$, and on $(-a, a) \times \partial \omega$ a function that increases with $x_1$ in the weak sense.

1. For $0 < \tau < 2a$ let $w_\tau(x) = u(x + \tau e_1) - v(x)$ on $(-a, a - \tau) \times \omega$. Show that $w_\tau \ge 0$ for all $\tau$. Start with $\tau$ near $2a$.
2. Conclude that $u = v$, and that $u(x_1, y)$ increases strictly with $x_1$.
:::

::: exercise exr:emx-first-mu {level=2 compute=true}
Run the monotone iteration for $-\Delta u = \mu u (1 - u)$ from the supersolution $1$ with $K = \mu$, on the interval $(0, 1)$ and on the unit square. For small $\mu$ the iterates go to $0$. Find by bisection the first $\mu$ for which they do not. The functions `Interval`, `Square` and `FirstMu` of `examples/N11/maximum` do this. Compare with $\lambda_1$ of the domain and of the grid. The program stops when the maximum is below $0.001$. By how much does this change the answer?
:::

::: exercise exr:emx-lean-maximum {level=2 lean=true}
Prove in Lean: if $u$ is of class $C^2$ on $(0, 1)$ with $-u'' < 0$ there, then $u$ has no local maximum in $(0, 1)$. Use the second derivative test of Mathlib for a local *minimum*.
:::

## Talk about it

- A thin plate loses heat to the air, and a compost heap makes heat. Say in words what the sign of $c$ means for the warmest point of each.
- Which proofs of this chapter look at one point, and which look at a set of positive measure? Which properties of $u$ does each kind need?
- "The problem is symmetric, so the solution is symmetric." Give an example where this is false, and say what @thm:emx-moving-planes adds.
- Project: fill a square with grid points, fix the values at the boundary, and replace each inner value by the mean of its four neighbors, again and again, by hand or in a spreadsheet. Start once from below and once from above. When do the two tables agree to two digits?
