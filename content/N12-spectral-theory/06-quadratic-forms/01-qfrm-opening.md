---
title: A drum with a corner
---

Let $U = (-1, 1)^2 \setminus ([0, 1] \times [-1, 0])$ be the L-shaped region made of three unit squares. Near the origin it is the sector $0 < \theta < 3\pi/2$. The function $w(r, \theta) = r^{2/3} \sin(2\theta/3)$ is the imaginary part of $z^{2/3}$, so it is harmonic in the sector and vanishes on its two edges. Let $\chi$ be smooth, $1$ for $|x| \le 1/4$ and $0$ for $|x| \ge 1/2$, and let $v = \chi w$. Then $v = 0$ on the boundary of $U$, and $\Delta v = w \Delta \chi + 2 \nabla \chi \cdot \nabla w$ is bounded, since it vanishes near the origin.

But $v$ is not in $H^2(U)$. With $f(z) = z^{2/3}$, $|\nabla w| = |f'(z)| = \frac{2}{3} r^{-1/3}$, and the second derivatives of $w = \operatorname{Im} f$ are $\pm \operatorname{Re} f''$ and $\pm \operatorname{Im} f''$, so the sum of their squares is $2 |f''|^2 = \frac{8}{81} r^{-8/3}$. In the area element $r \, dr \, d\theta$,
$$ r |\nabla w|^2 = \tfrac{4}{9} r^{1/3} , \qquad r \sum_{j, k} |\partial_j \partial_k w|^2 = \tfrac{8}{81} r^{-5/3} . $$
The first is integrable near $r = 0$ and the second is not (@fig:qfrm-corner).

::: figure fig:qfrm-corner {fig=n12-qfrm-corner width=0.95}
(a) The level lines of $w = r^{2/3} \sin(2\theta/3)$ in the sector $0 < \theta < 3\pi/2$. (b) The densities $r |\nabla w|^2 = \frac49 r^{1/3}$ and $r |D^2 w|^2 = \frac{8}{81} r^{-5/3}$ against $r$, on logarithmic axes.
:::

So the Dirichlet domain on $U$ is not contained in $H^2(U)$. The energy is known in advance, though, and the first eigenvalue should be the smallest energy of a unit vector:
$$ \lambda_1 = \min \Big\{ \int_U |\nabla u|^2 : \int_U |u|^2 = 1 \Big\} . $$
For the L-shape it is about $9.6397238440$ [@foxhenricimoler1967], at the function of @fig:qfrm-opening. How does an energy define a self-adjoint operator?
