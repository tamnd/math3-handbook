---
title: Morse-Smale systems
---

On a surface, a stable flow has finitely many equilibria and periodic orbits, all hyperbolic, and no saddle connections. In higher dimensions a stable manifold and an unstable manifold can meet without being fragile, provided they meet transversally. This section states the conditions in general, checks them for a gradient flow on the torus, and explains why stable systems can still be complicated.

## The conditions

::: definition def:sst-morse-smale (Morse-Smale system)
A flow on a compact surface or a compact region of $\mathbb{R}^n$ is a **Morse-Smale system** if

1. its nonwandering points are the points of finitely many equilibria and periodic orbits, all of them hyperbolic;
2. for any two of these, the unstable manifold of the first and the stable manifold of the second meet transversally (@def:stm-transverse) at every common point.

A diffeomorphism is a Morse-Smale system if the same holds with finitely many hyperbolic periodic points in place of the equilibria and periodic orbits.
:::

On a surface, condition 2 says that there is no saddle connection. Indeed the unstable manifold of a saddle and the stable manifold of a saddle are curves, and if they meet at a point $x$, they contain the orbit of $x$. Both are then tangent to the vector field at $x$, so their tangent lines coincide and do not span the plane. Other meetings, such as an unstable curve entering the open basin of a sink, are transverse. So on a compact orientable surface the conditions of @thm:sst-peixoto say exactly that the flow is Morse-Smale. The diffeomorphisms of @thm:sst-interval are the increasing Morse-Smale diffeomorphisms of an interval.

## Gradient flows

Let $V$ be a $C^2$ function on the torus, that is a function on $\mathbb{R}^2$ of period $1$ in each variable. Its gradient flow is $x' = -\nabla V(x)$, as in @def:lyap-gradient-system. Along a solution, $\frac{d}{dt} V(x(t)) = -|\nabla V(x(t))|^2$, so $V$ decreases strictly except at the critical points, which are the equilibria. The linearization at a critical point is $-\operatorname{Hess} V$, a symmetric matrix with real eigenvalues. A critical point is *nondegenerate* if the Hessian is invertible, and then the equilibrium is hyperbolic: a source at a maximum, a sink at a minimum and a saddle at a saddle point of $V$.

A gradient flow has no periodic orbits, since $V$ decreases. Its nonwandering points are the critical points. Indeed, if $x$ is not critical, then $V(\varphi_1(x)) < V(x)$, and by continuity there is a neighbourhood $U$ of $x$ with $V(\varphi_1(y)) < \inf_U V$ for $y \in U$. Since $V$ decreases along orbits, $\varphi_t(U)$ misses $U$ for all $t \ge 1$. So a gradient flow whose critical points are nondegenerate satisfies condition 1, and it is Morse-Smale when its stable and unstable manifolds meet transversally.

::: example ex:sst-torus-gradient (A gradient flow on the torus)
Let $V(x, y) = \cos 2\pi x + \cos 2\pi y$ on the torus. Its gradient flow is
$$ x' = 2\pi \sin 2\pi x , \qquad y' = 2\pi \sin 2\pi y . $$ {#eq:sst-torus-flow}
The critical points are the points with $\sin 2\pi x = \sin 2\pi y = 0$: the maximum $(0, 0)$ with $V = 2$, the minimum $(\frac12, \frac12)$ with $V = -2$, and the saddles $(\frac12, 0)$ and $(0, \frac12)$ with $V = 0$. The linearization at $(a, b)$ is $\operatorname{diag}(4\pi^2 \cos 2\pi a, \, 4\pi^2 \cos 2\pi b)$, so all four are hyperbolic. The two equations are separate, and $\tan \pi x(t) = e^{4\pi^2 t} \tan \pi x(0)$, so the orbits are the curves $\tan \pi y = k \tan \pi x$.

At the saddle $(\frac12, 0)$ the $x$-direction contracts and the $y$-direction expands. Its unstable manifold is the circle $x = \frac12$ without the minimum, and its stable manifold is the circle $y = 0$ without the maximum. For the saddle $(0, \frac12)$ the roles are exchanged: the unstable manifold is the circle $y = \frac12$ and the stable manifold the circle $x = 0$, without the minimum and the maximum. The unstable manifold of each saddle misses the stable manifold of the other, and every other meeting is with the open stable set of the minimum or the open unstable set of the maximum. So the flow is Morse-Smale (@fig:sst-morse-smale).
:::

::: figure fig:sst-morse-smale {fig=n10-sst-morse-smale width=0.55}
The gradient flow @eq:sst-torus-flow of $V = \cos 2\pi x + \cos 2\pi y$ on the torus, drawn on the unit square with opposite edges glued. The four corners are one point, the maximum (open dot), and the centre is the minimum (dot). The unstable manifolds of the saddles $(\frac12, 0)$ and $(0, \frac12)$ are the lines $x = \frac12$ and $y = \frac12$ (accent), and their stable manifolds are the edges (dashed). The grey orbits run from the maximum to the minimum.
:::

Not every gradient flow is Morse-Smale. Stand a torus of revolution upright on a table, and let $V$ be the height. Its four critical points are the bottom and the top of the torus and the bottom and the top of the hole. The two critical points on the hole are saddles, and the inner circle of the hole consists of two orbits that run from the upper saddle down to the lower one. These are saddle connections, so the flow is not Morse-Smale, and a slight tilt of the torus breaks them (@exr:sst-upright-torus).

## The theorem of Palis and Smale

::: theorem thm:sst-palis-smale (Morse-Smale systems are stable)
A Morse-Smale flow on a compact manifold, and a Morse-Smale diffeomorphism of a compact manifold, is structurally stable.
:::

The theorem is due to Palis and Smale [@palis1970], and it is stated here without proof. The proof extends Peixoto's proof of @thm:sst-peixoto. Near each equilibrium and periodic orbit the Hartman-Grobman theorem gives a conjugacy. Transversality lets one extend it along the stable and unstable manifolds, from the sources towards the sinks, while the manifolds of a nearby system stay transverse. In the plane and on orientable surfaces Morse-Smale flows are dense, by Peixoto's theorem.

In higher dimensions they are not, and stable systems can be much more complicated. The cat map is structurally stable by @thm:sst-cat-map, but its periodic points are dense, so every point is nonwandering and it is not Morse-Smale. It is the simplest example of a diffeomorphism that is hyperbolic at every point. Anosov [@anosov1967] proved that all such diffeomorphisms and flows are structurally stable, among them the geodesic flows of surfaces of negative curvature. A transverse homoclinic point (@sec:stm-homoclinic) survives a small change of a map, and Chapter 9 shows that near it there is a horseshoe with infinitely many periodic points. So the maps with a transverse homoclinic point form an open set, and none of them is Morse-Smale. Smale's survey [@smale1967] proposed hyperbolicity of the set of nonwandering points, not finiteness, as the condition for stability, and this programme shaped the subject for the next decades.

::: check chk:sst-morse-smale
1. Find the critical points of $V(x, y) = \cos 2\pi x$ on the torus. Are they nondegenerate?
2. For @eq:sst-torus-flow, which orbit runs through $(\frac14, \frac14)$, and where does it start and end?
3. Why can a sink and a source never form a saddle connection in the sense of @def:sst-saddle-connection?
:::
