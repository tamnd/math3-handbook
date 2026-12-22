---
title: The Cauchy problem
---

From now on one variable is the time. Let $H \colon \mathbb{R}^n \to \mathbb{R}$ and $g \colon \mathbb{R}^n \to \mathbb{R}$ be given. The **Cauchy problem for the Hamilton-Jacobi equation** is
$$ u_t + H(\nabla u) = 0 \quad \text{in } \mathbb{R}^n \times (0, \infty) , \qquad u(x, 0) = g(x) . $$ {#eq:phj-cauchy}
The function $H$ is called the Hamiltonian. The name Hamilton-Jacobi equation comes from mechanics, where $H$ is an energy and also depends on $x$. The word solution will need a definition, and @sec:phj-uniqueness gives one. In this section solutions are smooth.

A front gives an example. Let the graph of $u(\cdot, t)$ be a front above the plane that moves down with the speed $1$ along its normal. While the front moves by $dt$ along the normal, its height above a fixed $x$ falls by $\sqrt{1 + |\nabla u|^2} \, dt$. So $u_t + \sqrt{1 + |\nabla u|^2} = 0$. For a nearly flat front we may replace $\sqrt{1 + |p|^2}$ by $1 + \frac12 |p|^2$. Then $u + t$ satisfies the equation with $H(p) = \frac12 |p|^2$, the main example of this chapter.

## Hamilton's equations

Let first $H = H(p, x)$ be of class $C^2$ and depend on $x$ too. The equation is @eq:phj-general in the $n + 1$ variables $(x, t)$ with $F = p_t + H(p, x)$, where $p_t$ stands for the slope $u_t$. The system @eq:phj-system contains $t' = 1$, so we use $t$ as the parameter. The other equations are
$$ x' = D_pH(p, x) , \qquad p' = -D_xH(p, x) , \qquad z' = p \cdot D_pH(p, x) - H(p, x) . $$ {#eq:phj-hamilton}
For $z'$ we used $p_t = -H$. The first two are Hamilton's equations of mechanics, with the positions $x$ and the momenta $p$. They form a closed system. The value $z = u$ is then an integral along the path.

In the problem @eq:phj-cauchy, $H$ does not depend on $x$. So $p$ is constant along each characteristic, and $x' = DH(p)$ is constant too. The characteristic that starts at $\xi$ has $p = \nabla g(\xi)$, and
$$ x = X(\xi, t) = \xi + tDH(\nabla g(\xi)) , \qquad u = g(\xi) + t \big( p \cdot DH(p) - H(p) \big) . $$ {#eq:phj-lines}
Again the characteristics are straight lines. They carry the slope $\nabla u$ unchanged, and the value $u$ changes along them at a constant rate.

::: proposition prop:phj-smooth (The smooth solution)
Let $H, g \in C^2(\mathbb{R}^n)$, let $V = DH \circ \nabla g$, and suppose that $\lVert DV(\xi) \rVert \le M$ for all $\xi \in \mathbb{R}^n$, with $M > 0$. Then @eq:phj-cauchy has exactly one solution of class $C^2$ on $\mathbb{R}^n \times [0, \frac1M)$. It is given by @eq:phj-lines.
:::

::: proof
Existence. Let $0 \le t < \frac1M$. The map $V$ is Lipschitz with the constant $M$ (@cor:chain-convex-lipschitz). For each $x$ the map $\xi \mapsto x - tV(\xi)$ is a contraction of $\mathbb{R}^n$, and it has exactly one fixed point (@thm:cmap-banach). So $X(\cdot, t)$ is a bijection of $\mathbb{R}^n$. Its derivative $I + tDV$ is invertible, since $|tDV w| \le tM|w| < |w|$ for $w \ne 0$. By @thm:inverse-function, applied to $(\xi, t) \mapsto (X(\xi, t), t)$, the inverse $\xi(x, t)$ is of class $C^1$, also at $t = 0$, because the same argument works for $-\frac1M < t < 0$.

Let $p = \nabla g(\xi)$ and $Z(\xi, t) = g(\xi) + t(p \cdot DH(p) - H(p))$, and let $u(x, t) = Z(\xi(x, t), t)$. We differentiate $u(X, t) = Z$ in $\xi_j$. Since $\partial_j H(p) = DH(p) \cdot \partial_j p$, two terms cancel:
$$ \nabla u \cdot \partial_j X = p_j + t \big( \partial_j p \cdot DH(p) + p \cdot \partial_j V - \partial_j p \cdot DH(p) \big) = p_j + tp \cdot \partial_j V = p \cdot \partial_j X . $$
The vectors $\partial_j X$ are a basis, so $\nabla u = p = \nabla g(\xi(x, t))$. The derivative in $t$ gives $u_t + \nabla u \cdot V = p \cdot DH(p) - H(p)$, so $u_t = -H(p) = -H(\nabla u)$. Both derivatives are of class $C^1$, so $u$ is of class $C^2$, and $u(x, 0) = g(x)$.

Uniqueness. Let $v$ be a $C^2$ solution on $\mathbb{R}^n \times [0, \frac1M)$. The field $DH(\nabla v)$ is of class $C^1$. Let $x(t)$ solve $x' = DH(\nabla v(x, t))$ with $x(0) = \xi$. As in @prop:phj-characteristics, $\nabla v(x(t), t)$ is constant, equal to $\nabla g(\xi)$. So $x(t) = X(\xi, t)$ as long as it exists. It is bounded on bounded intervals of time, so it exists on $[0, \frac1M)$. Then $\frac{d}{dt}v(x(t), t) = p \cdot DH(p) - H(p)$ and $v(X(\xi, t), t) = Z(\xi, t)$. Since $X(\cdot, t)$ is onto, $v = u$.
:::

## The end of the smooth solution

In one space dimension the exact time is known already. Let $u$ be of class $C^2$ and let $w = u_x$. The derivative of the equation $u_t + H(u_x) = 0$ in $x$ is
$$ w_t + H'(w)w_x = 0 , \qquad w(x, 0) = g'(x) . $$ {#eq:phj-slope}
This is the equation of @thm:pfo-breaking with $a = H'$. So a $C^2$ solution exists on $\mathbb{R} \times [0, T)$ with $T = -1/\inf (H' \circ g')'$ if this infimum is negative and finite, and not on a longer interval.

::: example ex:phj-arctan (A corner that forms)
Let $H(p) = \frac12 p^2$ and $g(x) = \arctan x$. Then $w = u_x$ solves $w_t + ww_x = 0$ with $w(x, 0) = \frac{1}{1 + x^2}$. We know from Chapter 2 that $T = \frac{8}{3\sqrt3} = 1.5396$. By @eq:phj-lines
$$ x = \xi + \frac{t}{1 + \xi^2} , \qquad u = \arctan \xi + \frac{t}{2(1 + \xi^2)^2} . $$
At the time $T$ the second derivative $u_{xx} = w_x$ becomes unbounded, while $u$ and $u_x$ stay bounded: $0 < u_x \le 1$. After $T$ some points $x$ are reached by three characteristics with three values of $u$.
:::

The values do not become infinite, so one may hope to continue $u$ as a continuous function with corners. The two next examples show what a corner can do. We state them here as facts to check. @sec:phj-hopf-lax derives the formulas.

::: example ex:phj-corners (Two corners in the data)
Let $n = 1$ and $H(p) = \frac12 p^2$. For the data $g(x) = |x|$ let
$$ u(x, t) = \begin{cases} |x| - \frac t2 , & |x| \ge t , \\ \frac{x^2}{2t} , & |x| \le t . \end{cases} $$ {#eq:phj-ramp}
For $|x| > t$ we have $u_t = -\frac12$ and $u_x = \pm 1$. For $|x| < t$ we have $u_t = -\frac{x^2}{2t^2}$ and $u_x = \frac xt$. So the equation holds in both regions. On the lines $|x| = t$ the values and the slopes agree, so $u$ is of class $C^1$ for $t > 0$. The corner of the data disappears at once.

For the data $g(x) = -|x|$ let
$$ u(x, t) = -|x| - \tfrac t2 . $$ {#eq:phj-corner}
The equation holds for $x \ne 0$. The corner at $x = 0$ stays for all times. @fig:phj-corner shows both solutions.
:::

::: figure fig:phj-corner {fig=n9-phj-corner width=0.95}
Two solutions of $u_t + \frac12 (u_x)^2 = 0$ at the times $t = 0, 1, 2$. (a) The data $g = |x|$, with a corner that points down. For $t > 0$ it is replaced by the parabola $\frac{x^2}{2t}$ on $|x| \le t$. (b) The data $g = -|x|$, with a corner that points up. It stays, and the graph moves down with the speed $\frac12$.
:::

The characteristics explain the difference. For $g = |x|$ they start with the speed $u_x = -1$ on the left and $1$ on the right. They leave an empty region $|x| < t$, which the lines $x = pt$ with $|p| \le 1$ fill. For $g = -|x|$ they run toward each other and end at the corner.

::: check chk:phj-hamilton
1. Write Hamilton's equations for $H(p, x) = \frac12 p^2 + x$ with $n = 1$, and solve them.
2. Let $H(p) = \frac12 p^2$ and let $g \in C^2(\mathbb{R})$ be convex with bounded $g''$. For how long does the smooth solution exist?
3. Use @eq:phj-lines to solve @eq:phj-cauchy for $g(x) = b \cdot x$ with a fixed vector $b$.
:::
