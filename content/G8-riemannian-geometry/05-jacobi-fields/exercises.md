---
title: Exercises
---

::: exercise exr:jac-euclidean {level=1}
Find all Jacobi fields along a line of $\mathbb{R}^n$, and a family of lines for each of them.
:::

::: exercise exr:jac-equator {level=1}
Find the first conjugate point along the equator of the spheroid with the half axes $1, 1, 2$. For which $c$ does it come after half a turn on the spheroid $1, 1, c$?
:::

::: exercise exr:jac-tangential {level=1}
Show that $f(t)\gamma'(t)$ is a Jacobi field exactly if $f$ is linear. Which of these fields vanish at two points?
:::

::: exercise exr:jac-product-conjugate {level=1}
Find all conjugate points along the unit speed geodesics of $S^2 \times \mathbb{R}$, with their multiplicities.
:::

::: exercise exr:jac-wronskian {level=2}
Prove @lem:jac-wronskian. What does it say if $J$ and $V$ vanish at the same point?
:::

::: exercise exr:jac-two-zeros {level=2}
Show that a Jacobi field that vanishes at two points of $\gamma$ is orthogonal to $\gamma'$ at each point.
:::

::: exercise exr:jac-sphere-determinant {level=2}
Compute the determinant of $d(\exp_p)_v$ on $S^n$ in orthonormal bases. Where is it $0$?
:::

::: exercise exr:jac-conjugate-symmetric {level=2}
Let $q$ be conjugate to $p$ along $\gamma$. Show that $p$ is conjugate to $q$ along the reversed geodesic, with the same multiplicity.
:::

::: exercise exr:jac-revolution {level=2}
Let $\gamma$ be a geodesic of unit speed of the metric $dr^2 + f(r)^2 d\theta^2$, with the angle $\psi$ from $\partial_r$ to $\gamma'$.

1. Split the Jacobi field $\partial_\theta$ along $\gamma$ into its parts along $\gamma'$ and orthogonal to it.
2. Let $r'(t_1) = r'(t_2) = 0$ with $t_1 < t_2$, and let $\gamma$ not be a circle $r = \text{const}$. Show that $\gamma(t_1)$ and $\gamma(t_2)$ are conjugate.
:::

::: exercise exr:jac-boundary-values {level=3}
Let $\gamma \colon [0, b] \to M$ be a geodesic whose ends are not conjugate. Show that for $u \in T_{\gamma(0)}M$ and $w \in T_{\gamma(b)}M$ there is exactly one Jacobi field with $J(0) = u$ and $J(b) = w$. What goes wrong on a great circle with $b = \pi$?
:::

::: exercise exr:jac-cpn-ball {level=3}
Show that a ball of radius $r \le \frac{\pi}{2}$ in $\mathbb{C}P^n$ has the volume $\frac{\pi^n}{n!} \sin^{2n} r$. Compare with @ex:rmet-cpn-volume for $r = \frac{\pi}{2}$.
:::

::: exercise exr:jac-linear-growth {level=3}
Find a surface with $K \le 0$ that is not flat near any point of a geodesic $\gamma$, but on which all Jacobi fields along $\gamma$ with $J(0) = 0$ have $|J(t)| = t \, |J'(0)|$. (Try $dx^2 + f(x)^2 dy^2$.)
:::

::: exercise exr:jac-biinvariant {level=3}
Let $G$ be a compact Lie group with a bi-invariant metric, and $\gamma(t) = \exp(tX)$ with a left-invariant field $X$ of length $1$.

1. Show that $R_\gamma = -\frac{1}{4} (\operatorname{ad} X)^2$ in a left-invariant frame, and that this matrix is constant in a parallel frame too.
2. Find the conjugate points of $e$ along $\gamma$ from the eigenvalues of $\operatorname{ad} X$. Which multiplicities can occur?
3. Check the result on $S^3$.
:::

::: exercise exr:jac-hypersurface-focal {level=3}
Let $S \subset \mathbb{R}^n$ be a hypersurface with the unit normal $\nu$ at $p$, and let $\kappa$ be the largest eigenvalue of $S_\nu$.

1. Show that the first focal point on $p + t\nu$, $t > 0$, is at $t = \frac{1}{\kappa}$ if $\kappa > 0$, and that there is none if $\kappa \le 0$.
2. Let $\kappa > 0$ and $q = p + t\nu$ with $t > 0$. Show that $p$ is a strict local minimum of the distance from $q$ on $S$ for $t < \frac{1}{\kappa}$, and no local minimum for $t > \frac{1}{\kappa}$.
:::

::: exercise exr:jac-four-cusps {level=4 source=itohkiyohara2004}
Let $E$ be an ellipsoid with three different half axes and $p \in E$ a point that is not umbilic. Then the conjugate locus of $p$ has exactly four cusps [@itohkiyohara2004]. Here $\rho(\alpha)$ is the length of @eq:jac-envelope.

1. Let $p$ be the end of an axis. Use the reflections of $E$ to find four directions with $\rho' = 0$.
2. Count the cusps with the program for the three axes and for five other points of ellipsoids.
3. What happens to $\rho$ when $p$ goes to an umbilic point?
:::

::: exercise exr:jac-analytic {level=4 source=ambrose1956}
Let $M$ and $M'$ be connected real analytic Riemannian manifolds of the same dimension, on which all geodesics run for all times. Let $\varphi$ be an isometry from a connected open set $U \subseteq M$ to an open set of $M'$. You may use that $\exp$ of an analytic metric is analytic.

1. Let $M$ be simply connected. Show that $\varphi$ extends to a local isometry $\Phi \colon M \to M'$. (Continue along a curve, with the maps of @eq:jac-cartan-map on balls of a fixed radius.)
2. Let $M'$ be simply connected too. Show that $\Phi$ is an isometry. Is this true without the condition on $M'$?
3. Show that part 1 is false for smooth metrics. What does Ambrose assume in the place of analyticity [@ambrose1956]?
:::

::: exercise exr:jac-hundred {level=2 compute=true}
On the ellipsoid with the half axes $1$, $1.2$ and $1.5$ choose $100$ points and a direction at each. Compute the length up to the first conjugate point with `First`. Report the least, the largest and the mean length, and compare them with $\pi/\sqrt{K}$ for the extreme values of $K$.
:::

::: exercise exr:jac-lean {level=2 lean=true}
Prove in Lean that the derivative of $f'g - fg'$ is $0$ if $f'' = -kf$ and $g'' = -kg$. This is @lem:jac-wronskian on a surface.

```lean
example (k f g f' g' : ℝ → ℝ) (hf : ∀ t, HasDerivAt f (f' t) t)
    (hf' : ∀ t, HasDerivAt f' (-k t * f t) t) (hg : ∀ t, HasDerivAt g (g' t) t)
    (hg' : ∀ t, HasDerivAt g' (-k t * g t) t) (t : ℝ) :
    HasDerivAt (fun s => f' s * g s - f s * g' s) 0 t := by
  sorry
```
:::
