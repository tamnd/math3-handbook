---
title: Exercises
---

::: exercise exr:svar-length-four {level=1}
An arc of length $4$ on $S^2$ is pushed by $0.1 \sin\frac{\pi t}{4}$. Compute the change of its length up to $O(\varepsilon^4)$, and compare it with the exact length $3.996175$.
:::

::: exercise exr:svar-sphere-radius {level=1}
Compare the bound of @thm:svar-bonnet-myers with the diameter for the sphere of radius $r$ in $\mathbb{R}^{n+1}$.
:::

::: exercise exr:svar-index-seven {level=1}
What is the index of a geodesic of length $7$ on $S^4$? From which length on is the index at least $10$?
:::

::: exercise exr:svar-which {level=1}
Which of $S^1 \times S^3$, $S^2 \times S^2$ and $T^3$ have a metric with $\operatorname{Ric} > 0$?
:::

::: exercise exr:svar-surface {level=2}
Let $\gamma$ be a geodesic of unit speed and length $L$ on a surface, $E$ a parallel unit field along it, $E \perp \gamma'$, and $V = fE$ with $f(0) = f(L) = 0$.

1. Show that the second variation of the length is $\int_0^L (f'^2 - Kf^2) \, dt$.
2. The equator of the spheroid with the half axes $1, 1, c$ has $K = \frac{1}{c^2}$. Up to which length is an arc of it shortest among near curves? For which $c$ is the half equator not shortest?
:::

::: exercise exr:svar-cut-examples {level=2}
Find $\operatorname{Cut}(p)$ for the cylinder $S^1 \times \mathbb{R}$ and for $\mathbb{R}P^2$. What is $M \setminus \operatorname{Cut}(p)$ in each case?
:::

::: exercise exr:svar-cut-symmetric {level=2}
Let $M$ be complete and connected, and let $q$ be the cut point of $p$ along $\gamma$. Show that $p$ is the cut point of $q$ along the reversed geodesic.
:::

::: exercise exr:svar-quotients {level=2}
Let $\Gamma \ne \{1\}$ be a finite group of isometries of $S^n$, $n \ge 2$, in which only $1$ has fixed points. Show that $\operatorname{diam}(S^n/\Gamma) < \pi$. So $S^n/\Gamma$ does not reach the bound of @thm:svar-bonnet-myers.
:::

::: exercise exr:svar-two-closed {level=2}
Show that two closed geodesics on a compact connected surface with $K > 0$ have a common point. They can cross themselves, so @thm:svar-frankel does not apply directly.
:::

::: exercise exr:svar-ricci-decay {level=3}
Let $M$ be complete and connected, $n \ge 2$, $p \in M$, $c > \frac14$ and $r_0 > 0$. Suppose that $\operatorname{Ric}(v, v) \ge (n - 1) \frac{c}{r^2} |v|^2$ at each point at the distance $r \ge r_0$ from $p$. Show that $M$ is compact. Use the function $f(t) = \sqrt{t} \sin(\alpha \log\frac{t}{a})$ on a ray. Show with @ex:svar-paraboloid that $c = \frac14$ is not enough.
:::

::: exercise exr:svar-weinstein {level=3}
Let $M$ be compact, connected and oriented, of even dimension, with positive sectional curvature. Let $\varphi$ be an isometry of $M$ that keeps the orientation. Show that $\varphi$ has a fixed point (Weinstein). Derive part 1 of @thm:svar-synge.
:::

::: exercise exr:svar-minimal {level=3}
A hypersurface is *minimal* if its mean curvature vector is $0$. Let $M$ be compact and connected with $\operatorname{Ric}(v, v) > 0$ for $v \ne 0$. Show that two compact minimal hypersurfaces of $M$, not empty, have a common point.
:::

::: exercise exr:svar-cpn-index {level=3}
Use @ex:jac-cpn to find all conjugate points along a geodesic of $\mathbb{C}P^2$ with their multiplicities. Find its index at the lengths $2$ and $4$, and a formula for each length.
:::

::: exercise exr:svar-cut-topology {level=3}
Let $M$ be compact and connected, $n \ge 2$ and $p \in M$.

1. Show that $\operatorname{Cut}(p)$ is connected.
2. Show that $\operatorname{Cut}(p)$ is a deformation retract of $M \setminus \{p\}$. So the two have the same homotopy type.
3. Suppose that $\operatorname{Cut}(p)$ is one point. Show that $M$ is homeomorphic to $S^n$.
:::

::: exercise exr:svar-myers-ricci {level=4 source=myers1941}
Myers replaced a bound for $K$ by one for $\operatorname{Ric}$. Let $M$ be complete and connected, $n \ge 2$, $k > 0$.

1. Show that $K \ge k$ implies @eq:svar-ric-bound, and that the converse is false.
2. Suppose that $\operatorname{Ric}(\gamma', \gamma') \ge (n - 1)k$ only along the geodesics $\gamma$ of unit speed from one point $p$. Show that $M$ is compact, with $\operatorname{diam} M \le 2\pi/\sqrt{k}$.
3. Suppose that $\int_0^\infty \operatorname{Ric}(\gamma', \gamma') \, dt = \infty$ for each geodesic $\gamma$ of unit speed from one point $p$. Show that $M$ is compact. Use the trace of @eq:jac-radial.
:::

::: exercise exr:svar-negative-closed {level=4 source=synge1936}
For a closed geodesic of period $L$ use $I$ on the normal fields $V$ with $V(L) = V(0)$, and define the index with them. Let $M$ be a compact connected surface.

1. Let $K < 0$. Show that each free homotopy class of loops that is not trivial contains exactly one closed geodesic, up to a shift of the parameter. For two closed geodesics in one class, lift them to the universal cover, join $\tilde\gamma_0(u)$ and $\tilde\gamma_1(u)$ by a geodesic, and study its energy as a function of $u$.
2. Let $K < 0$. Show that each closed geodesic has the index $0$.
3. Let $K > 0$, and let $M$ be oriented. Show that no closed geodesic has the index $0$.
:::

::: exercise exr:svar-ellipsoid-index {level=2 compute=true}
Take the ellipsoid and the point of @sec:svar-computing and the ten directions $\frac{2\pi i}{10}$. For each one find by bisection the length at which the matrix of $I$ with $200$ pieces gets its first negative eigenvalue. Compare it with the distance to the first conjugate point.
:::

::: exercise exr:svar-lean {level=2 lean=true}
Prove in Lean that the last expression in @eq:svar-myers-sum is negative for $L > \pi/\sqrt{k}$. Leave out the factor $n - 1$.

```lean
example (L k : ℝ) (hk : 0 < k) (hL : Real.pi / Real.sqrt k < L) :
    L * (Real.pi ^ 2 / L ^ 2 - k) / 2 < 0 := by
  sorry
```
:::
