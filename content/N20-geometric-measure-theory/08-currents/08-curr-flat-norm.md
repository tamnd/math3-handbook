---
title: The flat norm, and codimension 1
---

Two parallel sheets at a small distance are nearly equal for every form, but the mass of their difference is the sum of the two areas. We need another distance. In this section all currents are on $\mathbb{R}^n$ and have compact support.

## The flat norm

::: definition def:curr-flat-norm (Flat norm)
Let $T \in \mathcal{D}_m(\mathbb{R}^n)$ have compact support and finite mass. The **flat norm** of $T$ is
$$ \mathbf{F}(T) = \inf \big\{ \mathbf{M}(A) + \mathbf{M}(B) : T = A + \partial B \big\} , $$ {#eq:curr-flat-norm}
over all currents $A$ of dimension $m$ and $B$ of dimension $m + 1$ with finite mass and compact support. For an integral current $T$ the number $\mathbf{F}_{\mathbb{Z}}(T)$ is the infimum over all integral currents $A$ and $B$ with $T = A + \partial B$.
:::

We may fill $T$ with $B$ and pay for the volume, or keep a part $A$ and pay for its area. The choice $B = 0$ gives $\mathbf{F}(T) \le \mathbf{M}(T)$. For integral $T$ we have $\mathbf{F}(T) \le \mathbf{F}_{\mathbb{Z}}(T) \le \mathbf{M}(T)$. Both numbers satisfy the triangle inequality. If $T$ is normal, then $\partial B = T - A$ and $\partial A = \partial T$ have finite mass, so $A$ and $B$ are normal.

For $T = A + \partial B$ and $\omega \in \mathcal{D}^m(\mathbb{R}^n)$ we have $T(\omega) = A(\omega) + B(d\omega)$. So
$$ |T(\omega)| \le \mathbf{F}(T) \, \max \big( \sup \lVert \omega \rVert, \ \sup \lVert d\omega \rVert \big) . $$ {#eq:curr-flat-bound}
Two facts follow. If $\mathbf{F}(T) = 0$, then $T = 0$, so $\mathbf{F}$ is a norm on the currents of finite mass and compact support. If $\mathbf{F}(T_j - T) \to 0$, then $T_j \to T$ weakly. A form with $\sup \lVert \omega \rVert \le 1$ and $\sup \lVert d\omega \rVert \le 1$ also proves a lower bound for $\mathbf{F}(T)$, and @exr:curr-flat-duality says that these bounds are sharp. Chapter 9 proves the converse for integral currents in a fixed ball with bounded $\mathbf{M}(T_j) + \mathbf{M}(\partial T_j)$: weak convergence then implies $\mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0$. The boundary is continuous, because $\partial T = \partial A$ for $T = A + \partial B$ gives $\mathbf{F}(\partial T) \le \mathbf{M}(A)$ for normal $T$, so $\mathbf{F}(\partial T) \le \mathbf{F}(T)$.

For the $k$ circles of @fig:curr-opening the discs are a filling, so the flat norm of their sum is at most $\frac{\pi}{k}$. For the tentacles the filling has the volume $\frac{\pi}{k^3}$.

::: example ex:curr-parallel (Two parallel segments)
Let $T = [\![(0, 0), (1, 0)]\!] - [\![(0, h), (1, h)]\!]$ with $h > 0$. Keep everything: the price is $2$. Or let $B$ be the rectangle between the segments. Then $A$ consists of the two short sides, and the price is $h + 2h$. So $\mathbf{F}_{\mathbb{Z}}(T) \le \min(2, 3h)$, while $\mathbf{M}(T) = 2$ for each $h$.

The number $3h$ is not the exact value. Replace each short side by an arc of a circle of radius $1$ that bends into the rectangle, for $h < 1$. The angle of an arc is $\varphi = 2 \arcsin \frac h2$. The two arcs have the length $2\varphi$, and the area of $B$ falls by $\varphi - \sin \varphi$. The price is $h + \varphi + \sin \varphi$. For $h = \frac12$ this is $1.489$, less than $3h = 1.5$.
:::

::: figure fig:curr-flat {fig=n20-curr-flat width=0.95}
(a) Two parallel segments with opposite directions. $B$ is the rectangle, and $A$ is the pair of short sides. (b) The same with arcs of radius $1$. They save more area than they add length.
:::

## Codimension 1

::: theorem thm:curr-codim-one (Integral currents of codimension 1) {lean="none: Mathlib has no currents and no sets of finite perimeter"}
Let $n \ge 2$ and let $T \in \mathcal{D}_{n-1}(\mathbb{R}^n)$ be integral with $\partial T = 0$. Then there is exactly one $u \in BV(\mathbb{R}^n)$ with compact support and values in $\mathbb{Z}$ such that $T = \partial \big( [\![\mathbb{R}^n]\!] \llcorner u \big)$. Let $E_j = \{u \ge j\}$ for $j \in \mathbb{Z}$. These sets are nested and have locally finite perimeter, and
$$ T = \sum_{j \in \mathbb{Z}} \partial [\![E_j]\!] , \qquad \lVert T \rVert = \sum_{j \in \mathbb{Z}} |D\mathbf{1}_{E_j}| , \qquad \mathbf{M}(T) = \sum_{j \in \mathbb{Z}} P(E_j) . $$ {#eq:curr-layers}
:::

::: proof
*The function.* The cone $S = C_0(T)$ is integral with $\partial S = T$ (@cor:curr-integral-cone). It has dimension $n$, so $S = [\![\mathbb{R}^n]\!] \llcorner u$ with $u \in BV(\mathbb{R}^n)$ by @thm:curr-top-dimension. Since $S$ is rectifiable, $u = \pm \theta$ on its set and $u = 0$ outside, so $u$ has whole values and compact support. If $u'$ is another such function, then $\partial([\![\mathbb{R}^n]\!] \llcorner (u - u')) = 0$. By @cor:curr-constancy $u - u'$ is constant, and the constant is $0$ because of the compact supports.

*The layers.* At each point $u = \sum_{j \ge 1} \mathbf{1}_{E_j} - \sum_{j \le 0} (1 - \mathbf{1}_{E_j})$, and the sums converge in $L^1$ because $u \in L^1(\mathbb{R}^n)$. The boundary of $[\![\mathbb{R}^n]\!]$ is $0$, so $-\partial([\![\mathbb{R}^n]\!] \llcorner (1 - \mathbf{1}_{E_j})) = \partial [\![E_j]\!]$. This gives the first formula in @eq:curr-layers.

*The mass.* By @thm:curr-top-dimension, $\lVert T \rVert = |Du|$. For $j - 1 \le t < j$ we have $\{u > t\} = E_j$. So the coarea formula [[thm:fper-coarea]] says for each Borel set $B$
$$ |Du|(B) = \int_{-\infty}^\infty |D\mathbf{1}_{\{u > t\}}|(B) \, dt = \sum_{j \in \mathbb{Z}} |D\mathbf{1}_{E_j}|(B) . $$
With $B = \mathbb{R}^n$ this is the formula for the mass. The sum is finite, so each $E_j$ has finite perimeter.
:::

So the layers do not cancel, although their boundaries may overlap. For a closed curve in the plane, $u$ is the winding number.

::: figure fig:curr-codim-one {fig=n20-curr-codim-one width=0.95}
(a) A closed curve with a small loop inside. The winding number is $1$ between the loops and $2$ in the small loop. (b) The two sets $E_1$ and $E_2$. Their boundaries together are the curve.
:::

The flat norm becomes a problem for functions too. Let $T$ be as in the theorem. If $T = A + \partial B$ with $B = [\![\mathbb{R}^n]\!] \llcorner v$, then the price is $|D(u - v)|(\mathbb{R}^n) + \int |v| \, dx$. So $\mathbf{F}(T)$ is the infimum of this sum over the functions $v \in BV(\mathbb{R}^n)$ with compact support.

::: check chk:curr-flat-norm
1. Show that $\mathbf{F}_{\mathbb{Z}}(\partial [\![D]\!]) \le \min(\pi r^2, 2 \pi r)$ for a disc $D$ of radius $r$. For which $r$ is the disc the better choice?
2. Let $T_j = [\![S]\!] - [\![S + \frac1j e_1]\!]$ for a circle $S$. Show that $\mathbf{F}(T_j) \to 0$. What is $\lim \mathbf{M}(T_j)$?
3. A closed curve in the plane winds once around a point $p$ and $-1$ times around a point $q$. In which of the sets $E_0$, $E_1$ do $p$ and $q$ lie?
:::
