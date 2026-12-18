---
title: Families of maps and flows
---

A model has parameters: a growth rate, a forcing amplitude, a coupling constant. So the object of study is a family of maps $x \mapsto f(x, \mu)$, or of vector fields $x' = f(x, \mu)$, where $f$ is defined on an open set of $\mathbb{R}^n \times \mathbb{R}$ and is $C^k$ in both variables together. We also write $f_\mu = f(\cdot, \mu)$. This section shows that bifurcations can only happen where a fixed point is not hyperbolic. It then recalls the bifurcations of N4 and adds the transcritical bifurcation.

## Hyperbolic fixed points do not bifurcate

In N4 a bifurcation value of an equation on the line was a parameter at which the number or the types of the equilibria change (@def:foe-bifurcation). We use the word in the same sense for maps and flows in $\mathbb{R}^n$, near a point $p_0$. Then $\mu_0$ is a bifurcation value at $p_0$ if, for $\mu$ arbitrarily close to $\mu_0$, the portrait of $f_\mu$ near $p_0$ differs from that of $f_{\mu_0}$. @sec:bif-normal-forms makes "the same portrait" precise.

::: proposition prop:bif-hyperbolic (Hyperbolic fixed points persist in a family)
Let $f(x, \mu)$ be $C^1$ near $(p_0, \mu_0)$, and let $p_0$ be a hyperbolic fixed point of $f_{\mu_0}$. There are neighbourhoods $V$ of $p_0$ and $I$ of $\mu_0$ and a $C^1$ curve $p \colon I \to V$ with $p(\mu_0) = p_0$ such that, for $\mu \in I$:

1. $p(\mu)$ is the only fixed point of $f_\mu$ in $V$;
2. $p(\mu)$ is hyperbolic, and $D_x f_\mu(p(\mu))$ has as many eigenvalues inside the unit circle as $D_x f_{\mu_0}(p_0)$;
3. $f_\mu$ near $p(\mu)$ is topologically conjugate to $f_{\mu_0}$ near $p_0$.
:::

::: proof
Let $B$ be a closed ball about $p_0$ as in @thm:sst-persistence. The derivative $D_x f$ is uniformly continuous on the compact set $B \times [\mu_0 - 1, \mu_0 + 1]$, so $d_1(f_{\mu_0}, f_\mu) \to 0$ on $B$ as $\mu \to \mu_0$. So for $\mu$ near $\mu_0$, @thm:sst-persistence gives 1 and 2. The curve is $C^1$ by the implicit function theorem, as in @eq:sst-branch.

For 3, let $A = D_x f_{\mu_0}(p_0)$ and $A_\mu = D_x f_\mu(p(\mu))$. By @thm:hgr-hartman-grobman, $f_\mu$ near $p(\mu)$ is conjugate to $A_\mu$ near $0$, and $f_{\mu_0}$ near $p_0$ to $A$ near $0$. It remains to conjugate $A_\mu$ to $A$ near $0$. Let $F(x) = (A_\mu - A)x$, and cut it off as in @prop:hgr-cutoff. The cut-off $\tilde F$ is bounded, agrees with $F$ near $0$, and its Lipschitz constant is at most a fixed multiple of $\lVert A_\mu - A \rVert$, which tends to $0$. By @lem:hgr-unique, with $0$ and $\tilde F$ as the two perturbations, there is a homeomorphism $h$ with $h \circ A = (A + \tilde F) \circ h$. Both maps have $0$ as their only fixed point, so $h(0) = 0$. Near $0$ the map $A + \tilde F$ is $A_\mu$. Composing the three conjugacies gives 3.
:::

So a bifurcation at $p_0$ needs a fixed point that is not hyperbolic: some multiplier lies on the unit circle. For an equilibrium of a flow it needs an eigenvalue on the imaginary axis. The time-one map of the flow has the multipliers $e^\lambda$ for the eigenvalues $\lambda$ (@prop:hgr-time-one), so the two conditions match: $\lambda = 0$ gives the multiplier $1$, and $\lambda = \pm i\omega$ gives $e^{\pm i\omega}$. In a family with one parameter, typically one real multiplier or one complex pair reaches the circle at a time. This gives the cases of this chapter.

- A multiplier $1$, or an eigenvalue $0$ of a flow: the fold (@sec:bif-saddle-node), and when the family has a fixed point for every $\mu$, the transcritical bifurcation below.
- A multiplier $-1$: the flip (@sec:bif-flip). Flows have no analogue at an equilibrium, since $e^\lambda \ne -1$ for real $\lambda$.
- A complex pair on the unit circle: the Neimark-Sacker bifurcation (@sec:bif-neimark-sacker). For flows, a pair on the imaginary axis gives the Hopf bifurcation (@sec:bif-hopf).

## The bifurcations of N4

N4 found two bifurcations on the line. In the saddle-node bifurcation of $y' = r + y^2$ (@eq:foe-saddle-node) two equilibria meet and disappear, and @prop:foe-saddle-node gives the test $f = f_y = 0$, $f_{yy} \ne 0$, $f_r \ne 0$. In the pitchfork of $y' = ry - y^3$ (@eq:foe-pitchfork) a symmetry keeps $0$ as an equilibrium for all $r$, and two new equilibria branch off it. Panels (a) and (c) of @fig:bif-opening draw them in the notation of this chapter. @sec:bif-saddle-node proves the saddle-node test for maps, and @exr:bif-pitchfork-theorem gives the test for the pitchfork.

## The transcritical bifurcation

Many families have a fixed point that does not move with the parameter. In a population model the state $0$, extinction, is an equilibrium for every growth rate. Then the fold test fails, since $f_\mu = 0$ along $x = 0$. The simplest example is
$$ x' = \mu x - x^2 . $$ {#eq:bif-transcritical}
Its equilibria are $0$ and $\mu$, with the eigenvalues $f_x(0, \mu) = \mu$ and $f_x(\mu, \mu) = \mu - 2\mu = -\mu$. For $\mu < 0$ the equilibrium $0$ attracts and $\mu$ repels. For $\mu > 0$ it is the other way round. The two branches cross at $\mu = 0$ and exchange their stability (@fig:bif-transcritical).

::: figure fig:bif-transcritical {fig=n10-bif-transcritical width=0.62}
The transcritical bifurcation of $x' = \mu x - x^2$ in the $(\mu, x)$-plane. The equilibria lie on the lines $x = 0$ and $x = \mu$; attracting parts are solid (accent) and repelling parts dashed. The vertical arrows show the direction of the flow on the phase line at each $\mu$. At $\mu = 0$ the two branches cross and exchange their stability.
:::

::: definition def:bif-transcritical (Transcritical bifurcation)
Let $f(x, \mu)$ be a $C^2$ family on $\mathbb{R}$ with $f(0, \mu) = 0$ for all $\mu$ near $0$. The family of flows $x' = f(x, \mu)$ has a **transcritical bifurcation** at $(0, 0)$ if
$$ f_x(0, 0) = 0 , \qquad f_{x\mu}(0, 0) \ne 0 , \qquad f_{xx}(0, 0) \ne 0 . $$ {#eq:bif-transcritical-test}
The family of maps $x \mapsto f(x, \mu)$ has a transcritical bifurcation at $(0, 0)$ if the same holds with $f_x(0, 0) = 1$ in place of $f_x(0, 0) = 0$.
:::

::: proposition prop:bif-transcritical (Exchange of stability)
Let the family of flows $x' = f(x, \mu)$ have a transcritical bifurcation at $(0, 0)$. Near $(0, 0)$ the equilibria are the points $x = 0$ and the points of a $C^1$ curve $x = q(\mu)$ with
$$ q(0) = 0 , \qquad q'(0) = -\frac{2 f_{x\mu}(0, 0)}{f_{xx}(0, 0)} . $$
Their eigenvalues are
$$ f_x(0, \mu) = f_{x\mu}(0, 0) \, \mu + o(\mu) , \qquad f_x(q(\mu), \mu) = -f_{x\mu}(0, 0) \, \mu + o(\mu) , $$
so for small $\mu \ne 0$ one of the two attracts and the other repels, and they exchange their roles as $\mu$ passes $0$. For a family of maps the same holds, with the multipliers $1 + f_{x\mu}(0, 0)\mu + o(\mu)$ and $1 - f_{x\mu}(0, 0)\mu + o(\mu)$.
:::

::: proof
Write $f(x, \mu) = x \, g(x, \mu)$ with
$$ g(x, \mu) = \int_0^1 f_x(sx, \mu) \, ds , $$
which holds since $f(0, \mu) = 0$. The function $g$ is $C^1$, with $g(0, \mu) = f_x(0, \mu)$, $g_x(0, 0) = \frac12 f_{xx}(0, 0)$ and $g_\mu(0, 0) = f_{x\mu}(0, 0)$. The zeros of $f$ are $x = 0$ and the zeros of $g$. Since $g(0, 0) = 0$ and $g_x(0, 0) \ne 0$, @thm:bder-implicit-function gives the zeros of $g$ near $(0, 0)$ as a $C^1$ curve $x = q(\mu)$, with $q'(0) = -g_\mu(0, 0)/g_x(0, 0)$, which is the stated value. At $x = 0$ the eigenvalue is $g(0, \mu) = f_{x\mu}(0, 0)\mu + o(\mu)$. At $x = q(\mu)$ we have $g = 0$, so
$$ f_x = g + x g_x = q(\mu) \, g_x(q(\mu), \mu) = -\frac{2 f_{x\mu}(0, 0) \, \mu}{f_{xx}(0, 0)} \cdot \frac{f_{xx}(0, 0)}{2} + o(\mu) = -f_{x\mu}(0, 0) \, \mu + o(\mu) . $$
For a map, apply this to $f(x, \mu) - x$, whose equilibria are the fixed points of $f_\mu$ and whose derivative is $f_x - 1$. A fixed point attracts when its multiplier lies in $(-1, 1)$ and repels when it exceeds $1$ (@thm:orb-attracting, @prop:orb-repelling).
:::

::: example ex:bif-logistic-transcritical (The logistic map at $\mu = 1$)
For $f(x, \mu) = \mu x(1 - x)$ we have $f(0, \mu) = 0$, $f_x(0, 1) = 1$, $f_{x\mu}(0, 1) = 1$ and $f_{xx} = -2\mu = -2$. So the logistic family has a transcritical bifurcation at $\mu = 1$, with the parameter $\mu - 1$ in place of $\mu$. The second branch is $q(\mu) = 1 - 1/\mu$, with $q'(1) = 1 = -2 \cdot 1/(-2)$. Here the multipliers are exactly $\mu = 1 + (\mu - 1)$ at $0$ and $2 - \mu = 1 - (\mu - 1)$ at $q(\mu)$. For $\mu < 1$ the fixed point $0$ attracts, and the second fixed point is negative and repels; for $\mu$ a little above $1$ the roles are exchanged.
:::

::: check chk:bif-families
1. Why can the fixed point $0$ of $x \mapsto \frac12 x + \mu x^2$ not bifurcate at $\mu = 0$?
2. Find the multipliers of the fixed points of the time-one map of @eq:bif-transcritical for $\mu = 0.1$.
3. Does $x \mapsto \mu \sin x$ have a transcritical bifurcation at $(0, 1)$? Which condition of @def:bif-transcritical fails?
:::
