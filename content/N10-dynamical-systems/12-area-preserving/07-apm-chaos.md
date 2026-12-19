---
title: Chaos in conservative systems
---

The forced pendulum $\theta'' + \sin\theta = 0.2\cos t$ of @fig:stm-homoclinic has the Hamiltonian $H = \frac12 v^2 - \cos\theta - 0.2\,\theta\cos t$, with $v = \theta'$, of period $2\pi$ in $t$. By @sec:apm-liouville its Poincaré map keeps area. Its saddle near $(\pi, 0)$ has the multipliers about $531$ and $1/531$, whose product is $1$ as @thm:apm-eigenvalues demands. The stable and unstable curves of the saddle cross transversally (@thm:stm-melnikov), and the Smale-Birkhoff theorem (@thm:hors-smale-birkhoff) puts a horseshoe near each homoclinic point. In @fig:stm-tangle the lobes between consecutive crossings stretch and fold, and since the map keeps area, each lobe has the area of its image.

So an area-preserving map can have both kinds of orbit side by side. Near an elliptic point that is stable, invariant circles enclose islands of regular motion. Around them the homoclinic tangles of the hyperbolic orbits fill a chaotic sea, in which orbits wander and nearby orbits separate exponentially. @fig:apm-standard shows the mix for the standard map: at $K = 0.5$ most of the cylinder is regular, at $K = 0.97$ islands and sea share it, and at $K = 2$ the sea covers more than half of it.

## The Hénon-Heiles system

Hénon and Heiles studied the motion of a star in the plane of a galaxy with the Hamiltonian [@henon1964]
$$ H = \tfrac12 (p_x^2 + p_y^2) + \tfrac12 (x^2 + y^2) + x^2 y - \tfrac13 y^3 . $$ {#eq:apm-henon-heiles}
They asked whether it has a second first integral, besides $H$, as the two oscillators of @ex:apm-oscillators do. On the level set $H = E$ the plane $x = 0$ with $p_x > 0$ is a section, and $p_x$ is fixed there by $y$ and $p_y$. By @thm:apm-poincare-section its Poincaré map keeps the area $dy \, dp_y$. A second integral would make every orbit lie on a curve. For small $E$ they found curves everywhere they looked. At $E = 1/8$, @fig:apm-henon-heiles shows curves round the islands and a sea that the chaotic orbits fill. The picture is evidence that no second integral exists.

::: figure fig:apm-henon-heiles {fig=n10-apm-henon-heiles panels=1 width=1.0}
The section $x = 0$, $p_x > 0$ of the Hénon-Heiles system at the energy $1/8$, with the coordinates $(y, p_y)$. $29$ orbits, $1500$ crossings each, by the Runge-Kutta method with step $0.04$, the energy kept to $10^{-5}$. Dark: the $19$ regular orbits, on invariant curves round islands. Light: the $10$ chaotic orbits, which cover more than $0.45$ of the cells inside the boundary curve.
:::

The Hénon map of @def:hors-henon-map has the determinant $-b$, and keeps area when $b = -1$. It is then a quadratic area-preserving map of the plane, a model of a Poincaré map like this one, and for suitable $a$ it too shows islands and a sea.

## Arnold diffusion

With two degrees of freedom the energy level has dimension $3$, and the invariant tori of the KAM theorem, whose sections are curves like those of @thm:apm-kam, have dimension $2$. They divide the level, so an orbit between two tori stays there forever. With $n \ge 3$ degrees of freedom the level has dimension $2n - 1$ and the tori have dimension $n$, which is too small to divide it. Arnold gave in 1964 an example in which orbits drift a long way through the gaps between the tori, now called Arnold diffusion [@meiss1992]. This is the setting of the stability of the solar system, the subject of C20, Mathematics of the Earth and the Sky.

::: check chk:apm-chaos
1. Why can a Poincaré map of a Hamiltonian system with two degrees of freedom not have a hyperbolic fixed point with multipliers $2$ and $3$?
2. Show that the Hénon map with $b = -1$ keeps area and orientation.
3. Which orbits of @fig:apm-billiard-phase are chaotic?
:::
