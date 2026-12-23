---
title: Is the bound sharp?
---

## Positive curvature without a bound

::: example ex:svar-paraboloid (The paraboloid)
The paraboloid $z = \frac12 (x^2 + y^2)$ is a closed subset of $\mathbb{R}^3$, so it is complete (@prop:hori-submanifold). At the distance $r$ from the axis its curvature is $K = (1 + r^2)^{-2} > 0$ by @prop:gcv-revolution, and it is not compact (@fig:svar-paraboloid). So in @thm:svar-bonnet-myers the bound $k$ cannot be replaced by $\operatorname{Ric} > 0$. The arc length on a meridian from the lowest point is $s = \frac12 (r \sqrt{1 + r^2} + \operatorname{arsinh} r)$. For large $r$ it is close to $\frac{r^2}{2}$, so $s^2 K \to \frac14$. If $\operatorname{Ric} \ge (n - 1) c/s^2$ far from a point at the distance $s$, with some $c > \frac14$, and $n \ge 2$, then $M$ is compact (@exr:svar-ricci-decay).
:::

::: figure fig:svar-paraboloid {fig=g8-svar-paraboloid width=0.95}
(a) The paraboloid with a meridian. (b) The curvature $K$ along the meridian as a function of the arc length $s$ from the lowest point, and the curve $\frac{1}{4s^2}$, which it approaches from above.
:::

## Bound and diameter

::: example ex:svar-five (Five spaces)
For an Einstein metric with $\operatorname{Ric} = \lambda g$ the bound is $\pi \sqrt{(n - 1)/\lambda}$. @fig:svar-diameters shows it with the true diameter.

- $S^n$ has $\lambda = n - 1$. Bound and diameter are $\pi$.
- $\mathbb{R}P^n$ has the same bound $\pi$. The diameter is $\frac{\pi}{2}$.
- $S^2 \times S^2$ has $\lambda = 1$ and $n = 4$ (@ex:rcur-einstein-product). The bound is $\pi\sqrt3 = 5.4414$, the diameter $\pi\sqrt2 = 4.4429$: in a product the squares of the distances add.
- $S^3 \times S^3$ has $\lambda = 2$ and $n = 6$. The bound is $\pi\sqrt{5/2} = 4.9673$, the diameter $4.4429$ again.
- $\mathbb{C}P^2$ with $1 \le K \le 4$ has $\lambda = 6$ (@cor:rcur-cpn). The bound is $\frac{\pi}{\sqrt2} = 2.2214$, the diameter $\frac{\pi}{2} = 1.5708$.
:::

::: figure fig:svar-diameters {fig=g8-svar-diameters width=0.9}
The bound $\pi/\sqrt{k}$ of @thm:svar-bonnet-myers (open circles) and the diameter (full circles) of five spaces.
:::

For $S^m \times S^m$ with $m \ge 2$ the ratio of diameter and bound is $\sqrt{\frac{2m - 2}{2m - 1}}$. It goes to $1$ for $m \to \infty$, but it is never $1$. Cheng proved that equality holds only for the sphere: if $M$ is complete and connected with $\operatorname{Ric} \ge (n-1)k > 0$ and $\operatorname{diam} M = \pi/\sqrt{k}$, then $M$ is isometric to the sphere of radius $1/\sqrt{k}$ [@cheng1975]. The planned volume G41 gives the proof. For quotients of the sphere see @exr:svar-quotients.

## Compact Lie groups

::: corollary cor:svar-weyl (Weyl)
Let $G$ be a compact connected Lie group with a finite centre. Then $\pi_1(G)$ is finite.
:::

::: proof
If $\dim G = 0$, then $G$ is trivial. In dimension $1$ a connected group is commutative and infinite, so its centre is not finite. Let $\dim G \ge 2$. Since $G$ is compact, it has a bi-invariant metric (@prop:rmet-biinvariant). Let $X$ be a unit vector in its Lie algebra $\mathfrak{g}$ and $X = e_1, \dots, e_n$ an orthonormal basis. By @prop:rcur-biinvariant
$$ \operatorname{Ric}(X, X) = \frac14 \sum_{i=2}^{n} |[X, e_i]|^2 . $$ {#eq:svar-group-ricci}
Suppose that this is $0$. Then $[X, Y] = 0$ for all $Y \in \mathfrak{g}$. So $\exp(sX)$ commutes with $\exp(Y)$ for all $s$ and $Y$. The elements $\exp(Y)$ generate the connected group $G$, so all $\exp(sX)$ are in the centre. For small $|s|$ they are different, so the centre is infinite, a contradiction. Hence $\operatorname{Ric}(X, X) > 0$ on the unit sphere of $\mathfrak{g}$. Left translations are isometries, so $\operatorname{Ric} > 0$ on $G$, and @cor:svar-betti applies.
:::

Since $\operatorname{ad} X$ is skew, the right side of @eq:svar-group-ricci is $-\frac14 \operatorname{tr}(\operatorname{ad} X)^2$, which does not depend on the bi-invariant metric. The groups $SU(n)$ for $n \ge 2$ and $SO(n)$ for $n \ge 3$ have finite centres, since only multiples of the identity commute with the whole group. The centre of the unitary group $U(n)$ is a circle. Its fundamental group is infinite: the determinant maps the loop $\operatorname{diag}(e^{2\pi i t}, 1, \dots, 1)$ to a generator of $\pi_1(S^1)$.

::: check chk:svar-sharp
1. Compute the bound and the diameter for the product of two spheres $S^2$ of radius $2$.
2. Let $S^2 \times S^3$ have the product of the round metrics. Which $k$ can we take in @thm:svar-bonnet-myers?
3. Why does @cor:svar-weyl not apply to the torus $T^n$?
:::
