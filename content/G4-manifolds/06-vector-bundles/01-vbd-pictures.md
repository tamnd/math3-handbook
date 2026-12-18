---
title: Two bundles over the circle
---

Before the definition, we look closely at the two families of lines of @fig:vbd-opening. Both are manifolds of dimension $2$ with a map onto the circle, and each fibre of the map is a line with the operations of a vector space.

## The cylinder and the Möbius band

::: example ex:vbd-cylinder (The cylinder)
Let $E_0 = S^1 \times \mathbb{R}$, with the projection $\pi(p, v) = p$. The fibre $\pi^{-1}(p) = \{ p \} \times \mathbb{R}$ is a line, and it is a vector space with $(p, v) + (p, w) = (p, v + w)$ and $c(p, v) = (p, cv)$. The map $s(p) = (p, 1)$ chooses one point in each fibre, and that point is never $0$.
:::

The Möbius band is a quotient. We describe its points by an angle $t$ and a height $v$, and we turn the height over after one turn of the angle.

::: example ex:vbd-mobius-band (The Möbius band)
On $\mathbb{R} \times \mathbb{R}$, identify $(t, v)$ with $(t + 2\pi, -v)$, and so with $(t + 2\pi m, (-1)^m v)$ for each integer $m$. Let $E_1$ be the set of the classes $[t, v]$, with the quotient topology, and let $\pi[t, v] = (\cos t, \sin t)$. This is well defined, since the angles $t$ and $t + 2\pi m$ give the same point of $S^1$. The fibre over $p = (\cos t, \sin t)$ is the set of the classes $[t, v]$ with $v \in \mathbb{R}$, a line. Its operations are
$$ [t, v] + [t, w] = [t, v + w] , \qquad c[t, v] = [t, cv] . $$ {#eq:vbd-mobius-operations}
They do not depend on the angle $t$ that names the point $p$: the angle $t + 2\pi$ turns all three heights over, and $-v - w = -(v + w)$.
:::

$E_1$ is the open Möbius band. It is the band of G1 (@fig:spq-mobius) with its height made infinite, the strip $[0, 2\pi] \times \mathbb{R}$ with its two ends glued by a flip. It is also the [[mobius-band|Möbius band]] of N2 without its edge.

Near each point, $E_1$ is a product. Fix an angle $t_0$, and let $J$ be the arc of the points $(\cos t, \sin t)$ with $t_0 < t < t_0 + 2\pi$, which is the circle without one point. Each class $[t, v]$ over $J$ has exactly one representative with its angle in the interval $(t_0, t_0 + 2\pi)$. So
$$ \Phi_J[t, v] = \big( (\cos t, \sin t), \, v \big) , \qquad t_0 < t < t_0 + 2\pi , $$ {#eq:vbd-mobius-chart}
is a bijection of $\pi^{-1}(J)$ onto $J \times \mathbb{R}$. It is linear on each fibre, by @eq:vbd-mobius-operations, and it is a homeomorphism, since the quotient map is open on the strip $(t_0, t_0 + 2\pi) \times \mathbb{R}$. Over $J$ the band is the product $J \times \mathbb{R}$, as the cylinder is.

## Sections

A section of $E_0$ or $E_1$ is a map $s \colon S^1 \to E$ with $\pi(s(p)) = p$ for each $p$, a choice of one point in each fibre. The cylinder has the section $p \mapsto (p, 1)$, and it has no zero. The band has none.

::: example ex:vbd-mobius-section (Each section of the band vanishes)
Let $s \colon S^1 \to E_1$ be a continuous section. For each $t$ write $s(\cos t, \sin t) = [t, f(t)]$, with the height $f(t)$ taken at the angle $t$. Near each $t$ the function $f$ is the second component of $\Phi_J \circ s$ for an arc $J$, so $f$ is continuous. The angle $t + 2\pi$ names the same point, so $[t + 2\pi, f(t + 2\pi)] = [t, f(t)] = [t + 2\pi, -f(t)]$, and
$$ f(t + 2\pi) = -f(t) . $$
If $f(0) = 0$, then $s$ vanishes at $(1, 0)$. If not, $f(0)$ and $f(2\pi)$ have opposite signs, and $f$ has a zero in $(0, 2\pi)$ by the intermediate value theorem. In both cases $s(p) = 0$ at some point $p$. In panel (b) of @fig:vbd-opening, $f(t) = 0.8\cos(t/2)$, which vanishes at $t = \pi$.
:::

So the cylinder and the band are different, though they agree near each point. A map $F \colon E_0 \to E_1$ with $\pi \circ F = \pi$ that is a linear isomorphism on each fibre would send the section $(p, 1)$ to a section of $E_1$ with no zero. So there is no such map, even a merely continuous one.

## The tangent bundle of the circle

The tangent bundle $TS^1$ of Chapter 2 is a family of lines over the circle. By @ex:tgt-circle-bundle the map $(p, c) \mapsto (p, c \, \partial_\theta|_p)$ is a diffeomorphism of $S^1 \times \mathbb{R}$ onto $TS^1$, and it is linear on each fibre. So $TS^1$ is the cylinder and not the band. As a set of vectors of the plane, $T_pS^1$ is the line through $p$ orthogonal to $p$, and $\partial_\theta|_p$ is the vector $(-y, x)$ at $p = (x, y)$.

These examples show the features of the general definition. A vector bundle of rank $k$ over $M$ is a family of vector spaces $E_p$ of dimension $k$, one for each $p \in M$, made into a manifold $E$. Over a small open set $U$ it is a product $U \times \mathbb{R}^k$ by a map that is linear on each fibre. Globally it can twist, and sections that are a basis at each point can fail to exist.

::: check chk:vbd-pictures
1. Is $[\pi, 2] = [-\pi, -2]$ in $E_1$? Is $[\pi, 2] = [3\pi, 2]$?
2. Which of $f(t) = \sin(t/2)$ and $f(t) = \sin t$ give a section $[t, f(t)]$ of $E_1$? Where does it vanish?
3. At $p = (0, 1)$, which number $c$ gives the vector $(-3, 0)$ of $T_pS^1$ as $c \, \partial_\theta|_p$?
:::
