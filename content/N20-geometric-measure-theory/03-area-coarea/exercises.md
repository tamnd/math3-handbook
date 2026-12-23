---
title: Exercises
---

The measure $\mathcal{H}^s$ has the constant of @def:hcov-hausdorff, and $f$ and $u$ are Lipschitz if nothing else is said.

::: exercise exr:arco-three-jacobians {level=1}
Find the Jacobian of each matrix, from a product of the matrix and its transpose and from the minors:
$$ \begin{pmatrix} 3 & 4 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 2 \\ 2 & 1 \\ 2 & -2 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} . $$
:::

::: exercise exr:arco-helix {level=1}
Find the length of the helix $\gamma(t) = (a \cos t, a \sin t, bt)$, $0 \le t \le 4\pi$, where $a > 0$. For which $b$ is it equal to $\mathcal{H}^1$ of the image?
:::

::: exercise exr:arco-cone {level=1}
Find the area of the cone $\{ (x, \frac{h}{r} |x|) : x \in \mathbb{R}^2 , |x| \le r \}$ with $r, h > 0$. Why does its tip do no harm?
:::

::: exercise exr:arco-cylinder {level=1}
Find the mean shadow of a solid cylinder of radius $r$ and height $h$ from @thm:arco-cauchy. Then find with @eq:arco-shadow the shadow in a direction that makes the angle $\varphi$ with the axis, and check the mean.
:::

::: exercise exr:arco-revolution {level=2}
Let $\rho \colon [a, b] \to [0, \infty)$ be Lipschitz. Show that the surface $\{ (\rho(z) \cos \theta, \rho(z) \sin \theta, z) \}$ has the area $2\pi \int_a^b \rho \sqrt{1 + \rho'^2} \, dz$. What is it for $\rho(z) = |z|$ on $[-1, 1]$?
:::

::: exercise exr:arco-constant {level=2}
1. Let $f \colon \mathbb{R}^m \to \mathbb{R}^N$, $1 \le m \le N$, be constant on a measurable set $E$. Deduce from the area formula that $Jf = 0$ almost everywhere on $E$.
2. Let $u(x)$ be the distance from $x$ to $[0, 1]$ on the line. Compute both sides of the area formula for $A = [-1, 2]$.
:::

::: exercise exr:arco-ball {level=2}
Let $s_n = \mathcal{H}^{n-1}(S^{n-1})$. Deduce $\omega_n = \frac{s_n}{n}$ from the coarea formula with $f(x) = |x|$. With $f(x) = x_1$ and $n \ge 2$ show $\omega_n = \omega_{n-1} \int_{-1}^1 (1 - t^2)^{(n-1)/2} \, dt$. Find $\omega_3$ and $s_3$ from $\omega_2 = \pi$.
:::

::: exercise exr:arco-riesz {level=2}
Let $B$ be the unit ball of $\mathbb{R}^m$, $u \colon B \to \mathbb{R}$ Lipschitz with $u(0) = 0$, and $M$ the graph of $u$. For which $s \ge 0$ is $\int_M |z|^{-s} \, d\mathcal{H}^m(z)$ finite? Compute it for $m = 2$ and $u(x) = |x|$.
:::

::: exercise exr:arco-critical {level=2}
Let $u \colon \mathbb{R}^2 \to \mathbb{R}$, and let $Z$ be the set of the points where $u$ is differentiable with $Du = 0$.

1. Show $\mathcal{H}^1(Z \cap \{u = t\}) = 0$ for almost every $t$.
2. The set $u(Z)$ need not have measure $0$. Let $C$ be the set of the numbers $\sum_{k \ge 1} a_k 3^{-k}$ with $a_k \in \{0, 1\}$, and let $v = \sum_k (2a_k + b_k) 4^{-k}$ at the point $\sum_k (a_k, b_k) 3^{-k}$ of $C \times C$. Extend $v$ with @thm:lipf-whitney.
:::

::: exercise exr:arco-crofton {level=2}
Let $\Gamma$ be a finite union of segments in the plane. Two of them meet in at most one point. Let $\ell$ be the total length. Show
$$ \int_{S^1} \int_{e^\perp} \mathcal{H}^0 \big( \Gamma \cap \pi_e^{-1}(q) \big) \, d\mathcal{H}^1(q) \, d\sigma(e) = 4 \ell . $$
Begin with one segment. Compare with @thm:arco-cauchy for a convex polygon. Crofton studied such mean values for lines drawn at random [@crofton1868].
:::

::: exercise exr:arco-pappus {level=2}
Let $H = \{ (\rho, z) : \rho > 0 \}$ turn around the $z$-axis of $\mathbb{R}^3$. Let $A \subset H$ be measurable with $0 < |A| < \infty$, and let $\gamma \colon [a, b] \to H$ be injective and Lipschitz with length $\ell > 0$. Show that $A$ gives a solid of volume $2\pi \bar\rho_A |A|$ and $\gamma$ a surface of area $2\pi \bar\rho_\gamma \ell$, where $\bar\rho_A$ and $\bar\rho_\gamma$ are the mean distances from the axis. Check the torus.
:::

::: exercise exr:arco-graph-two {level=2}
Let $U \subset \mathbb{R}^2$ be open and $u = (v, w) \colon U \to \mathbb{R}^2$ of class $C^1$. Express the area of the graph $\{ (x, u(x)) \} \subset \mathbb{R}^4$ by $|Dv|$, $|Dw|$ and $\det Du$. Compute it for $u(z) = z^2$ on the unit disc.
:::

::: exercise exr:arco-quartic {level=2 compute=true}
Let $u(x, y) = (x^2 - 1)^2 + y^2$. Find the lengths of the lines $u = t$ for $t = \frac14, 1, 2, 4$ with @alg:arco-level-area. Then compute them from the parametrization $x^2 = 1 + \sqrt{t} \cos s$, $y = \sqrt{t} \sin s$. Show $|Du| \le 4 \sqrt{t (1 + \sqrt{t})}$ on the line, and use it to choose $\delta$. At which level is the grid much worse, and why?
:::

::: exercise exr:arco-eilenberg-ball {level=2}
Let $1 \le k < n$, and let $f(x) = (x_1, \dots, x_k)$. Find the quotient of the left and the right side of @eq:arco-eilenberg for the unit ball of $\mathbb{R}^n$ and $s = n$. Evaluate it for $(n, k) = (2, 1)$ and $(3, 1)$. Show that it is less than $1$, and that every measurable $A$ with $0 < |A| < \infty$ has the same quotient.
:::

::: exercise exr:arco-tube-boundary {level=3}
Let $F \subset \mathbb{R}^n$ be compact and nonempty, $d(x) = d(x, F)$ and $V(r) = |\{d \le r\}|$.

1. Show $V'(r) = \mathcal{H}^{n-1}(\partial \{d \le r\})$ for almost every $r > 0$.
2. Let $F$ be finite and $P(r) = \mathcal{H}^{n-1}(\{d = r\})$. Show that $r^{1-n} P(r)$ is nonincreasing for $r > 0$.
:::

::: exercise exr:arco-superlevel {level=3}
Let $u \colon \mathbb{R}^n \to [0, \infty)$ be such that $V(t) = |\{u > t\}|$ is finite for all $t > 0$, and let $Du \ne 0$ almost everywhere on $\{u > 0\}$. Show that $V$ is absolutely continuous on each interval $[a, b]$ with $0 < a < b$, and
$$ -V'(t) = \int_{\{u = t\}} \frac{1}{|Du|} \, d\mathcal{H}^{n-1} \qquad \text{for almost every } t > 0 . $$ {#eq:arco-superlevel}
Check this for $u(x) = \max(0, 1 - |x|^2)$ in $\mathbb{R}^3$. What does $V$ do if $Du = 0$ on a level set of positive measure?
:::

::: exercise exr:arco-lean {level=3 lean=true}
Let $f$ map a measurable set $S \subset \mathbb{R}^n$ into $\mathbb{R}^n$, injective and with an injective derivative $f'(x)$ at each point of $S$. Prove in Lean with Mathlib that $\int_{f(S)} g = \int_S |\det f'(x)| \, g(f(x)) \, dx$ for $g \ge 0$, and that $S$ has measure $0$ if $f(S)$ has.
:::

::: exercise exr:arco-weyl {level=4 source=weyl1939b}
Let $M \subset \mathbb{R}^3$ be a compact embedded surface of class $C^\infty$ with a smooth unit normal field $N$. Let $K(p)$ be the determinant of $dN_p \colon T_pM \to T_pM$, and let $\varepsilon$ be a number as in @thm:vbd-tubular. Show for $0 < r < \varepsilon$
$$ |\{ x : d(x, M) \le r \}| = 2r \, \mathcal{H}^2(M) + \frac{2 r^3}{3} \int_M K \, d\mathcal{H}^2 . $$ {#eq:arco-weyl}
Check the sphere of radius $a$. What does the torus tell you about $\int K$?
:::

## Talk about it

1. Why does the area formula count points, and what would you lose if it did not?
2. The surface of a loaf of bread has a certain area. What do you do to measure it with shadows, and what if the loaf has a hole?
3. In which sense is the coarea formula Fubini's theorem?

Project: take photographs of a convex stone in $20$ random directions from far away. Estimate its area with @thm:arco-cauchy, and think of a second method to check the result.
