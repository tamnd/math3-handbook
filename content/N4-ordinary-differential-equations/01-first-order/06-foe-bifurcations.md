---
title: Bifurcations
---

In the harvesting model the phase line kept its form for $h < \tfrac14$, with a source below a sink, and lost both equilibria for $h > \tfrac14$. This section studies such changes for an equation with a parameter,
$$ y' = f(r, y) , $$ {#eq:foe-parameter}
where $f$ is of class $C^2$ on an open set of the $(r, y)$-plane.

::: definition def:foe-bifurcation (Bifurcation)
A value $r_0$ is a **bifurcation** value of @eq:foe-parameter if the phase lines for $r$ near $r_0$ are not all of the same form. That is, there are values $r$ arbitrarily close to $r_0$ for which the number or the types of the equilibria differ from those at $r_0$. The set $\{ (r, y) : f(r, y) = 0 \}$, drawn with the type of each equilibrium, is the **bifurcation diagram**.
:::

In a bifurcation diagram the parameter goes to the right and the equilibria are drawn above it. A vertical line at $r$ meets the diagram at the equilibria of the phase line at $r$. We draw sinks with full lines and sources with dashed lines.

## Where bifurcations can happen

::: lemma lem:foe-no-bifurcation (No bifurcation at a simple equilibrium)
Let $f(r_0, c) = 0$ and $f_y(r_0, c) \ne 0$. Then there are $\varepsilon, \delta > 0$ and a $C^2$ function $\gamma$ on $(r_0 - \varepsilon, r_0 + \varepsilon)$ with $\gamma(r_0) = c$, such that for each $r$ in this interval the only equilibrium in $(c - \delta, c + \delta)$ is $\gamma(r)$, and it has the type of $c$.
:::

::: proof
By the implicit function theorem (@thm:implicit-function-two-variables), there are $\varepsilon$, $\delta$ and $\gamma$ such that the zeros of $f$ in the rectangle $(r_0 - \varepsilon, r_0 + \varepsilon) \times (c - \delta, c + \delta)$ are the points $(r, \gamma(r))$. Making $\varepsilon$ smaller, we may take $f_y(r, \gamma(r))$ with the sign of $f_y(r_0, c)$ for all $r$. By @prop:foe-sign-test the type of $\gamma(r)$ is the type of $c$.
:::

So a bifurcation needs an equilibrium $c$ with $f(r_0, c) = 0$ and $f_y(r_0, c) = 0$. This is a necessary condition. The rest of the section shows the three forms that appear most often.

## The saddle-node bifurcation

The equation
$$ y' = r + y^2 $$ {#eq:foe-saddle-node}
has two equilibria $\pm\sqrt{-r}$ for $r < 0$, one for $r = 0$ and none for $r > 0$. The derivative $f_y = 2y$ is negative at $-\sqrt{-r}$, a sink, and positive at $\sqrt{-r}$, a source. As $r$ increases to $0$, the two meet and disappear. @fig:foe-saddle-node draws them against $r$. This is a **saddle-node bifurcation**. The name comes from systems in the plane, where the same event joins a saddle and a node (Chapter 9). Some books say [fold bifurcation]{.idx} or [tangent bifurcation]{.idx}.

::: figure fig:foe-saddle-node {fig=n4-foe-saddle-node width=0.8}
The bifurcation diagram of $y' = r + y^2$: the parabola $r = -y^2$, with the sinks $-\sqrt{-r}$ full and the sources $\sqrt{-r}$ dashed. The phase lines at $r = -1, 0, 1$ are drawn as vertical lines with arrows.
:::

The harvesting model has the same form: $y(1 - y) - h = \tfrac14 - h - (y - \tfrac12)^2$, so $u = y - \frac12$ gives $u' = (\tfrac14 - h) - u^2$, the reflection $u \mapsto -u$ of @eq:foe-saddle-node with $r = h - \tfrac14$. The next proposition says that this form is typical.

::: proposition prop:foe-saddle-node (A test for a saddle-node bifurcation)
Let $f(r_0, c) = 0$, $f_y(r_0, c) = 0$, and let
$$ f_{yy}(r_0, c) \ne 0 , \qquad f_r(r_0, c) \ne 0 . $$ {#eq:foe-saddle-node-test}
Then near $(r_0, c)$ the zeros of $f$ form a curve $r = \rho(y)$ with $\rho(c) = r_0$, $\rho'(c) = 0$ and
$$ \rho''(c) = -\frac{f_{yy}(r_0, c)}{f_r(r_0, c)} \ne 0 . $$
So on one side of $r_0$ there are two equilibria near $c$, and on the other side there are none.
:::

::: proof
Since $f_r(r_0, c) \ne 0$, the implicit function theorem, with the roles of $r$ and $y$ exchanged, gives a $C^2$ function $\rho$ near $c$ with $f(\rho(y), y) = 0$, and these are all the zeros near $(r_0, c)$. Differentiate:
$$ f_r \rho' + f_y = 0 , \qquad f_{rr} \rho'^2 + 2 f_{ry} \rho' + f_r \rho'' + f_{yy} = 0 . $$
At $y = c$ the first gives $\rho'(c) = 0$, since $f_y(r_0, c) = 0$, and then the second gives $f_r \rho''(c) + f_{yy} = 0$. So $\rho$ has a strict local extremum at $c$. If it is a minimum, then for $r$ a little above $r_0$ the equation $\rho(y) = r$ has two solutions near $c$, and for $r < r_0$ it has none. A maximum gives the reverse.
:::

For @eq:foe-saddle-node, $f_{yy} = 2$ and $f_r = 1$, so $\rho''(0) = -2$, and $\rho(y) = -y^2$.

## Pitchfork bifurcations

Some equations have a symmetry: $f(r, -y) = -f(r, y)$. Then $y = 0$ is an equilibrium for each $r$, and $f_r(r, 0) = 0$, so the test @eq:foe-saddle-node-test fails. The simplest example is
$$ y' = r y - y^3 . $$ {#eq:foe-pitchfork}
For $r \le 0$ the only equilibrium is $0$, and it is a sink: for $r < 0$ by the derivative test, and for $r = 0$ because $y' = -y^3$. For $r > 0$ there are three equilibria, $0$ and $\pm\sqrt{r}$. Here $f_y(r, 0) = r > 0$, so $0$ is a source, and $f_y(r, \pm\sqrt{r}) = r - 3r = -2r < 0$, so the two new equilibria are sinks. At $r = 0$ the sink at $0$ splits into three equilibria, like the teeth of a fork. This is a **pitchfork bifurcation**, of the [supercritical]{.idx} kind, since the new equilibria are sinks and appear when $0$ loses its stability.

The equation $y' = ry + y^3$ has the reverse: two sources $\pm\sqrt{-r}$ for $r < 0$ that close in on the sink $0$ and leave a source at $r = 0$. It is a [subcritical]{.idx} pitchfork. In the subcritical case a solution near $0$ that is pushed past $\pm\sqrt{-r}$ goes away from $0$, and for $r > 0$ all solutions except $0$ leave every bounded set. A physical system near a subcritical pitchfork can jump to a far state with no warning.

A third form is the [transcritical bifurcation]{.idx} of $y' = ry - y^2$: the equilibria $0$ and $r$ cross at $r = 0$ and exchange their types. @exr:foe-transcritical asks for its diagram.

## Hysteresis

Consider
$$ y' = r + y - y^3 . $$ {#eq:foe-hysteresis}
The equilibria lie on the curve $r = y^3 - y$, and $f_y = 1 - 3y^2$ vanishes at $y = \pm 1/\sqrt3$, where $r = \mp 2/(3\sqrt3) = \mp 0.385$. At both points $f_{yy} = -6y \ne 0$ and $f_r = 1$, so @prop:foe-saddle-node shows two saddle-node bifurcations. For $|r| < 0.385$ there are three equilibria: the outer two are sinks and the middle one is a source. For $|r| > 0.385$ there is one sink. @fig:foe-hysteresis shows the curve of equilibria.

::: figure fig:foe-hysteresis {fig=n4-foe-hysteresis width=0.8}
The bifurcation diagram of $y' = r + y - y^3$: the curve $r = y^3 - y$, with the two branches of sinks full and the middle branch of sources dashed. A slow increase of $r$ follows the lower branch to the fold at $r = 0.385$ and jumps up to $2/\sqrt3$; a slow decrease follows the upper branch to $r = -0.385$ and jumps down.
:::

Let $r$ increase slowly from $-1$. The state stays near the lower sink, which moves up the lower branch of @fig:foe-hysteresis. At $r = 2/(3\sqrt3)$ this sink meets the source and disappears, and the state moves to the only sink, $y = 2/\sqrt3$, on the upper branch. If $r$ now decreases, the state stays on the upper branch, past the value where it jumped, down to $r = -2/(3\sqrt3)$, and then it jumps down. The state for a given $r$ depends on the past of $r$. This is [hysteresis]{.idx}.

The analysis treats $r$ as a constant and lets the solution settle. When $r$ changes in time, the equation is $y' = f(r(t), y)$, which is not autonomous, and the account is right only if $r$ changes much more slowly than the solutions approach their sinks.

::: pitfall pit:foe-diagram-not-solutions
A bifurcation diagram is not a picture of solutions. Its horizontal axis is the parameter, not the time, and each vertical line is a phase line. A curve in it is a family of equilibria. Reading a branch of the diagram as the graph of a solution $y(t)$ gives wrong statements, such as "the solution splits into two at $t = 0$".
:::

::: check chk:foe-bifurcations
1. Find the bifurcation values of $y' = y^2 - 2y + r$ and draw the phase lines on both sides.
2. Show that $y' = r - e^{y}$ has a saddle-node bifurcation at $r = 0$, or explain why it does not.
3. In @eq:foe-pitchfork with $r = 1$ and $y(0) = -0.1$, what is the limit of $y(t)$ as $t \to \infty$?
:::
