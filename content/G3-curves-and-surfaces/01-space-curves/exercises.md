---
title: Exercises
---

::: exercise exr:scv-three-curves {level=1}
Find the curvature and the torsion of each curve with @thm:scv-any-parameter.

1. $(3t - t^3, \, 3t^2, \, 3t + t^3)$.
2. $(e^t, \, e^{-t}, \, \sqrt{2}\,t)$.
3. $(\cosh t, \, \sinh t, \, t)$.

Which of the three curves are generalized helices?
:::

::: exercise exr:scv-twisted-cubic-planes {level=1}
Find the equations of the osculating plane, the normal plane and the rectifying plane of the twisted cubic $(t, t^2, t^3)$ at $t = 1$.
:::

::: exercise exr:scv-rigid-matrix {level=1}
1. Find the proper rigid motion that carries the origin to $(1, 2, 3)$ and the standard basis $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ to the frame $\mathbf{T} = \mathbf{e}_2$, $\mathbf{N} = \mathbf{e}_3$, $\mathbf{B} = \mathbf{e}_1$.
2. Let $F_1$ and $F_2$ be the matrices whose rows are two proper orthonormal frames, at the points $\mathbf{p}_1$ and $\mathbf{p}_2$. Show that $M(\mathbf{x}) = F_2^{\mathsf T}F_1(\mathbf{x} - \mathbf{p}_1) + \mathbf{p}_2$ is the only rigid motion that carries the first point and frame to the second, and that it is proper.
:::

::: exercise exr:scv-evolute-parabola {level=1}
Show that the evolute of the parabola $y = x^2/2$ is $(-t^3, \, 1 + 3t^2/2)$, and write it as the graph $y = 1 + \tfrac{3}{2}\lvert x \rvert^{2/3}$. Where is it not regular?
:::

::: exercise exr:scv-planar-det {level=2}
1. Let $\boldsymbol{\gamma}$ be a curve of class $C^3$ on an interval with $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \ne \mathbf{0}$ and $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''') = 0$ everywhere. Show that $\boldsymbol{\gamma}$ lies in a plane.
2. Let $\boldsymbol{\gamma}(t) = (t, e^{-1/t^2}, 0)$ for $t > 0$, $\boldsymbol{\gamma}(t) = (t, 0, e^{-1/t^2})$ for $t < 0$ and $\boldsymbol{\gamma}(0) = \mathbf{0}$. Show that $\boldsymbol{\gamma}$ is regular and of class $C^\infty$, that the determinant is $0$ everywhere, and that $\boldsymbol{\gamma}$ does not lie in a plane.
:::

::: exercise exr:scv-cone-helix {level=2}
Find the curvature and the torsion of the conical helix $(t\cos t, \, t\sin t, \, t)$, which lies on the cone $x^2 + y^2 = z^2$. Is it a generalized helix?
:::

::: exercise exr:scv-log-spiral {level=2}
Find the plane unit speed curve with $\kappa(s) = 1/s$ for $s > 0$, the point $\boldsymbol{\beta}(1) = \tfrac{1}{2}(1, -1)$ and $\mathbf{T}(1) = (1, 0)$. Show that it is a logarithmic spiral $r = a e^{\varphi}$ in polar coordinates.
:::

::: exercise exr:scv-sphere-curvature {level=2}
Let $\boldsymbol{\beta}$ be a unit speed curve with $\kappa > 0$ on the sphere of radius $r$. Show that $\kappa \ge 1/r$ at every point, with equality at every point exactly for the great circles.
:::

::: exercise exr:scv-exp-skew {level=2}
Let $K$ be a real $3 \times 3$ matrix with $K^{\mathsf T} = -K$. Show that $\exp(K)$ is orthogonal with determinant $1$. Show that $F(s) = \exp((s - s_0)K)F_0$ solves $F' = KF$ with $F(s_0) = F_0$, and use it to give the frame of the helix of @cor:scv-helix-unique in closed form.
:::

::: exercise exr:scv-cylinder {level=3}
Let $\boldsymbol{\beta}$ be a unit speed generalized helix with $\mathbf{T} \cdot \mathbf{u} = \cos\theta$, $0 < \theta < \pi$. Let $\boldsymbol{\beta}_\perp = \boldsymbol{\beta} - (\boldsymbol{\beta} \cdot \mathbf{u})\mathbf{u}$ be its projection onto the plane orthogonal to $\mathbf{u}$. Show that $\boldsymbol{\beta}_\perp$ has the speed $\sin\theta$ and the curvature $\kappa/\sin^2\theta$. Conclude that a generalized helix lies on the cylinder over a plane curve, and that it is a circular helix when $\kappa$ is constant.
:::

::: exercise exr:scv-osculating-sphere {level=3}
Let $\boldsymbol{\beta}$ be a unit speed curve with $\kappa > 0$ and $\tau(s_0) \ne 0$, and let $f(s) = \lVert \boldsymbol{\beta}(s) - \mathbf{c} \rVert^2$. Show that $f'(s_0) = f''(s_0) = f'''(s_0) = 0$ if and only if $\mathbf{c} = \boldsymbol{\beta}(s_0) + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$ at $s_0$. This sphere is the osculating sphere at $s_0$.
:::

::: exercise exr:scv-bertrand {level=3}
Let $\boldsymbol{\beta}$ be a unit speed curve with $\kappa > 0$ and $\tau \ne 0$.

1. Show that $\boldsymbol{\beta}$ is a Bertrand curve if and only if there are constants $a \ne 0$ and $b$ with $a\kappa + b\tau = 1$. Show that the mate is $\boldsymbol{\beta} + a\mathbf{N}$ and that the angle between the tangents at corresponding points is constant.
2. Show that a circular helix has infinitely many Bertrand mates.
:::

::: exercise exr:scv-unique-direct {level=3}
Prove part 2 of @thm:scv-fundamental without @thm:scv-linear-ode. Let two curves have the same $\kappa$ and $\tau$ and the same frame at $s_0$, and let $f = \mathbf{T}_1 \cdot \mathbf{T}_2 + \mathbf{N}_1 \cdot \mathbf{N}_2 + \mathbf{B}_1 \cdot \mathbf{B}_2$. Show that $f' = 0$, and conclude that the frames agree.
:::

::: exercise exr:scv-rebuild-compute {level=2 compute=true}
The curve $(\cosh t, \sinh t, t)$ has the arc length $s = \sqrt{2}\sinh t$ from $t = 0$, and $\kappa(s) = \tau(s) = 1/(2 + s^2)$. Use the function `Rebuild` of `examples/G3/frenet` to rebuild it on $[0, 5]$ from its point and frame at $t = 0$, with $n = 25$, $50$ and $100$ steps. Compare the last point with the exact point and estimate the order of the method.
:::

::: exercise exr:scv-lean {level=2 lean=true}
In Mathlib, `u ⬝ᵥ v` is the dot product of vectors `Fin 3 → ℝ`, and `u ⨯₃ v` is their cross product. Complete the proof that the binormal $\mathbf{T} \times \mathbf{N}$ of an orthonormal pair is a unit vector orthogonal to both.

```lean
open Matrix

example (T N : Fin 3 → ℝ) (hT : T ⬝ᵥ T = 1) (hN : N ⬝ᵥ N = 1) (hTN : T ⬝ᵥ N = 0) :
    (T ⨯₃ N) ⬝ᵥ T = 0 ∧ (T ⨯₃ N) ⬝ᵥ N = 0 ∧ (T ⨯₃ N) ⬝ᵥ (T ⨯₃ N) = 1 := by
  sorry
```

Which identity of A1 gives the third part?
:::

::: lean exr:scv-lean
:::

::: exercise exr:scv-frenet-paper {level=4 source=frenet1852}
Read Frenet's paper of 1852 [@frenet1852]. He uses the cosines of the angles that the tangent, the principal normal and the axis of the osculating plane make with the coordinate axes. He also uses the angle of contingence $\omega$ and the angle of torsion $u$ of an arc element. Find his formulas for the differentials of the cosines of the principal normal, and write them in the notation of @eq:cur-frenet. Which relation does he credit to Lancret, and what does it say about $\mathbf{N}'$?
:::

::: exercise exr:scv-serret-paper {level=4 source=serret1851}
Read Serret's paper of 1851 [@serret1851]. Find his formulas for $d\cos\alpha$, $d\cos\lambda$ and $d\cos\xi$, where $\alpha$, $\xi$ and $\lambda$ are the angles of the tangent, the principal normal and the axis of the osculating plane with a coordinate axis. Write them in the notation of @eq:cur-frenet, and compare his sign of the torsion with ours. Where had he first sent some of these results?
:::

::: exercise exr:scv-bertrand-paper {level=4 source=bertrand1850}
Read the memoir of Bertrand of 1850 [@bertrand1850]. He sorts the ruled surfaces into four classes by the number of curves whose principal normals they contain. Which surfaces form the class with infinitely many curves? Find his linear relation between the two radii of curvature, and compare it with $a\kappa + b\tau = 1$ of @exr:scv-bertrand. What does he obtain when his constant is $0$?
:::
