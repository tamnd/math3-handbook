---
title: Symmetric spaces
---

::: definition def:rsym-symmetric-space (Symmetric space)
Let $M$ be a connected Riemannian manifold and $p \in M$. A *symmetry at $p$* is an isometry $s_p \colon M \to M$ with $s_p(p) = p$ and $d(s_p)_p = -1$. A **symmetric space** is a connected Riemannian manifold that has a symmetry at each of its points.
:::

An isometry is known from its value and its derivative at one point (@thm:rgeo-isometry-rigidity). So there is at most one symmetry at $p$, and $s_p \circ s_p = \mathrm{id}$. For each isometry $\varphi$ of $M$
$$ \varphi \circ s_p \circ \varphi^{-1} = s_{\varphi(p)} , $$ {#eq:rsym-conjugate}
since the left side has the fixed point $\varphi(p)$ and the derivative $-1$ there. An isometry takes geodesics to geodesics, so
$$ s_p(\exp_p v) = \exp_p(-v) $$ {#eq:rsym-exp}
whenever $\exp_p$ is defined at $v$.

::: theorem thm:rsym-homogeneous (Symmetric spaces are homogeneous)
A symmetric space $M$ is complete, and for all $x, y \in M$ there is an isometry $\varphi$ with $\varphi(x) = y$.
:::

*Plan:* turn a geodesic round near its end, and it goes on. Then turn a shortest geodesic round at its middle.

::: proof
Let $\gamma \colon [0, b) \to M$ be a geodesic with $b < \infty$. Choose $t_0$ with $\frac{b}{2} < t_0 < b$, and let $s$ be the symmetry at $\gamma(t_0)$. The curve $c(t) = s(\gamma(2t_0 - t))$ is a geodesic on $(2t_0 - b, 2t_0]$. It has $c(t_0) = \gamma(t_0)$ and $c'(t_0) = ds(-\gamma'(t_0)) = \gamma'(t_0)$. So $c$ continues $\gamma$ up to the time $2t_0 > b$. Hence each geodesic runs for all times, and $M$ is complete by @thm:hori-hopf-rinow.

Let $x \ne y$. By the same theorem there is a shortest geodesic from $x$ to $y$. Let $m$ be its middle. By @eq:rsym-exp the symmetry at $m$ takes $x$ to $y$.
:::

So a symmetric space is a [[homogeneous-riemannian-manifold|homogeneous]] manifold. The converse is false: @ex:rsym-lens gives a homogeneous space that is not symmetric.

## Moving along a geodesic

In $\mathbb{R}^n$ two reflections in points give a translation: $2q - (2p - x) = x + 2(q - p)$. We do the same along a geodesic.

::: definition def:rsym-transvection (Transvection)
Let $M$ be a symmetric space and $\gamma \colon \mathbb{R} \to M$ a geodesic that is not constant. For $t \in \mathbb{R}$ the isometry
$$ \tau_t = s_{\gamma(t/2)} \circ s_{\gamma(0)} $$ {#eq:rsym-transvection}
is a **transvection of a symmetric space**, along $\gamma$.
:::

::: figure fig:rsym-transvection {fig=g8-rsym-transvection width=1.0}
A transvection of the hyperbolic plane along the geodesic $\gamma$. (a) The flag at $\gamma(0)$, its image under $s_{\gamma(0)}$ (light), and then the image under $s_{\gamma(t/2)}$, for $t = 1.6$. (b) The images of the flag under $\tau_t$ for $t = -1.6, 0, 1.6$, and the orbits of three points. Only the orbit $\gamma$ is a geodesic.
:::

::: proposition prop:rsym-transvection (Transvections)
Let $\tau_t$ be the transvections along $\gamma$.

1. $\tau_t(\gamma(s)) = \gamma(s + t)$, and the derivative of $\tau_t$ at $\gamma(s)$ is the parallel transport along $\gamma$ from $\gamma(s)$ to $\gamma(s + t)$.
2. $\tau_s \circ \tau_t = \tau_{s + t}$, and $(t, x) \mapsto \tau_t(x)$ is smooth. The velocity $X$ of this flow is a Killing field with $X = \gamma'$ and $\nabla X = 0$ along $\gamma$.
:::

::: proof
*Part 1.* By @eq:rsym-exp $s_{\gamma(a)}(\gamma(s)) = \gamma(2a - s)$. So $\tau_t(\gamma(s)) = s_{\gamma(t/2)}(\gamma(-s)) = \gamma(s + t)$. Let $E$ be a parallel field along $\gamma$. An isometry takes parallel fields to parallel fields. So $s \mapsto d(s_{\gamma(a)}) E(s)$ is parallel along $s \mapsto \gamma(2a - s)$, and at $s = a$ it is $-E(a)$. Hence $d(s_{\gamma(a)}) E(s) = -E(2a - s)$. Two such steps give $d\tau_t E(s) = E(s + t)$.

*Part 2, the group law.* By part 1 the isometries $\tau_s \circ \tau_t$ and $\tau_{s + t}$ have the same value and the same derivative at $\gamma(0)$. So they are equal.

*Smoothness.* Call $x \in M$ good if $\tau_t(x)$ and $d(\tau_t)_x$ depend smoothly on $t$. By part 1 the point $\gamma(0)$ is good. If $x$ is good and $B$ is a normal ball around $x$, then $\tau_t(\exp_x w) = \exp_{\tau_t(x)}(d(\tau_t)_x w)$ is smooth in $(t, w)$, so $\tau$ is smooth on $\mathbb{R} \times B$ and all points of $B$ are good. By homogeneity there are normal balls of one radius around all points. So the set of good points is open and closed, and it is $M$.

*The field.* The flow $\tau$ consists of isometries, so $X$ is a Killing field, and $X_{\gamma(s)} = \gamma'(s)$ by part 1. Let $v \in T_{\gamma(s)}M$, and let $c$ be a curve with $c'(0) = v$. By @eq:lcc-symmetry $\nabla_v X = D_u \partial_t \tau_t(c(u)) = D_t \partial_u \tau_t(c(u)) = D_t \, d\tau_t(v)$ at $t = u = 0$. This is $0$, since $t \mapsto d\tau_t(v)$ is parallel.
:::

So parallel transport along a geodesic is the derivative of a motion of the whole space. @exr:rsym-transport uses this for closed broken geodesics.

## Two families of examples

::: example ex:rsym-group (Compact groups)
Let $G$ be a connected Lie group with a bi-invariant metric. Each compact connected Lie group has one (@prop:rmet-biinvariant). The inversion $s_e(x) = x^{-1}$ has the derivative $-1$ at $e$. For $h \in G$ we have $x^{-1} = h^{-1} (x h^{-1})^{-1}$. So the derivative of $s_e$ at $h$ is the derivative of a right translation, then $-1$ on $T_eG$, then the derivative of a left translation. Hence $s_e$ is an isometry. The symmetry at $g$ is
$$ s_g(x) = g \, x^{-1} g . $$ {#eq:rsym-group-symmetry}
The curve $\gamma(t) = \exp(tX)$ is a geodesic, since $\nabla_X X = \frac{1}{2}[X, X] = 0$ (@prop:lcc-biinvariant). The transvections along it are $\tau_t(x) = \exp(\frac{t}{2}X) \, x \exp(\frac{t}{2}X)$.
:::

::: example ex:rsym-cpn (Complex projective space)
The group $\mathrm{U}(n + 1)$ acts on $\mathbb{CP}^n$ by isometries, and it moves each point to each other point. Let $p = [1 : 0 : \dots : 0]$. The diagonal matrix $\operatorname{diag}(1, -1, \dots, -1)$ gives the map
$$ [1 : z_1 : \dots : z_n] \mapsto [1 : -z_1 : \dots : -z_n] . $$
In the chart $z$ it is $z \mapsto -z$. So it is the symmetry at $p$, and $\mathbb{CP}^n$ is a symmetric space. Its fixed points are $p$ and all points $[0 : z_1 : \dots : z_n]$, which form a $\mathbb{CP}^{n-1}$.
:::

A symmetry can have other fixed points than $p$, but $p$ is always isolated among them, by @eq:rsym-exp.

::: check chk:rsym-definition
1. Where does the proof of @thm:rsym-homogeneous use $t_0 > \frac{b}{2}$?
2. Is an open ball of $\mathbb{R}^2$ a symmetric space?
3. What is $\tau_t$ on $S^2$ for $\gamma$ the equator? For which $t$ is $\tau_t = \mathrm{id}$?
:::
