---
title: "Link: waves on a disc and in a ball"
---

In @sec:bsfn-opening we took the modes of the drum from N4. Here is the way from the equation of the membrane to the modes. The same way works for a ball in space, and there the orders $n + \frac12$ of @sec:bsfn-addition come up by themselves.

## Waves on a disc and in a ball {#sec:bsfn-link-ball link=N9}

A membrane over the unit disc $B$ moves by $u_{tt} = \Delta u$ with $u = 0$ on the rim, in units where the speed is 1. [[separation-of-variables-pde|Separation of variables]] looks for solutions $u = R(r) \, \Theta(\theta) \, T(t)$. The three factors then have equations of their own:
$$ T'' = -\lambda T , \qquad \Theta'' = -n^2 \, \Theta , \qquad r^2 R'' + r R' + (\lambda r^2 - n^2) R = 0 . $$
The period $2\pi$ makes $n$ an integer. Only $\lambda > 0$ is possible, as the proof of @thm:psv-disc shows. A solution $R$ that is bounded at 0 is a multiple of $J_n(\sqrt\lambda \, r)$, and the rim gives $\sqrt\lambda = j_{n,k}$ (@sec:psv-disc). @thm:psv-disc proves that the modes are complete with the spectral theorem for a compact operator. Our @thm:bsfn-complete gives the same result by complex analysis, and it holds for all orders $\nu > -1$. The ball in space needs orders that are not integers.

Let now $B$ be the unit ball in $\mathbb{R}^3$ and $S$ its boundary. In place of $\cos n\theta$ and $\sin n\theta$ we take a [[spherical-harmonic|spherical harmonic]] $Y$ of degree $l$. As a function that is constant on rays it satisfies $-\Delta Y = \frac{l(l+1)}{r^2} Y$ (@prop:psv-dimension). So for $u = R(r) \, Y$ the equation $-\Delta u = \lambda u$ becomes
$$ r^2 R'' + 2r R' + \big( \lambda r^2 - l(l + 1) \big) R = 0 . $$
For $\lambda = \kappa^2$ with $\kappa > 0$ this is the equation of the function $j_l(\kappa r)$ of @def:bsfn-spherical. So with the zeros of $J_{l+1/2}$ we get the modes
$$ u(x) = j_l(j_{l+1/2,k} \, r) \; Y\big( \tfrac xr \big) , \qquad -\Delta u = j_{l+1/2,k}^2 \, u , \qquad u = 0 \text{ on } S . $$ {#eq:bsfn-ball-modes}
They have derivatives of all orders at 0 too. For $j_l(\kappa r)$ is $r^l$ times a power series in $r^2$, and $r^l \, Y(x/r)$ is a polynomial.

*All modes.* Let $Y$ run through an orthonormal basis of the spherical harmonics of each degree. We show that the modes @eq:bsfn-ball-modes are complete in $L^2(B)$. Let $f \in L^2(B)$ be orthogonal to all of them, and for one $Y$ of degree $l$ put $g(r) = \int_S f(r\omega) \, \overline{Y(\omega)} \, dS(\omega)$. By the Cauchy-Schwarz inequality $\int_0^1 |g(r)|^2 r^2 \, dr < \infty$, so $\sqrt r \, g(r)$ is in $L^2((0, 1), r \, dr)$. For each $k$ we have, with a constant $c_k \ne 0$,
$$ 0 = \int_0^1 g(r) \, j_l(j_{l+1/2,k} r) \, r^2 \, dr = c_k \int_0^1 \sqrt r \, g(r) \; J_{l+1/2}(j_{l+1/2,k} r) \, r \, dr . $$
By @thm:bsfn-complete with $\nu = l + \frac12$ we get $g = 0$ almost everywhere. This holds for each of the countably many $Y$. So for almost every $r$ the function $f(r\omega)$ is orthogonal to all spherical harmonics, and by @thm:psv-spherical-harmonics it is 0 almost everywhere on $S$. Hence $f = 0$.

So the tones of a ball with $u = 0$ on the boundary are the zeros of the functions $J_{l+1/2}$, each with the multiplicity $2l + 1$:

| $l$ | lowest $j_{l+1/2,k}$ | multiplicity | ratio to the lowest tone |
|---|---|---|---|
| 0 | $j_{1/2,1} = \pi = 3.14159$ | 1 | $1$ |
| 1 | $j_{3/2,1} = 4.49341$ | 3 | $1.43030$ |
| 2 | $j_{5/2,1} = 5.76346$ | 5 | $1.83457$ |
| 0 | $j_{1/2,2} = 2\pi = 6.28319$ | 1 | $2$ |

The tones with $l = 0$ are in the ratio $1 : 2 : 3 : \cdots$, as for a string. The reason is that $r u$ solves the equation of the string if $u$ depends only on $r$ and $t$. For the drum the tones are not in such a ratio, and @ex:psv-drum shows what follows for the ear.

Nothing later depends on this section.

::: check chk:bsfn-link-ball
1. Which condition on $R$ at $r = 0$ removes the second solution of the equation for $R$ in the ball? How does the second solution for $l = 0$ look?
2. The condition on the boundary is now $\frac{\partial u}{\partial r} = 0$, as for sound in a closed ball. Which equation gives the tones with $l = 0$?
:::
