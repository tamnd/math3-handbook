---
title: When solutions break
---

Consider the equation
$$ u_t + a(u) \, u_x = 0 , \qquad u(x, 0) = g(x) , $$ {#eq:pfo-conservation}
on the line, with $a$ and $g$ of class $C^1$ on $\mathbb{R}$. By @ex:pfo-implicit, the value $g(\xi)$ travels along the line $x = \xi + a(g(\xi))t$. The speed of a value depends on the value.

If $a \circ g$ increases, the lines spread out. If $a \circ g$ decreases somewhere, then a faster value starts behind a slower one, and it catches up. @fig:pfo-breaking shows the lines for $a(u) = u$ and $g(x) = \frac{1}{1 + x^2}$.

::: figure fig:pfo-breaking {fig=n9-pfo-breaking width=0.8}
The characteristic lines of $u_t + uu_x = 0$ with $g(x) = \frac{1}{1 + x^2}$. No two of them meet before the time $T = 1.5396$. After it, neighboring lines cross in the shaded region, which starts at the point $(\sqrt3, T)$.
:::

When do neighboring lines meet? The point at the time $t$ on the line from $\xi$ is
$$ \Phi_t(\xi) = \xi + t F(\xi) , \qquad F = a \circ g . $$ {#eq:pfo-phi}
As long as $\Phi_t'(\xi) = 1 + tF'(\xi) > 0$, the map $\Phi_t$ keeps the order of the points. The first time at which this fails for some $\xi$ is $-1/F'(\xi)$ with the most negative $F'(\xi)$.

::: theorem thm:pfo-breaking (The time of breaking) {lean="none: Mathlib has no method of characteristics for a quasilinear first-order equation and no time of breaking"}
Let $a, g \in C^1(\mathbb{R})$, let $F = a \circ g$, and let $m = \inf_{\xi \in \mathbb{R}} F'(\xi)$, where $m = -\infty$ is allowed. Let $T = \infty$ if $m \ge 0$, $T = -\frac1m$ if $-\infty < m < 0$, and $T = 0$ if $m = -\infty$.

1. If $T > 0$, then @eq:pfo-conservation has exactly one solution $u$ of class $C^1$ on $\mathbb{R} \times [0, T)$. It satisfies $u(\Phi_t(\xi), t) = g(\xi)$ for all $\xi \in \mathbb{R}$ and $0 \le t < T$.
2. If $T < \infty$ and $T' > T$, then @eq:pfo-conservation has no solution of class $C^1$ on $\mathbb{R} \times [0, T')$.
3. If $0 < T < \infty$, then for $0 \le t < T$ the solution of part 1 satisfies
$$ \inf_{x \in \mathbb{R}} \frac{\partial}{\partial x} a\big( u(x, t) \big) = -\frac{1}{T - t} . $$ {#eq:pfo-slope}
:::

::: proof
The plan has three steps.

1. Show that a $C^1$ solution on any strip is constant along the lines @eq:pfo-lines. This gives uniqueness.
2. For $t < T$, show that $\Phi_t$ is a bijection of $\mathbb{R}$, and define $u$ by $u(\Phi_t(\xi), t) = g(\xi)$.
3. Differentiate this identity in $\xi$. It shows that no $C^1$ solution goes beyond $T$, and it gives the slope.

Step 1. Let $u$ be a $C^1$ solution on $\mathbb{R} \times [0, T_1)$ with $0 < T_1 \le \infty$. Fix $\xi$, let $\ell(t) = \xi + tF(\xi)$ be the line from $\xi$, and let $w(t) = u(\ell(t), t)$. The equation gives $u_t = -a(u)u_x$, so
$$ w' = u_t + F(\xi) u_x = \big( F(\xi) - a(w) \big) \, u_x(\ell(t), t) . $$
This is an ordinary differential equation $w' = q(t) \big( F(\xi) - a(w) \big)$ with the continuous function $q(t) = u_x(\ell(t), t)$. Its right side is of class $C^1$ in $w$. The constant $w = g(\xi)$ solves it, since $F(\xi) = a(g(\xi))$, and it has the same value $g(\xi)$ at $t = 0$. By uniqueness (@lem:exu-uniqueness)
$$ u(\Phi_t(\xi), t) = g(\xi) \qquad (\xi \in \mathbb{R} , \; 0 \le t < T_1) . $$ {#eq:pfo-carried}

Step 2. Let $T > 0$ and $0 \le t < T$. If $m \ge 0$, then $\Phi_t' = 1 + tF' \ge 1$. If $m < 0$, then $\Phi_t' \ge 1 + tm = 1 - \frac tT > 0$. In both cases $\Phi_t'$ has a positive lower bound, so $\Phi_t$ is strictly increasing and unbounded in both directions. It is a bijection of $\mathbb{R}$. With @eq:pfo-carried this proves that there is at most one solution on $\mathbb{R} \times [0, T)$.

For existence, consider $\Psi(\xi, t) = (\Phi_t(\xi), t)$. It is of class $C^1$ on $\mathbb{R}^2$, and it maps $\mathbb{R} \times [0, T)$ one to one onto itself. The determinant of its derivative is $1 + tF'(\xi) > 0$ there. By @thm:inverse-function, $\Psi$ has a $C^1$ inverse near each point of this strip, and this local inverse maps points with $t \ge 0$ to points with $t \ge 0$. So on the strip it agrees with the global inverse. We write the global inverse as $(x, t) \mapsto (\xi(x, t), t)$; then $\xi(x, t)$ is of class $C^1$ on $\mathbb{R} \times [0, T)$. Let $u(x, t) = g(\xi(x, t))$. Then $u$ is of class $C^1$, $u(x, 0) = g(x)$ and $u(\Phi_t(\xi), t) = g(\xi)$. Differentiate this in $t$ with $\xi$ fixed:
$$ u_t + F(\xi) u_x = 0 \quad \text{at } (\Phi_t(\xi), t) , \qquad F(\xi) = a(g(\xi)) = a(u) . $$
So @eq:pfo-conservation holds at every point of the strip. This proves part 1.

Step 3. Let $T < \infty$, and suppose that $u$ is a $C^1$ solution on $\mathbb{R} \times [0, T')$ with $T' > T$. By the definition of $T$ there is a $\xi$ with $F'(\xi) < 0$ and $t_1 = -1/F'(\xi) < T'$. Differentiate @eq:pfo-carried in $\xi$ at $t = t_1$:
$$ u_x(\Phi_{t_1}(\xi), t_1) \, \big( 1 + t_1 F'(\xi) \big) = g'(\xi) . $$ {#eq:pfo-ux}
The bracket is $0$, so $g'(\xi) = 0$. But then $F'(\xi) = a'(g(\xi)) g'(\xi) = 0$, a contradiction. This proves part 2.

For part 3, apply $a$ to @eq:pfo-carried: $a(u(\Phi_t(\xi), t)) = F(\xi)$. Differentiate in $\xi$, for $0 \le t < T$:
$$ \frac{\partial}{\partial x} a(u) \Big|_{(\Phi_t(\xi), t)} = \frac{F'(\xi)}{1 + tF'(\xi)} . $$ {#eq:pfo-slope-formula}
The function $p \mapsto \frac{p}{1 + tp}$ is continuous and increasing on $[m, \infty)$, since $1 + tm > 0$ and its derivative is $(1 + tp)^{-2}$. So the infimum over $\xi$ is $\frac{m}{1 + tm} = \frac{-1/T}{1 - t/T} = -\frac{1}{T - t}$.
:::

For $a(u) = u$ part 3 says that the most negative slope of $u$ is $-\frac{1}{T - t}$. For $0 < T < \infty$ the values of $u$ stay between $\inf g$ and $\sup g$, but the infimum of the slope tends to $-\infty$ as $t \to T$. So the solution does not blow up as the solution of $y' = y^2$ does; its graph becomes steeper without bound.

::: definition def:pfo-catastrophe (Gradient catastrophe)
Let $u$ be a $C^1$ solution on $\mathbb{R} \times [0, T)$ with $T < \infty$. It has a **gradient catastrophe** at the time $T$ if $u$ is bounded, and $u_x$ is unbounded on $\mathbb{R} \times [t_0, T)$ for every $t_0 < T$.
:::

::: lean def:pfo-catastrophe
:::

If $T$ is finite and positive and $g$ is bounded, the solution of @thm:pfo-breaking has a gradient catastrophe at $T$. Indeed $\frac{\partial}{\partial x} a(u) = a'(u)u_x$, and $a'$ is bounded on the bounded range of $g$. So $u_x$ is unbounded, by @eq:pfo-slope.

::: example ex:pfo-breaking-bump (A bump breaks)
Let $a(u) = u$ and $g(x) = \frac{1}{1 + x^2}$. Here $F' = g' = -\frac{2x}{(1 + x^2)^2}$ and
$$ g''(x) = \frac{6x^2 - 2}{(1 + x^2)^3} , $$
so $g'$ has its minimum at $\xi_0 = \frac{1}{\sqrt3}$. Its value is $m = -\frac{2}{\sqrt3} \cdot \frac{9}{16} = -\frac{3\sqrt3}{8}$, and
$$ T = \frac{8}{3\sqrt3} = 1.5396 . $$
The value $g(\xi_0) = \frac34$ breaks at the place $x = \xi_0 + \frac34 T = \frac{1}{\sqrt3} + \frac{2}{\sqrt3} = \sqrt3$. @fig:pfo-steepening shows five profiles up to this time.
:::

::: figure fig:pfo-steepening {fig=n9-pfo-steepening width=0.9}
The solution of @ex:pfo-breaking-bump at the times $0$, $0.4$, $0.8$, $1.2$ and $T = 1.5396$. The front of the bump becomes steeper, and at the time $T$ its tangent at $x = \sqrt3$ is vertical. The height stays $1$.
:::

::: example ex:pfo-breaking-sine (A sine wave breaks)
Let $a(u) = u$ and $g(x) = \sin x$. Then $m = \min \cos \xi = -1$ and $T = 1$. The minimum is taken at $\xi_0 = \pi$, and at $2\pi k$ further along for integers $k$. Since $g(\pi) = 0$, the breaking point $x = \pi$ does not move. By @eq:pfo-slope-formula the slope at $x = \pi$ is $\frac{-1}{1 - t}$, which is $-2$ at $t = \frac12$ and $-10$ at $t = 0.9$.
:::

What happens at the time $T$ itself? If the infimum $m$ is attained at some $\xi_0$, then by @eq:pfo-slope-formula the slope of $a(u)$ along the line from $\xi_0$ tends to $-\infty$. So $u$ has no $C^1$ extension to $t = T$ at the point $\Phi_T(\xi_0)$. In both examples this is the case. If $m$ is not attained, then the slope becomes large only far away, and the solution may be of class $C^1$ on the closed strip $\mathbb{R} \times [0, T]$. By part 2 it still ends there.

::: pitfall pit:pfo-crossing (Drawing the profile beyond $T$)
For $t > T$ the points $(\xi + tg(\xi), g(\xi))$ still form a smooth curve in the $(x, u)$ plane. It hangs over, as a breaking water wave does, and has three heights over some $x$. This curve is not the graph of a function, so it is not a solution. Chapter 10 replaces the overhanging part by a jump and finds its speed.
:::

::: check chk:pfo-breaking
1. Find $T$ for $u_t + uu_x = 0$ with $g(x) = \arctan x$ and with $g(x) = -\arctan x$.
2. Let $a(u) = u^2$ and $g(x) = \frac{1}{1 + x}$ near $x = 0$. Which way do the values move, and does the profile steepen there?
3. Let $a(u) = u$ and $g(x) = -x^3$. Show that there is no $C^1$ solution on $\mathbb{R} \times [0, T')$ for any $T' > 0$.
:::
