---
title: A drum with a corner
---

Let $U = (-1, 1)^2 \setminus ([0, 1] \times [-1, 0])$ be the L-shaped region made of three unit squares. Its boundary has an inner corner at the origin, where the region fills the angle $3\pi/2$. In polar coordinates the region near the origin is the sector $0 < \theta < 3\pi/2$.

The function
$$ w(r, \theta) = r^{2/3} \sin(2\theta/3) $$
is the imaginary part of $z^{2/3}$, so it is harmonic in the sector, and it vanishes on the two edges $\theta = 0$ and $\theta = 3\pi/2$. Let $\chi$ be a smooth function that is $1$ for $|x| \le 1/4$ and $0$ for $|x| \ge 1/2$, and let $v = \chi w$. Then $v = 0$ on the boundary of $U$, and $\Delta v = w \Delta \chi + 2 \nabla \chi \cdot \nabla w$ is bounded, since it vanishes near the origin. So $v$ has every property that the Dirichlet problem asks for.

But $v$ is not in $H^2(U)$. With $f(z) = z^{2/3}$, $|\nabla w| = |f'(z)| = \frac{2}{3} r^{-1/3}$, and the second derivatives of $w = \operatorname{Im} f$ are $\pm \operatorname{Re} f''$ and $\pm \operatorname{Im} f''$, so the sum of their squares is $2 |f''|^2 = \frac{8}{81} r^{-8/3}$. In the area element $r \, dr \, d\theta$,
$$ r |\nabla w|^2 = \tfrac{4}{9} r^{1/3} , \qquad r \sum_{j, k} |\partial_j \partial_k w|^2 = \tfrac{8}{81} r^{-5/3} . $$
The first is integrable near $r = 0$ and the second is not (@fig:qfrm-corner). The energy $\int |\nabla v|^2$ is finite, and the second derivatives are not square integrable.

::: figure fig:qfrm-corner {fig=n12-qfrm-corner width=0.95}
(a) The level lines of $w = r^{2/3} \sin(2\theta/3)$ in the sector $0 < \theta < 3\pi/2$, at the levels $0.1, 0.2, \ldots, 0.9$. They crowd towards the corner. (b) The densities $r |\nabla w|^2 = \frac49 r^{1/3}$ and $r |D^2 w|^2 = \frac{8}{81} r^{-5/3}$ against $r$, on logarithmic axes. The first tends to $0$ at the corner and the second is not integrable there.
:::

So the domain of $-\Delta$ with the Dirichlet condition on $U$ cannot be a set of functions in $H^2(U)$: the function $v$ satisfies everything that the problem asks for, and it is not in $H^2(U)$. Chapter 2 found self-adjoint operators on an interval by boundary values of $u$ and $u'$. On $U$ there is no such list, because the domain is not known in advance.

The energy is known in advance. The membrane with the displacement $u$ stores the energy $\int_U |\nabla u|^2$, and the first eigenvalue should be the smallest energy of a unit vector:
$$ \lambda_1 = \min \Big\{ \int_U |\nabla u|^2 : \int_U |u|^2 = 1 \Big\} . $$
For the L-shape the minimum is about $9.6397238440$, the value of Fox, Henrici and Moler [@foxhenricimoler1967], and its minimizer is the function of @fig:qfrm-opening. This chapter starts from the energy and asks how an energy defines a self-adjoint operator.
