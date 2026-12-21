---
title: Direction fields and isoclines
---

The [[direction-field]] of $y' = f(t, y)$ draws at each point $(t, y)$ a short segment with the slope $f(t, y)$. A solution is a curve that is tangent to the segment at each of its points. A program draws the field on a grid. By hand a better method is to draw the curves on which the slope is constant.

::: definition def:foe-isocline (Isocline)
Let $f$ be a function on an open set $U$ of the plane, and let $c$ be a real number. The **isocline** of slope $c$ of the equation $y' = f(t, y)$ is the set
$$ \{ (t, y) \in U : f(t, y) = c \} . $$
The isocline of slope $0$ is the [nullcline]{.idx}.
:::

::: lean def:foe-isocline
:::

On an isocline all segments of the field are parallel, so one draws the isocline and a few parallel segments on it. A solution crosses the isocline of slope $c$ with the slope $c$. At a point of the nullcline a solution has a horizontal tangent. On each side of the nullcline the sign of $f$ is constant where $f$ is continuous and the side is connected, so the solutions rise on one side and fall on the other.

::: example ex:foe-circles (Isoclines that are circles)
For $y' = t^2 + y^2$ the isocline of slope $c > 0$ is the circle of radius $\sqrt{c}$ about the origin, and the nullcline is only the origin. @fig:foe-isoclines shows four circles with their segments. The slopes are positive except at the origin, so each solution increases. Near the origin a solution is flat, and far out it is steep. The solution through the origin is odd, since the field does not change under $(t, y) \mapsto (-t, -y)$. It leaves the picture at both ends. Chapter 3 shows that it exists only on a bounded interval.
:::

::: figure fig:foe-isoclines {fig=n4-foe-isoclines width=0.5}
The isoclines $t^2 + y^2 = c$ of $y' = t^2 + y^2$ for $c = \tfrac14, 1, \tfrac94, 4$ (dashed circles), with segments of slope $c$ on each. The solution through $(0, 0)$ is flat at the origin and becomes steep as it crosses the larger circles.
:::

## Fences

The isoclines suggest where the solutions go, and a simple comparison makes this exact. A curve that the solutions can cross in one direction only is a fence.

::: proposition prop:foe-fences (Fences)
Let $f$ be continuous on an open set $U$, let $J = [t_0, t_1)$, and let $\alpha \colon J \to \mathbb{R}$ be differentiable with its graph in $U$. Let $y$ be a solution of $y' = f(t, y)$ on $J$.

1. If $\alpha'(t) < f(t, \alpha(t))$ for all $t \in J$ and $y(t_0) \ge \alpha(t_0)$, then $y(t) > \alpha(t)$ for all $t \in (t_0, t_1)$.
2. If $\alpha'(t) > f(t, \alpha(t))$ for all $t \in J$ and $y(t_0) \le \alpha(t_0)$, then $y(t) < \alpha(t)$ for all $t \in (t_0, t_1)$.
:::

In the first case $\alpha$ is a [lower fence]{.idx}, and in the second case it is an [upper fence]{.idx}.

::: proof
We prove the first statement. The second follows from the first for $-y$ and $-\alpha$, which solve $y' = -f(t, -y)$ and satisfy the reversed inequality. Let $d = y - \alpha$, a differentiable function with $d(t_0) \ge 0$. At each point $s$ with $d(s) = 0$ we have $y(s) = \alpha(s)$, so
$$ d'(s) = f(s, \alpha(s)) - \alpha'(s) > 0 . $$
If $d(t_0) = 0$, this gives $d > 0$ on an interval $(t_0, t_0 + \delta)$. If $d(t_0) > 0$, the same is true by continuity. Suppose that $d$ has a zero in $(t_0, t_1)$, and let $s$ be the least zero after $t_0 + \delta/2$. It exists, since the zero set of $d$ is closed. Then $d > 0$ on $(t_0, s)$ and $d(s) = 0$, so $d'(s) = \lim_{h \to 0^+} (d(s) - d(s - h))/h \le 0$. This contradicts $d'(s) > 0$.
:::

The proof needs no Lipschitz condition, because the inequalities are strict. A region between a lower fence below and an upper fence above is a [funnel]{.idx}: a solution that enters it stays in it. A region between an upper fence below and a lower fence above is an [antifunnel]{.idx}: solutions leave it through both fences. The names are those of the book of Hubbard and West [@hubbard1991].

## The running example

We apply the fences to the equation of @fig:foe-opening,
$$ y' = y^2 - t . $$ {#eq:foe-running}
Its isocline of slope $c$ is the parabola $t = y^2 - c$. The nullcline $t = y^2$ has two halves, $y = \sqrt{t}$ and $y = -\sqrt{t}$. Between them $f < 0$ and the solutions fall. Outside them $f > 0$ and the solutions rise.

::: example ex:foe-funnel (A funnel along the lower half)
Let $\alpha(t) = -\sqrt{t}$ and $\beta(t) = -\sqrt{t - 1}$ for $t > \tfrac54$. Then $\alpha < \beta$, and
$$ \alpha'(t) = -\frac{1}{2\sqrt{t}} < 0 = f(t, \alpha(t)) , \qquad \beta'(t) = -\frac{1}{2\sqrt{t - 1}} > -1 = f(t, \beta(t)) , $$
where the last inequality is $\sqrt{t - 1} > \tfrac12$. So $\alpha$ is a lower fence and $\beta$ is an upper fence, and by @prop:foe-fences a solution with $\alpha(t_0) \le y(t_0) \le \beta(t_0)$ at some $t_0 > \tfrac54$ stays between them for all later $t$ at which it exists. The width of the funnel is
$$ \sqrt{t} - \sqrt{t - 1} = \frac{1}{\sqrt{t} + \sqrt{t - 1}} \to 0 , $$
so each solution in the funnel satisfies $y(t) + \sqrt{t} \to 0$. The solutions with $y(0) = -2, -1, 0, \tfrac12$ in @fig:foe-opening all enter this funnel.
:::

::: example ex:foe-antifunnel (An antifunnel along the upper half)
Let $\alpha(t) = \sqrt{t}$ and $\beta(t) = \sqrt{t + 1}$ for $t \ge 0$. Now $\alpha'(t) = 1/(2\sqrt{t}) > 0 = f(t, \alpha(t))$ for $t > 0$, and $\beta'(t) = 1/(2\sqrt{t + 1}) < 1 = f(t, \beta(t))$. So $\alpha$ is an upper fence below and $\beta$ is a lower fence above, and the region between them is an antifunnel. We show that exactly one solution stays in it for all $t \ge 0$.

Uniqueness. Let $y_1 > y_2$ be two solutions that stay in it, and let $d = y_1 - y_2 > 0$. Then $d' = y_1^2 - y_2^2 = (y_1 + y_2) d \ge 2 \sqrt{t} \, d \ge 2d$ for $t \ge 1$, so $d(t) \ge d(1) e^{2(t - 1)}$ grows without bound. But $d(t) \le \beta(t) - \alpha(t) \to 0$, a contradiction.

Existence. Let $A$ be the set of $y_0 \in [0, 1]$ whose solution leaves the antifunnel through $\alpha$, and $B$ the set of those whose solution leaves through $\beta$. A solution that leaves crosses the fence with a nonzero difference of slopes, so a nearby solution leaves through the same fence. With the continuous dependence of the solution on $y_0$ (@thm:cmap-dependence, applied on a bounded region where $f$ is Lipschitz) this shows that $A$ and $B$ are open in $[0, 1]$. They are disjoint, $0 \in A$ and $1 \in B$. The interval $[0, 1]$ is connected, so some $y_0$ lies in neither set, and its solution stays in the antifunnel.
:::

A program finds the value by bisection: $y_0 = 0.7290$, the start of the accent curve of @fig:foe-opening. The solutions above it leave through $\beta$, and Chapter 3 shows that they go to infinity in finite time. @sec:foe-substitutions finds the exact value $y_0 = -\mathrm{Ai}'(0)/\mathrm{Ai}(0)$, where $\mathrm{Ai}$ is the Airy function.

::: pitfall pit:foe-antifunnel-numerics (A program cannot follow an antifunnel)
A numerical solution of @eq:foe-running that starts at $y(0) = 0.7290$ follows the upper half of the parabola for a while and then leaves it. The rounding error is a small change of the initial value, and in the antifunnel solutions move apart like $e^{\frac43 t^{3/2}}$. This is why the accent curve in @fig:foe-opening stops at $t = 4.6$. A funnel is the opposite case: it forgets the errors, and a program follows it for all time.
:::

::: check chk:foe-isoclines
1. Describe the isoclines of $y' = y - t$ and find the solution that is a straight line.
2. Show that $y = t^2$ is an upper fence of $y' = y - t^2$ on $(0, \infty)$, and find a solution of the form $y = at^2 + bt + c$.
3. On which side of the nullcline of $y' = y^2 - t$ are the solutions decreasing?
:::
