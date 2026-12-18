---
title: Strange attractors
---

The solutions of @fig:chao-opening separate, but they stay on one bounded set. Such sets are found by a trapping region, as in N4 (@def:pbt-trapping), now with the requirement that the region is mapped into its own interior.

::: definition def:chao-attracting-set (Attracting set)
Let $f$ be a continuous map of $\mathbb{R}^d$. A compact set $K$ with $f(K)$ in the interior of $K$ is a trapping region of $f$, and
$$ \Lambda = \bigcap_{n \ge 0} f^n(K) $$
is the **attracting set** of $K$. For a flow $\varphi_t$, the trapping region needs $\varphi_t(K)$ in the interior of $K$ for all $t > 0$, and $\Lambda = \bigcap_{t \ge 0} \varphi_t(K)$.
:::

The sets $f^n(K)$ are compact, nonempty and nested, so $\Lambda$ is compact and nonempty. It is invariant: $f(\Lambda) \subseteq \Lambda$ at once, and each $y \in \Lambda$ is $f(x_n)$ with $x_n \in f^n(K)$, so a limit point $x$ of the $x_n$ lies in $\Lambda$ with $f(x) = y$. It attracts every orbit from $K$: a subsequence of $f^n(x)$ that stayed at the distance $\varepsilon$ from $\Lambda$ would have a limit point in every $f^m(K)$, hence in $\Lambda$. An attracting set can be as simple as an attracting fixed point. It is a **strange attractor** if it carries a dense orbit with a positive Lyapunov exponent. The name is from Ruelle and Takens [@ruelle1971], who proposed such sets as a model of turbulence.

The **Lorenz system** is
$$ x' = \sigma (y - x) , \qquad y' = \rho x - y - x z , \qquad z' = x y - \beta z , $$
@eq:dep-lorenz of N4, with $\sigma = 10$, $\rho = 28$ and $\beta = \frac83$ unless we say otherwise.

::: proposition prop:chao-lorenz-trapping (A trapping region of the Lorenz system)
Let $\sigma, \rho, \beta > 0$, and let $V(x, y, z) = x^2 + y^2 + (z - \sigma - \rho)^2$. There is a $c > 0$ such that $U = \{ V \le c \}$ is a trapping region of the Lorenz system. Its attracting set $\Lambda$ has volume $0$.
:::

::: proof
By @prop:dep-lorenz-bounded,
$$ \frac{d}{dt} V = -2 \bigl( \sigma x^2 + y^2 + \beta z^2 - \beta (\sigma + \rho) z \bigr) , $$
which is negative outside the ellipsoid $E = \{ \sigma x^2 + y^2 + \beta (z - \frac{\sigma + \rho}{2})^2 \le \frac{\beta}{4} (\sigma + \rho)^2 \}$. Let $c$ be larger than the maximum of $V$ on $E$. On the surface $V = c$, outside $E$, the derivative of $V$ is negative. So a solution that starts in $U$ cannot reach $V = c$ at a time $t > 0$, since $V$ would have to increase up to that time. Hence $\varphi_t(U)$ lies in the interior $\{ V < c \}$ for $t > 0$. The divergence of the vector field is $-(\sigma + 1 + \beta)$, so Liouville's formula gives $\operatorname{vol} \varphi_t(U) = e^{-(\sigma + 1 + \beta) t} \operatorname{vol} U$. The set $\Lambda$ lies in every $\varphi_t(U)$, so its volume is $0$.
:::

For the standard values the volume shrinks by the factor $e^{-41/3}$ in each unit of time, and yet @fig:chao-opening shows a positive exponent on $\Lambda$. The set is flat in one direction and stretched in another. Lorenz found a way to see the stretching in one variable. He recorded the successive maxima $z_1, z_2, \ldots$ of $z(t)$ along a solution and plotted $z_{n+1}$ against $z_n$. @fig:chao-lorenz-map shows the result: the points lie on a thin curve, the graph of a map like the tent map.

::: figure fig:chao-lorenz-map {fig=n10-chao-lorenz-map panels=1 width=0.55}
The Lorenz map: the first $400$ of the $800$ pairs $(z_n, z_{n+1})$ of successive maxima of $z(t)$ on the solution from $(1, 1, 1)$ for $20 < t \le 620$. All $800$ pairs lie on a thin curve with its peak near $(38.6, 46.3)$, between the values $31.1$ and $46.3$. Lines fitted to its two sides have the slopes $1.48$ and $-1.51$. The diagonal is dashed.
:::

Both sides of the curve are steeper than $1$. So, like the tent map, the Lorenz map stretches every small interval, and all its cycles repel. Lorenz used this to argue that the solutions on the attractor are not periodic [@lorenz1963]. The argument is not a proof: the curve has a small width, and the map is defined only by the computation. It took nearly forty years to make it rigorous.

::: theorem thm:chao-tucker (Tucker)
Let $\sigma = 10$, $\rho = 28$ and $\beta = \frac83$. The Lorenz system has a trapping region that contains the origin but not the equilibria $C_\pm$. Its attracting set contains a dense orbit, and the system has sensitive dependence on initial conditions on it. The same holds for all parameters close to these.
:::

Tucker's proof [@tucker2002] uses a computer to follow sets of solutions with rigorous bounds on all errors, and a normal form near the origin, where the computer cannot follow the solutions. It answered the fourteenth of the problems that Smale posed for the new century.

Hénon looked for a map of the plane that shows the same structure with less computation. His map is
$$ H(x, y) = (1 - a x^2 + y, \, b x) , \qquad a = 1.4 , \quad b = 0.3 . $$ {#eq:chao-henon}
It folds the plane along a parabola, as the logistic map folds the interval, and it contracts areas by the factor $|\det DH| = b$. Hénon checked that $H$ maps the quadrilateral with the vertices $(-1.33, 0.42)$, $(1.32, 0.133)$, $(1.245, -0.14)$ and $(-1.06, -0.5)$ into its interior [@henon1976]. Its attracting set has area $0$. @fig:chao-henon-zoom shows it at three scales.

::: figure fig:chao-henon-zoom {fig=n10-chao-henon-zoom panels=3 width=1.0}
The Hénon attractor from $2 \cdot 10^6$ points of one orbit. (a) The whole attractor, in $[-1.5, 1.5] \times [-0.45, 0.45]$, with a box around the fixed point $(0.6314, 0.1894)$. (b) The box $[0.55, 0.70] \times [0.15, 0.21]$: six strands in three groups. (c) The box $[0.625, 0.64] \times [0.186, 0.192]$ from (b): each strand is again several strands.
:::

Across the strands the attractor looks like a Cantor set, and along them like a curve. Its Lyapunov exponents $0.4195$ and $-1.6235$ from @sec:chao-lyapunov suggest a strange attractor. Whether it is one for these values of $a$ and $b$ is not known. Chapter 9 studies the Hénon map for parameters at which a horseshoe makes its dynamics as clear as the shift.

::: check chk:chao-attractors
1. Find the attracting set of the trapping region $[-1, 1]$ of $f(x) = x/2$, and of the trapping region $[-2, 2]$ of $f(x) = 2x/(1 + x^2)$.
2. Show that $H$ is a homeomorphism of the plane, and find its inverse.
3. Why does a trapping region of a map need $f(K)$ in the interior of $K$, and not only $f(K) \subseteq K$, for the attracting set to attract the points near $K$?
:::
