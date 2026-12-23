---
title: Solutions
---

## Check yourself

::: answer chk:qiso-opening
1. By at most $1$, since each number moves by at most $\frac12$.
2. No. On the axes the distance $n$ goes to $|a|n$ and $|b|n$, so $|a| = |b| = 1$. Then the distance $2n$ from $(0, 0)$ to $(n, n)$ goes to $\sqrt2 \, n$, and the difference is not bounded.
:::

::: answer chk:qiso-definition
1. Round each coordinate to the nearest integer. This moves a point by at most $\frac{\sqrt2}{2}$.
2. Here $D = 1$, and $S_H$ consists of the $h \neq 0$ in $H$ with $|h| \leq 3$, so $S_H = \{ 2, -2 \}$. The constants are $L = 3$ and $C = 1$. For the generator $2$ of $H$ we have $|h| = 2|h|_H$, so with $C = 0$ the best constant is $L = 2$.
3. For the paths in which the edges $1$, $3$ and $5$ are matching edges. The image has the length $2$.
:::

::: answer chk:qiso-svarc-milnor
1. The compact set $K = [-\frac12, \frac12]$ gives $D = \frac12$. Then $S = \{ \pm 1, \pm 2 \}$ and $L = 2D + 1 = 2$.
2. $\epsilon = \pi$. The open ball of radius $\pi$ is the circle without one point, and it is evenly covered. For a larger radius the ball is the whole circle, which is not evenly covered by the line.
3. Yes. The fundamental group of the annulus is $\mathbb{Z}$, so this is @cor:qiso-universal-cover. The cover is a strip $\mathbb{R} \times [0, 1]$, but its metric is not the one of the plane.
:::

::: answer chk:qiso-surface
1. Now $\cosh c = \cosh a \cosh b$. For large $a$ we have $\cosh a \approx \frac12 e^a$, so $c \approx a + b - \log 2$. The way along the two legs is almost the shortest one. In the plane $c$ would be $\frac{1}{\sqrt2}(a + b)$ for $a = b$.
2. The numbers are $0, 3, 2, 1, 4, 7, 6, 5, 8, 11, 10, 9$, and then $0$ again.
3. The right triangle has two equal angles $\frac{\pi}{4g}$, so its two legs are equal. One leg is the inradius and the other is half of a side.
:::

::: answer chk:qiso-invariants
1. No. $\mathbb{Z} \times \mathbb{Z}/2$ has such an element, and it is quasi-isometric to its subgroup $\mathbb{Z}$ of index $2$.
2. $K = 1$ and $M = \max(\rho, 4)$. So $R$ consists of all words of length at most $\max(\rho, 4)$ that are $1$ in $G$.
3. It has $61$ neighbours: $2$ by steps and $59$ by changes of the lamp.
:::

::: answer chk:qiso-quasigeodesics
1. The first is one. The distance of $\gamma(s)$ and $\gamma(t)$ is at least $|s - t|$. It is at most $|s - t| + \sqrt{|s - t|} \leq 2|s - t| + 1$. The second is not one, since $\gamma(n)$ and $\gamma(n + 1)$ have a distance larger than $2n$.
2. The corner has the distance $\frac{n}{\sqrt2}$ from the diagonal.
:::

::: answer chk:qiso-cones
1. It is $1$. The set of the $n$ with $(-1)^n = 1$ is in $\omega$.
2. The point $(0, 3) \in \mathbb{R}^2$, since $\frac{\sqrt n}{n} \to 0$.
3. It is $[0, \infty)$ again, with the usual distance. The proof is the one of @ex:qiso-cone-lattice.
:::

::: answer chk:qiso-rigidity
1. The first row with $n = 1$, and also the second row. $G$ has a subgroup of finite index isomorphic to $\mathbb{Z}$. It need not be isomorphic to $\mathbb{Z}$, as $\mathbb{Z} \times \mathbb{Z}/2$ and the infinite dihedral group show.
2. $4$ and $8$ are powers of $2$, so $BS(1, 4)$ and $BS(1, 8)$ are quasi-isometric. $2$ and $3$ are not powers of one integer, so $BS(1, 2)$ and $BS(1, 3)$ are not.
:::

## Exercises

::: solution exr:qiso-sine
The derivative $2 + \cos x$ lies between $1$ and $3$. By the mean value theorem $|x - y| \leq |f(x) - f(y)| \leq 3|x - y|$. This gives $L = 3$ and $C = 0$. Also $|\sin x - \sin y| \leq 2$, so $2|x - y| - 2 \leq |f(x) - f(y)| \leq 2|x - y| + 2$. This gives $L = 2$ and $C = 2$. The map $f$ is continuous and not bounded above or below, so it is onto.
:::

::: solution exr:qiso-square
The points $n$ and $n + 1$ have the distance $1$, and their images have the distance $2n + 1$. For $n > L + C$ this is larger than $L \cdot 1 + C$. So no constants work.
:::

::: solution exr:qiso-bounded
If all distances in $X$ are at most $D$, then the map from $X$ to a point satisfies $d(x, x') - D \leq 0 \leq d(x, x') + D$ and is onto. So it is a quasi-isometry with the constants $(1, D)$. In the other direction let $X$ be quasi-isometric to a point. Then there is a quasi-isometry from $X$ to a point, by @prop:qiso-inverse. Its lower bound is $\frac1L d(x, x') - C \leq 0$, so all distances are at most $LC$.
:::

::: solution exr:qiso-translations
For no $v$. If $v = 0$, then each $n$ fixes each point, and property 2 of @def:qiso-geometric-action fails. If $v \neq 0$, let $K$ be compact. Then all sets $K + nv$ lie within a fixed distance of the line $\mathbb{R}v$. They do not cover the plane, and property 3 fails.
:::

::: solution exr:qiso-composite
Let $d = d(x, x')$. The two upper bounds give
$$ d(f_2(f_1(x)), f_2(f_1(x'))) \leq L_2(L_1 d + C_1) + C_2 = L_1L_2 \, d + (L_2C_1 + C_2) . $$
The two lower bounds give at least $\frac{1}{L_2} \big( \frac{1}{L_1} d - C_1 \big) - C_2 = \frac{1}{L_1L_2} d - \frac{C_1}{L_2} - C_2$. Since $L_2 \geq 1$, we have $\frac{C_1}{L_2} \leq L_2C_1$.

Now let both be quasi-isometries and $z \in Z$. There is $y \in Y$ with $d(f_2(y), z) \leq C_2$, and $x \in X$ with $d(f_1(x), y) \leq C_1$. Then $d(f_2(f_1(x)), f_2(y)) \leq L_2C_1 + C_2$, so $f_2(f_1(x))$ has a distance of at most $L_2C_1 + 2C_2$ from $z$.
:::

::: solution exr:qiso-half-line
Let $f \colon \mathbb{R} \to [0, \infty)$ be a quasi-isometric embedding with the constants $(L, C)$. For integers $m \geq 0$ we have $|f(\pm m) - f(0)| \geq \frac{m}{L} - C$. So $f(m) \to \infty$ and $f(-m) \to \infty$ for $m \to \infty$, since the values are not negative.

Let $n \geq 0$ with $v = f(n) \geq f(0)$. Take the least $m \geq 0$ with $f(-m) \geq v$. If $m = 0$, then $f(0) = v$. If $m > 0$, then $f(-(m - 1)) < v$, and one step changes $f$ by at most $L + C$. In both cases $|f(-m) - f(n)| \leq L + C$. The lower bound gives
$$ n \leq n + m = |n - (-m)| \leq L(L + C + C) . $$
This is false for large $n$. Another proof uses the cones. By @thm:qiso-cone-invariant we get a continuous injective map $\hat f \colon \mathbb{R} \to [0, \infty)$ with $|\hat f(s) - \hat f(t)| \geq \frac1L |s - t|$. It is monotone, so it is bounded on one half of $\mathbb{R}$, a contradiction.
:::

::: solution exr:qiso-dihedral
The composite of the two maps is $x \mapsto x + 1$ or its inverse. All elements of $D_\infty$ have the form $x \mapsto \pm x + n$ with $n \in \mathbb{Z}$.

First way: the maps $x \mapsto x + n$ are a subgroup of index $2$ that is isomorphic to $\mathbb{Z}$. Use part 2 of @prop:qiso-first.

Second way: $D_\infty$ acts on $\mathbb{R}$ by isometries, and the translates of $[0, 1]$ cover $\mathbb{R}$. Let $B$ be the ball of radius $r$ around $x$. If $\gamma(y) = \pm y + n$ and $\gamma B$ meets $B$, then $|\pm x + n - x| \leq 2r$, and this holds for finitely many $n$. So the action is geometric. By @thm:qiso-svarc-milnor, $D_\infty$ is quasi-isometric to $\mathbb{R}$, and so to $\mathbb{Z}$.
:::

::: solution exr:qiso-polygon
Since $n \geq 5$, we have $\cot \frac{\pi}{n} > 1$. Let $\cosh r = \cot \frac{\pi}{n}$, and take a right triangle with two legs of length $r$. Its acute angles are equal, and by @eq:qiso-right-triangle they satisfy $\cot \alpha = \cosh r$, so $\alpha = \frac{\pi}{n}$. Put $2n$ copies around a point, each the mirror image of the next. The angles at this point add up to $2n \cdot \frac{\pi}{n} = 2\pi$. We get a regular $n$-gon with the angle $\frac{2\pi}{n}$ at each corner, and the sum is $2\pi$. Half of a side is a leg, so $\cosh \frac s2 = \cot \frac{\pi}{n}$. The circumradius is the hypotenuse, so $\cosh R = \cot^2 \frac{\pi}{n}$.

For genus $3$ we have $n = 12$ and $\cot \frac{\pi}{12} = 2 + \sqrt3 = 3.7321$. So $s = 2 \cdot 1.9917 = 3.9833$, and $\cosh R = 7 + 4\sqrt3 = 13.928$ gives $R = 3.3258$. For large $n$ the side is not bounded: $\cot \frac{\pi}{n} \approx \frac{n}{\pi}$, so $s \approx 2 \log \frac{2n}{\pi}$.
:::

::: solution exr:qiso-heisenberg
Let $f \colon H(\mathbb{Z}) \to \mathbb{Z}^3$ be a quasi-isometric embedding with the constants $(L, C)$. For $m \geq 1$ look at the elements $z^r y^q x^p$ with $|p|, |q| \leq m$ and $|r| \leq m^2$. They are different, and there are $(2m + 1)^2(2m^2 + 1) \geq 8m^4$ of them. By @prop:wmet-heisenberg-centre their lengths are at most $(4m + 4) + 2m = 6m + 4$. So their images lie in the ball of radius $\varrho = L(6m + 4) + C$ around $f(1)$. This ball has at most $(2\varrho + 1)^3 \leq cm^3$ points, with a constant $c$ that does not depend on $m$.

Two elements with the same image have a distance of at most $LC$. So at most $M$ elements have the same image, where $M$ is the number of elements in the ball of radius $LC$ in $H(\mathbb{Z})$. Hence $8m^4 \leq M c m^3$ for all $m$. This is false for large $m$.
:::

::: solution exr:qiso-tree-plane
Let $f \colon \mathbb{H}^2 \to T_3$ be a quasi-isometric embedding with the constants $(L, C)$, where $T_3$ has edges of length $1$. Let $\ell$ be a line through $p \in \mathbb{H}^2$, and let $x, x'$ be the two points of $\ell$ at the distance $\varrho$ from $p$. Let $m$ be the middle of the geodesic in $T_3$ from $f(x)$ to $f(x')$.

*Both arcs come near $m$.* Choose points on the upper arc from $x$ to $x'$ with steps of at most $1$. Their images have steps of at most $L + C$. In a tree $m$ separates $f(x)$ from $f(x')$. So the geodesic between two neighbouring images contains $m$. We get a point $u$ on the upper arc with $d(f(u), m) \leq L + C$, and in the same way a point $w$ on the lower arc. So
$$ d(u, w) \leq L \big( 2(L + C) + C \big) = E , $$
and $E$ does not depend on $\varrho$.

*$u$ is far from $x$ and $x'$.* We have $d(m, f(x)) = \frac12 d(f(x), f(x')) \geq \frac{\varrho}{L} - \frac C2$. So $d(f(u), f(x)) \geq \frac{\varrho}{L} - \frac{C}{2} - L - C$, and $d(u, x) \geq \frac1L \big( d(f(u), f(x)) - C \big)$. This goes to infinity with $\varrho$, and the same holds for $x'$. Take $\varrho$ so large that both distances are more than $2E$.

*The contradiction.* The geodesic from $u$ to $w$ meets $\ell$ in a point $c$. Let $x$ be the one of the two ends on the same side of $p$ as $c$. Then
$$ d(c, x) = |\varrho - d(p, c)| = |d(p, u) - d(p, c)| \leq d(u, c) . $$
So $d(u, x) \leq 2d(u, c) \leq 2d(u, w) \leq 2E$, a contradiction. The same proof works for the Euclidean plane.
:::

::: solution exr:qiso-tree-cone
Let $T = T_k$ and $Q = \operatorname{Cone}_\omega(T)$. Let $\xi = [x_n]$ and $\eta = [y_n]$ be different points of $Q$. Let $c_n \colon [0, 1] \to T$ run with constant speed on the geodesic from $x_n$ to $y_n$. Then $c(t) = [c_n(t)]$ satisfies $d_\omega(c(s), c(t)) = |s - t| \, d_\omega(\xi, \eta)$, so its image $I$ is an arc from $\xi$ to $\eta$.

*A point $m = c(t)$ with $0 < t < 1$ lies on each path from $\xi$ to $\eta$.* Suppose that a path does not meet $m$. It is compact, so all its points have a distance of at least $\epsilon > 0$ from $m$. Choose points $\xi = \zeta_0, \zeta_1, \dots, \zeta_q = \eta$ on the path with $d_\omega(\zeta_{i-1}, \zeta_i) < \epsilon$, and let $\zeta_i = [z^i_n]$ with $z^0_n = x_n$ and $z^q_n = y_n$. In the tree the geodesic from $x_n$ to $y_n$ lies in the union of the geodesics from $z^{i-1}_n$ to $z^i_n$. So for each $n$ there is an $i$ such that $m_n = c_n(t)$ is on the geodesic from $z^{i-1}_n$ to $z^i_n$. One $i$ belongs to all $n$ of a set in $\omega$, since there are finitely many $i$. For these $n$ we have $d(m_n, z^i_n) \leq d(z^{i-1}_n, z^i_n)$. So $d_\omega(m, \zeta_i) \leq d_\omega(\zeta_{i-1}, \zeta_i) < \epsilon$, a contradiction.

*One arc.* Let $A$ be an arc from $\xi$ to $\eta$. Then $I \subseteq A$. An arc without one of its inner points is not connected, with its ends in different parts. $I$ is connected and contains both ends, so $I = A$.

*Three components.* Let $\xi = [x_n]$ be any point of $Q$. We may take vertices $x_n$, since a change by at most $\frac12$ does not matter. The vertex $x_n$ has three different neighbours. Go through each of them, without turning back, to vertices $y^1_n, y^2_n, y^3_n$ with the distance $n$ from $x_n$. Then $x_n$ is the middle of the geodesic from $y^i_n$ to $y^j_n$ for $i \neq j$. So $\xi$ is the middle of the arc from $[y^i_n]$ to $[y^j_n]$, and each path between these points meets $\xi$. The three points lie in three different path components of $Q$ without $\xi$.
:::

::: solution exr:qiso-volume
Let $G = \pi_1(M)$ act on $X$ by deck transformations, with a finite generating set $S$. Let $q \colon X \to M$ be the covering map. It is a local isometry, so it keeps the lengths of paths, and the distance of $X$ is the metric of @cor:qiso-universal-cover. So the action is geometric. It keeps volumes, since deck transformations keep the Riemannian metric.

*First estimate.* Let $\mu$ be the largest $d(x_0, sx_0)$ with $s \in S$. By property 2 there are only finitely many points $gx_0$ near $x_0$, so $r = \frac12 \min \{ d(x_0, gx_0) : g \neq 1 \}$ is positive. (Take $r = 1$ if $G$ is trivial.) The open balls of radius $r$ around the points $gx_0$ are disjoint, and all have the same volume $v > 0$. For $|g| \leq s$ they lie in the ball of radius $\mu s + r$ around $x_0$. So $b(s) \, v \leq V(\mu s + r)$.

*Second estimate.* Let $D$ be such that each point of $X$ has a distance of at most $D$ from the orbit of $x_0$, and let $(L, C)$ be constants for the orbit map. If $d(x, x_0) \leq s$, take $g$ with $d(x, gx_0) \leq D$. Then $d(x_0, gx_0) \leq s + D$, so $|g| \leq L(s + D + C)$. So the ball of radius $s$ is covered by $b(L(s + D + C))$ balls with the volume $V(D)$, and $V(s) \leq V(D) \, b(L(s + D + C))$.

Let $A$ be the largest of $\mu$, $r$, $\frac1v$, $V(D)$ and $L(D + C + 1)$. Since $b$ and $V$ are nondecreasing, both claims follow. Milnor uses this comparison to pass from the curvature of $M$ to the growth of $\pi_1(M)$ [@milnor1968].
:::

::: solution exr:qiso-orbit-constants
There are $3193$ elements with a length of at most $4$, so the list contains also $1807$ elements of length $5$. The program gives

| $C$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| best $L$ | $3.0571$ | $2.8571$ | $2.6571$ | $2.4571$ |

The least quotient $\frac{d(0, \gamma 0)}{|\gamma|}$ in the list is $1.2242$. So the lower side of @eq:qiso-embedding holds with $L = 1$ and $C = 0$, and the upper side decides. The largest distance for the length $5$ is $5 \cdot 2r = 15.2857$, so $L = 2r - \frac{C}{5}$ with $2r = 3.0571$.

For the whole group a larger $C$ does not help. If we cross opposite sides again and again, the centres lie on one line, and an element of length at most $n$ moves $0$ by $2rn$. Its length is $n$, since $d(0, \gamma 0) \leq 2r|\gamma|$. So $2rn \leq Ln + C$ for all $n$, and $L \geq 2r$. With $C = 0$ and $L = 2r$ the upper side holds for all elements. The program tested the lower side only for the elements of the list.
:::

::: solution exr:qiso-lean-composite
The upper bound for $f_2$ is used at the points $f_1(x)$ and $f_1(x')$. The bound for $f_1$ is multiplied by $L_2 \geq 0$. The rest is linear.

```lean
example {X Y Z : Type*} [PseudoMetricSpace X]
    [PseudoMetricSpace Y] [PseudoMetricSpace Z]
    {f₁ : X → Y} {f₂ : Y → Z} {L₁ C₁ L₂ C₂ : ℝ} (hL₂ : 0 ≤ L₂)
    (h₁ : ∀ x x', dist (f₁ x) (f₁ x') ≤ L₁ * dist x x' + C₁)
    (h₂ : ∀ y y', dist (f₂ y) (f₂ y') ≤ L₂ * dist y y' + C₂)
    (x x' : X) :
    dist (f₂ (f₁ x)) (f₂ (f₁ x'))
      ≤ L₁ * L₂ * dist x x' + (L₂ * C₁ + C₂) := by
  have h := mul_le_mul_of_nonneg_left (h₁ x x') hL₂
  linarith [h₂ (f₁ x) (f₁ x')]
```
:::
