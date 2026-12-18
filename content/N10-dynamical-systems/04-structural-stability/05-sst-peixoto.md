---
title: Flows in the plane
---

For flows the questions are the same as for maps, with one change in what counts as "the same dynamics". This section gives the right notion and shows two ways in which a planar flow can fail to be stable. It then states the theorem of Andronov, Pontryagin and Peixoto, which lists all the ways on a surface.

## Equivalence of flows

A conjugacy of flows, as in @def:lzn-conjugate but on the whole region, keeps time. It maps the solution through $x$ at time $t$ to the solution through $h(x)$ at time $t$. So it keeps the periods of periodic orbits. A small change of a vector field changes these periods, so no flow with a periodic orbit could be stable up to conjugacy. The right notion forgets the time and keeps the orbits with their direction. Two flows are *topologically equivalent* if a homeomorphism $h$ maps each orbit of the first onto an orbit of the second, preserving the direction of time.

An equivalence maps equilibria to equilibria, since these are the orbits that are single points, and periodic orbits to periodic orbits, since these are the orbits that are closed curves. It keeps the limit sets of @def:pbt-omega-limit: $h(\omega(x)) = \omega(h(x))$ and $h(\alpha(x)) = \alpha(h(x))$, because $h$ maps the forward half of an orbit onto the forward half of the image orbit. For vector fields $X$ and $Y$, $d_1(X, Y)$ is the largest distance between their values and between their derivatives, as in @def:sst-c1-distance; on a closed surface it is measured in finitely many charts that cover it. Let $X$ be a vector field on a compact region of the plane or on a closed surface. It is structurally stable if there is an $\varepsilon > 0$ such that every $C^1$ field $Y$ with $d_1(X, Y) < \varepsilon$ has a flow topologically equivalent to the flow of $X$.

## Saddle connections

::: definition def:sst-saddle-connection (Saddle connection)
An orbit of a planar flow that lies in the unstable manifold of a saddle $p$ and in the stable manifold of a saddle $q$ is a **saddle connection**. When $p = q$, it is a homoclinic orbit.
:::

A saddle connection is an orbit whose $\alpha$-limit and $\omega$-limit are saddles. An equivalence maps it to an orbit of the same kind. The opening figure @fig:sst-opening suggests why saddle connections are fragile. The unstable manifold of one saddle and the stable manifold of the other are two curves in the plane, and a small change moves them apart.

::: proposition prop:sst-saddle-connection (A saddle connection breaks)
For each $\varepsilon \in \mathbb{R}$ the system
$$ x' = 1 - x^2 , \qquad y' = xy + \varepsilon $$ {#eq:sst-connection-system}
has exactly two equilibria, the saddles $(-1, \varepsilon)$ and $(1, -\varepsilon)$. For $\varepsilon = 0$ the segment $\{ (x, 0) : -1 < x < 1 \}$ is a saddle connection. For $\varepsilon \ne 0$ the system has no saddle connection, and its flow is not topologically equivalent to the flow for $\varepsilon = 0$.
:::

::: proof
The equilibria have $x = \pm 1$ and then $y = \mp \varepsilon$. At $(-1, \varepsilon)$ the Jacobian matrix is $\left(\begin{smallmatrix} 2 & 0 \\ \varepsilon & -1 \end{smallmatrix}\right)$, and at $(1, -\varepsilon)$ it is $\left(\begin{smallmatrix} -2 & 0 \\ -\varepsilon & 1 \end{smallmatrix}\right)$, so both are saddles. The lines $x = \pm 1$ are invariant, and on them the orbits other than the saddles leave every bounded set. In the strip $|x| < 1$, $x$ increases from $-1$ to $1$ along every orbit, and in the regions $|x| > 1$ the orbits run off to infinity in one direction of time. So a saddle connection must lie in the strip, and it runs from $(-1, \varepsilon)$ to $(1, -\varepsilon)$.

Along an orbit in the strip we may take $x = \tanh t$. Then $y' = y \tanh t + \varepsilon$ is linear, and with $\gamma(t) = 2\arctan e^t$, the Gudermann function plus $\frac\pi2$, whose derivative is $\operatorname{sech} t$, its solutions are
$$ y(t) = \cosh t \, \big( C + \varepsilon \gamma(t) \big) . $$
As $t \to -\infty$, $\cosh t \to \infty$ and $\gamma(t) \to 0$, so $y$ stays bounded only for $C = 0$, and then $y \to \varepsilon$. As $t \to \infty$, $\gamma(t) \to \pi$, so $y$ stays bounded only for $C = -\pi\varepsilon$, and then $y \to -\varepsilon$. So the branch of $W^u(-1, \varepsilon)$ in the strip and the branch of $W^s(1, -\varepsilon)$ in the strip are
$$ y = \varepsilon \cosh t \gamma(t) , \qquad y = -\varepsilon \cosh t \, \big( \pi - \gamma(t) \big) , $$ {#eq:sst-connection-branches}
which cross the line $x = 0$ at $y = \frac{\pi}{2}\varepsilon$ and at $y = -\frac{\pi}{2}\varepsilon$. They are the same orbit only for $\varepsilon = 0$, when both are $y = 0$. An equivalence from the flow for $\varepsilon = 0$ to the flow for $\varepsilon \ne 0$ would map the saddle connection to a saddle connection, and there is none.
:::

The gap between the two branches at $x = 0$ is $\pi\varepsilon$, and the change of the vector field is $\varepsilon$ in the $C^1$ distance, on any bounded region. For $\varepsilon > 0$ the unstable branch passes above the stable branch, and for $\varepsilon < 0$ below it, as in @fig:sst-opening. The orbits between the two branches change sides. For $\varepsilon > 0$ an orbit that starts slightly above the left saddle, near its stable line $x = -1$, ends near the line $x = 1$ above the right saddle. For $\varepsilon < 0$ it ends below.

## A centre breaks

A centre of a linear system is surrounded by closed orbits. A small change of the matrix turns it into a focus, and the closed orbits disappear.

::: proposition prop:sst-center (A centre is not stable)
For $\varepsilon \in \mathbb{R}$ let
$$ x' = -y + \varepsilon x , \qquad y' = x + \varepsilon y . $$ {#eq:sst-center-family}
For $\varepsilon = 0$ every orbit other than $0$ is a circle. For $\varepsilon \ne 0$ no orbit is closed except the equilibrium $0$. On the disc of radius $R$ the $C^1$ distance between the fields for $\varepsilon$ and for $0$ is $|\varepsilon|(R + 1)$, and the two flows are not topologically equivalent.
:::

::: proof
In polar coordinates the system is $r' = \varepsilon r$, $\theta' = 1$, so $r(t) = r_0 e^{\varepsilon t}$. For $\varepsilon = 0$ the radius is constant and every orbit is a circle. For $\varepsilon \ne 0$ the radius is strictly monotone along every orbit other than $0$, so no such orbit returns to its starting point. The difference of the fields is $\varepsilon(x, y)$, of norm at most $|\varepsilon| R$ on the disc, and its derivative is $\varepsilon I$, of norm $|\varepsilon|$. An equivalence maps closed orbits to closed orbits, so the flows are not equivalent.
:::

@fig:sst-center shows the three portraits.

::: figure fig:sst-center {fig=n10-sst-center panels=3 width=1.0}
The family @eq:sst-center-family. (a) For $\varepsilon = -0.1$ a stable focus: two orbits spiral in from radius $1$ in four turns. (b) For $\varepsilon = 0$ a centre: circles of the radii $0.3$, $0.6$ and $0.9$. (c) For $\varepsilon = 0.1$ an unstable focus: two orbits spiral out to radius $1$ in four turns.
:::

The same happens for nonlinear centres. The Lotka-Volterra cycles of N4 surround a centre, and adding competition among the prey destroys all of them (@pit:phpl-lv-fragile). In @prop:lzn-center-fails a nonlinear term of size $\varepsilon$ turns a centre into a focus; there the linearization stays a centre, and here the linear part itself changes.

## The theorem of Andronov, Pontryagin and Peixoto

A periodic orbit $\Gamma$ of a planar flow is hyperbolic if its multiplier, the derivative of the Poincaré map at the point of $\Gamma$ on a transversal, is not $1$ (@prop:hgr-cycle-multipliers). A point $x$ is *nonwandering* if for every neighbourhood $U$ of $x$ and every $T > 0$ there is a $t > T$ with $\varphi_t(U) \cap U \ne \emptyset$. Equilibria and points of periodic orbits are nonwandering.

::: theorem thm:sst-peixoto (Structurally stable flows on surfaces)
Let $X$ be a $C^1$ vector field on a closed orientable surface, or on a closed disc in the plane with $X$ pointing inwards on the boundary circle. Then $X$ is structurally stable if and only if

1. its equilibria are hyperbolic, and its periodic orbits are hyperbolic;
2. there is no saddle connection;
3. the nonwandering points are the equilibria and the points of finitely many periodic orbits.

The structurally stable fields form an open and dense set in the $C^1$ distance.
:::

The theorem is stated here without proof. Andronov and Pontryagin [@andronov1937] announced the case of the disc in 1937. There, for a field with finitely many equilibria, every limit set is an equilibrium, a periodic orbit or equilibria joined by orbits (@cor:pbt-general). Peixoto [@peixoto1962] proved the theorem on closed orientable surfaces in 1962, including the density. On the disc, condition 3 follows from 1 and 2. On the torus it does not: a flow of irrational slope has no equilibria, no periodic orbits and no saddle connections, but every point is nonwandering and every orbit is dense.

The conditions are generic in the sense of the last sentence. A typical vector field satisfies them, and a field that violates them can be moved by an arbitrarily small change into one that satisfies them. The proof of "if" builds the equivalence piece by piece, near the equilibria by the Hartman-Grobman theorem, near the periodic orbits by their Poincaré maps, and in between along the orbits. The proof of density removes saddle connections by small turns of the field, as in @prop:sst-saddle-connection.

For the portraits of N4, Chapter 11, the theorem gives a test. The pendulum $x'' = -\sin x$ has centres at $(2k\pi, 0)$, and the separatrices join the saddles at $(\pm\pi, 0)$, so it fails twice. The damped pendulum (@ex:lyap-damped-pendulum) has a sink at $0$ and saddles at $(\pm\pi, 0)$, and the separatrices go to sinks, so this part of its portrait survives small changes. A gradient system has no periodic orbits (@prop:phpl-gradient-no-cycle), and @sec:sst-morse-smale shows when it is stable.

::: check chk:sst-peixoto
1. Compute $\gamma(0)$, and use @eq:sst-connection-branches to find where the two branches cross $x = 0$ for $\varepsilon = 0.15$.
2. Are the flows of $x' = -y$, $y' = x$ and $x' = -2y$, $y' = 2x$ conjugate? Are they topologically equivalent?
3. Does the field $x' = x - x^3$, $y' = -y$ on the square $|x|, |y| \le 2$ satisfy the conditions 1 and 2 of @thm:sst-peixoto? Find its saddles and the orbits leaving them.
:::
