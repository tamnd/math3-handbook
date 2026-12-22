---
title: Geodesics and their flow
---

Let $M$ be a Riemannian manifold with its Levi-Civita connection $\nabla$ and the derivative $D_t$ along curves.

::: definition def:rgeo-geodesic (Geodesic)
A smooth curve $\gamma \colon I \to M$ on an interval $I$ is a **Riemannian geodesic** if $D_t \gamma' = 0$ on $I$.
:::

We say "geodesic" for short. By @eq:lcc-along-chart a curve with the coordinates $x^k(t)$ is a geodesic exactly if
$$ \ddot{x}^k + \Gamma^k_{ij}(x) \, \dot{x}^i \dot{x}^j = 0 \qquad (k = 1, \dots, n) . $$ {#eq:rgeo-geodesic}
For a surface in $\mathbb{R}^3$ this is @def:geo-geodesic. Three facts follow from the definition.

- *Constant speed.* The connection is metric, so $\frac{d}{dt} \langle \gamma', \gamma' \rangle = 2 \langle D_t \gamma', \gamma' \rangle = 0$. A geodesic with speed $0$ is a constant curve.
- *Change of time.* If $\gamma$ is a geodesic, then so is $t \mapsto \gamma(at + b)$, since its second derivative is $a^2 D_t \gamma' = 0$. No other change of time is allowed when $\gamma$ is not constant: for $c = \gamma \circ \tau$ we get $D_t c' = \tau'' \gamma'(\tau)$.
- *Isometries.* A local isometry commutes with $D_t$ (@sec:lcc-levi-civita). So it maps geodesics to geodesics, and a curve is a geodesic if its image is one.

::: example ex:rgeo-half-plane (A line in the half-plane)
In the half-plane with the metric $(dx^2 + dy^2)/y^2$ take $\gamma(t) = (0, e^t)$. By @eq:lcc-half-plane-gamma the first equation of @eq:rgeo-geodesic holds because $\dot{x} = 0$, and the second one is
$$ \ddot{y} - \frac{\dot{y}^2}{y} = e^t - \frac{e^{2t}}{e^t} = 0 . $$
So $\gamma$ is a geodesic. Its speed is $\dot{y}/y = 1$. Hence the part between the heights $1$ and $2$ has the length $\log 2$, and the line is infinitely long in both directions.
:::

## Existence and the flow

The equation @eq:rgeo-geodesic has the order two. We write it as an equation of the first order for the point and the velocity together. The pair is a point of $TM$, so the geodesics become the integral curves of one vector field on $TM$.

::: theorem thm:rgeo-geodesic-flow (The geodesic flow)
Let $M$ be a Riemannian manifold.

1. For each $v \in T_pM$ there is exactly one geodesic $\gamma_v \colon I_v \to M$ with $\gamma_v(0) = p$ and $\gamma_v'(0) = v$ on an open interval $I_v$ that is as large as possible. Each geodesic on an interval around $0$ with the same start is a restriction of $\gamma_v$.
2. The set $\{(t, v) : v \in TM, \, t \in I_v\}$ is open in $\mathbb{R} \times TM$, and $(t, v) \mapsto \gamma_v'(t) \in TM$ is smooth on it. It is the flow of a smooth vector field on $TM$.
3. For $s, t \in \mathbb{R}$ we have $\gamma_{sv}(t) = \gamma_v(st)$ whenever one of the two sides is defined.
4. If $M$ is compact, then $I_v = \mathbb{R}$ for all $v$.
:::

::: proof
A chart $U$ of $M$ gives the coordinates $(x, y)$ on $TU$, for the vector $y^k \partial_k$ at $x$. Define on $TU$
$$ Z = y^k \frac{\partial}{\partial x^k} - \Gamma^k_{ij}(x) \, y^i y^j \frac{\partial}{\partial y^k} . $$ {#eq:rgeo-geodesic-field}
A curve $(x(t), y(t))$ is an integral curve of $Z$ exactly if $\dot{x} = y$ and $\dot{y}^k = -\Gamma^k_{ij} y^i y^j$. So the integral curves of $Z$ are exactly the curves $\gamma'$ for the geodesics $\gamma$ in $U$. This description uses no chart. Let two charts give the fields $Z$ and $\tilde{Z}$, and let $\gamma$ be a geodesic with $\gamma'(0) = v$. Both fields at $v$ are the velocity of the curve $\gamma'$ in $TM$. So the fields agree, and $Z$ is a smooth field on all of $TM$.

By @thm:vff-fundamental-flows the field $Z$ has a flow on an open set of $\mathbb{R} \times TM$, and it is smooth there. The integral curve that starts at $v$ is defined on a largest open interval $I_v$. Its projection to $M$ is $\gamma_v$. This proves 1 and 2.

For 3, the curve $t \mapsto \gamma_v(st)$ is a geodesic with the velocity $sv$ at $0$, so it is a restriction of $\gamma_{sv}$. For $s \ne 0$ apply this to $sv$ and $1/s$ to get the other direction. For $s = 0$ both sides are $p$ for all $t$.

For 4, let $r = |v|$. If $r = 0$, the geodesic is constant. If $r > 0$, the set $\{w \in TM : |w| = r\}$ is compact because $M$ is compact. The curve $\gamma_v'$ stays in it, since the speed is constant. An integral curve that stays in a compact set is defined for all times (@prop:vff-escape).
:::

The flow in part 2 is the **geodesic flow** of $M$, and $Z$ is the geodesic field. Since geodesics have constant speed, the flow maps the unit tangent bundle $UM = \{v \in TM : |v| = 1\}$ to itself. If $M$ is not compact, a geodesic can stop. In the open unit disc with the metric of $\mathbb{R}^2$, the geodesic from $0$ with $|v| = 1$ is $tv$ with $I_v = (-1, 1)$. Chapter 6 describes the manifolds on which each geodesic runs for all times.

## The model spaces

::: proposition prop:rgeo-model-geodesics (Geodesics of the model spaces)
Let $p \in M$ and $v \in T_pM$ with $|v| = 1$. The geodesic $\gamma_v$ is
$$ p + tv \ \text{ in } \mathbb{R}^n, \qquad \cos t \, p + \sin t \, v \ \text{ in } S^n, \qquad \cosh t \, p + \sinh t \, v \ \text{ in } \mathbb{H}^n , $$ {#eq:rgeo-models}
for all $t \in \mathbb{R}$. Here $S^n \subset \mathbb{R}^{n+1}$ is the unit sphere, and $\mathbb{H}^n \subset \mathbb{R}^{n,1}$ is the hyperboloid of @def:rmet-hyperbolic-space. So the geodesics of $S^n$ and $\mathbb{H}^n$ run in the sections by the planes through $0$.
:::

::: proof
In $\mathbb{R}^n$ all $\Gamma^k_{ij}$ are $0$, and $\ddot{x} = 0$ has the solutions $p + tv$. For the other two spaces we use a reflection. Let $\langle \cdot, \cdot \rangle_*$ be the inner product of $\mathbb{R}^{n+1}$, or the Lorentz form of $\mathbb{R}^{n,1}$. Let $P$ be the plane spanned by $p$ and $v$. The form is nondegenerate on $P$, because $\langle p, p \rangle_* = \pm 1$, $\langle v, v \rangle_* = 1$ and $\langle p, v \rangle_* = 0$. So there is a linear map $A$ with $A = 1$ on $P$ and $A = -1$ on the orthogonal complement of $P$. It keeps the form and fixes $p$. So it maps $S^n$, or the sheet $\mathbb{H}^n$, to itself, and it is an isometry there.

The curve $A \circ \gamma_v$ is a geodesic with the start $Av = v$. By uniqueness $A \gamma_v(t) = \gamma_v(t)$, so $\gamma_v$ stays in $P$. Write $\gamma_v = a p + b v$. On $S^n$ we have $a^2 + b^2 = 1$ and $a'^2 + b'^2 = 1$, with $a(0) = 1$, $b(0) = 0$ and $b'(0) = 1$. So $a = \cos t$ and $b = \sin t$. On $\mathbb{H}^n$ we have $a^2 - b^2 = 1$, $a > 0$ and $b'^2 - a'^2 = 1$. Put $b = \sinh \tau(t)$ and $a = \cosh \tau(t)$. Then $\tau'^2 = 1$, so $\tau = t$. This proves the formulas for $t \in I_v$. The curves in @eq:rgeo-models have the same form when you start at another of their points, so they are geodesics for all $t$.
:::

In the half-plane these curves are the vertical lines and the half circles with centre on the axis $y = 0$ (@thm:ccs-hyperbolic-geodesics).

::: example ex:rgeo-torus-line (Lines on the flat torus)
The projection $\mathbb{R}^2 \to T = \mathbb{R}^2/\mathbb{Z}^2$ is a local isometry. So the geodesics of the square torus are the images of the straight lines. Consider the line $t \mapsto (t, mt)$ of slope $m$. It comes back to its start exactly if some $t > 0$ has $t \in \mathbb{Z}$ and $mt \in \mathbb{Z}$, that is, if $m$ is rational. For $m = a/b$ in lowest terms with $b > 0$ the first such time is $t = b$, and the length is $\sqrt{a^2 + b^2}$. A vertical line closes too.

If $m$ is irrational, the line is dense in $T$. It meets the circle $x = 0$ at the heights $km$ modulo $1$ for $k \in \mathbb{Z}$, and these are all different. Among $N + 1$ of them, two are at a distance at most $1/N$. So for some $j \ne 0$ the number $jm$ is at a distance $\delta$ from an integer, with $0 < \delta \le 1/N$. The multiples of $jm$ then come within $1/N$ of each point of the circle. So the heights are dense, and when you move the circle along the line you get all of $T$. @fig:rgeo-torus-line shows both cases.
:::

::: figure fig:rgeo-torus-line {fig=g8-rgeo-torus-line width=0.9}
Geodesics on the square torus, drawn in the square $[0, 1]^2$ whose opposite sides are glued. (a) The slope $\frac23$. The geodesic closes after three times across, with the length $\sqrt{13} = 3.606$. (b) The slope $\frac{\sqrt5 - 1}{2} = 0.618\dots$, the first $25$ times across. It never closes, and longer parts fill the square more and more densely.
:::

::: pitfall pit:rgeo-parameter (A geodesic is a curve with a time)
"The half circle is a geodesic of the half-plane" is short for "the half circle, with constant speed, is a geodesic". With a parameter of another kind the curve runs through the same set, but it does not satisfy @eq:rgeo-geodesic. @exr:rgeo-reparametrize says which equation allows each parameter.
:::

::: check chk:rgeo-geodesics
1. Give all geodesics of $\mathbb{R}$ with the metric $e^{2x} dx^2$. For which times are they defined?
2. Let $\gamma$ be a geodesic with $\gamma(0) = \gamma(1)$. Must it be closed, that is, is $\gamma(t + 1) = \gamma(t)$ for all $t$?
3. On which time interval is $\gamma_{3v}$ defined, if $\gamma_v$ is defined on $(-1, 6)$?
:::
