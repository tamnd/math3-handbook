---
title: Answers and solutions
---

## Check yourself

::: answer chk:isop-opening
1. They are equal. If the lengths are multiplied by $s$, then $A$ and $L^2$ are both multiplied by $s^2$.
2. It proves that no figure other than a disc is best. It needs in addition that a best figure exists.
3. A thin cylinder of length $\ell$ and radius $\varepsilon$ has the perimeter $2\pi\varepsilon\ell + 2\pi\varepsilon^2$. For $\ell = \frac{1}{\varepsilon}$ this is near $2\pi$, and the diameter tends to $\infty$.
:::

::: answer chk:isop-steiner
1. Over the open projection each section has two intervals, so $N(z) = 4$. The section has the length $v(z) = 4\sqrt{1 - z^2}$. So $E^s = \{ |t| < 2\sqrt{1 - z^2} \}$ is an ellipse with the semiaxes $1$ and $2$. Its perimeter is $9.688$, and $P(E) = 4\pi = 12.566$.
2. Two discs of radius $1$ whose centers are on the axis $\{t = 0\}$. Only the height of the discs changes.
3. In the last estimate: $g = 1_{\{v > 0\}}$ must be integrable, so that $\int |g - g_\varepsilon| \to 0$.
:::

::: answer chk:isop-inequality
1. All of them. We have $T \cdot \nu_E = 1$ on the boundary, and $DT = \frac1r I$ has equal diagonal entries.
2. For the uniform density $S_f$ is the identity. For $4xy$ we have $f_1(x) = 2x$. So $S_1 = x^2$ and $S_2 = \frac{1}{2x} \int_0^y 4xs \, ds = y^2$.
3. The set $E$ is given with equality. That such sets exist is known, because balls give equality.
:::

::: answer chk:isop-brunn-minkowski
1. $A + B$ is a square with the side $1 + b$ and the area $(1 + b)^2$. The square root is $1 + b = |A|^{1/2} + |B|^{1/2}$, so there is equality.
2. If $B$ is empty, then $A + B$ is empty, and the claim $0 \ge |A|^{1/n}$ is false for $|A| > 0$.
3. The translation of $B$ must give the ratio $\frac{|B^+|}{|B|} = \theta^+$. The ratio goes from $0$ to $1$ and takes each value between them, because it is continuous.
:::

::: answer chk:isop-sobolev
1. Hölder's inequality on $\{u > t\}$ for the function $g$ that belongs to $u$, and the isoperimetric inequality for $\{u > t\}$. Both must be equalities for almost every $t > 0$.
2. We have $\lVert u \rVert_2^2 = 2\pi \int_0^1 (1 - r)^2 r \, dr = \frac\pi6$ and $\int |\nabla u| = \pi$. The claim is $0.7236 \le 0.2821 \cdot \pi = 0.8862$.
3. No. The left side is $(2 |B|)^{(n-1)/n}$, and the right side is $\frac{2 P(B)}{n \omega_n^{1/n}} = 2 |B|^{(n-1)/n}$.
:::

::: answer chk:isop-rearrangement
1. $u^* = 1_{A^*} + 1_{B^*}$, where $A^*$ and $B^*$ are the open balls around $0$ with the volumes $|A|$ and $|B|$.
2. All of them. The level sets are spheres, $|\nabla u|$ is constant on each of them, and $\nabla u \ne 0$ almost everywhere on $\{u > 0\}$.
3. If a set is scaled by $2$, then the eigenvalue is divided by $4$. So $\lambda_1(U) \ge \frac{\pi j_{0,1}^2}{4} = 4.54$.
:::

::: answer chk:isop-first-variation
1. We have $\operatorname{div}_E X = n - 1$ and $X \cdot \nu_E = r$. The derivatives are $(n - 1) P(B(0, r))$ and $r P(B(0, r)) = n |B(0, r)|$. This agrees with $P(B(0, (1 + t) r)) = (1 + t)^{n-1} P(B(0, r))$.
2. No. On the outer circle $H = \frac12$, and on the inner circle the outer normal of the ring points to $0$, so $H = -1$.
3. Let $X = x - a$ near the first ball with the center $a$, and $X = -\mu (x - b)$ near the second one with the center $b$. The volume does not change for $2\pi = \mu \cdot 8\pi$ in the plane, so $\mu = \frac14$. The perimeter has the derivative $2\pi - \frac14 \cdot 4\pi = \pi \ne 0$. In $\mathbb{R}^n$ the same works with $\mu = 2^{-n}$, and the derivative is $(n - 1) n \omega_n (1 - \frac12)$.
:::

::: answer chk:isop-neighbors
1. $W$ is the disc $B(0, 2)$, and $P_f(W) = 2 \cdot 4\pi = 8\pi$.
2. In @prop:isop-functions, where the Knothe map must have an inverse on the target. For the equality it gives $P(W) < \infty$.
3. The areas are equal, so the figure is symmetric and $r_1 = r_2$. Then $\frac{1}{r_3} = 0$, and the wall is a segment.
:::

::: answer chk:isop-computing
1. The sections have the length $x$ for $0 \le x \le 1$ and $2 - x$ for $1 \le x \le 2$. So we get the rhombus with the corners $(0, 0), (1, -\frac12), (2, 0), (1, \frac12)$. The perimeter falls from $2 + 2\sqrt2 = 4.828$ to $2\sqrt5 = 4.472$.
2. @thm:isop-steiner says that the perimeter does not increase. The turns do not change it.
3. The polygon is scaled by $2$, so the eigenvalue is divided by $4$. This gives $\frac{18.59}{4} = 4.65$.
:::

## Exercises

::: solution exr:isop-rectangle
With $A = ab$ and $L = 2(a + b)$ the number is $\frac{\pi ab}{(a + b)^2}$. For $b \to 0$ it tends to $0$. For $a = b$ it is $\frac\pi4 = 0.785$.
:::

::: solution exr:isop-best-rectangle
We have $\sqrt{ab} \le \frac{a + b}{2} = \frac L4$, so $A = ab \le \frac{L^2}{16}$. There is equality only for $a = b$. So the square with the side $\frac L4$ is best.
:::

::: solution exr:isop-parallelogram
The section at the height $y \in (0, h)$ is an interval of length $b$. So the new set is the rectangle $\{ |x| < \frac b2, \ 0 < y < h \}$, up to a null set. If $s \ne 0$, then the perimeter falls from $2b + 2h\sqrt{1 + s^2}$ to $2b + 2h$. The sections were intervals already. So the last condition in @thm:isop-steiner is not enough for equality.
:::

::: solution exr:isop-segments
$A + B = \{ sp + tq : 0 \le s, t \le 1 \}$ is the parallelogram that $p$ and $q$ span. Its area is $|\det(p, q)|$. The theorem says only $|A + B| \ge 0$, because $|A| = |B| = 0$. So the sum can be much larger than the bound.
:::

::: solution exr:isop-wirtinger
The speed is $1$, so $2\pi = \int (x'^2 + y'^2)$. Hence
$$ 2\pi - 2\mathcal{A} = \int \big( x'^2 + y'^2 - 2xy' \big) \, d\theta = \int (x'^2 - x^2) \, d\theta + \int (y' - x)^2 \, d\theta . $$
The first integral is at least $0$ by @thm:fwrk-wirtinger, because $x$ has the mean $0$.

Let a simple closed curve have the length $L$. Scale it to the length $2\pi$, use the parameter of speed $1$, and move it so that $\int x = 0$. By Green's formula $\mathcal{A}$ is the area for one of the two directions of the curve. So $2A \le 2\pi$, which is $4\pi A \le L^2$ for $L = 2\pi$. This form does not change under scaling.

For equality both integrals are $0$. By the case of equality in Wirtinger's inequality $x = a \cos \theta + b \sin \theta$. Then $y' = x$ gives $y = a \sin \theta - b \cos \theta + c$. This is a circle with the center $(0, c)$. Its radius is $1$, because the length is $2\pi$.
:::

::: solution exr:isop-constants
For $n = 2$ the ratio is $\frac{2\sqrt\pi}{2\sqrt2} = \sqrt{\pi/2} = 1.2533$. For $n = 3$ we have $\kappa_3 = 3 \big( \frac{4\pi}{3} \big)^{1/3} = 4.8360$, and the ratio is $\frac{4.8360}{3.4641} = 1.3960$. In general $\omega_n = \frac{\pi^{n/2}}{\Gamma(\frac n2 + 1)}$. By Stirling's formula $\Gamma \big( \frac n2 + 1 \big)^{1/n}$ divided by $\sqrt{\frac{n}{2e}}$ tends to $1$. So
$$ \frac{\kappa_n}{2\sqrt n} = \frac{\sqrt n}{2} \, \omega_n^{1/n} \to \frac{\sqrt n}{2} \cdot \sqrt{\frac{2\pi e}{n}} = \frac{\sqrt{2\pi e}}{2} = 2.0664 . $$
So the simple proof of N11 loses at most a factor that stays bounded in all dimensions.
:::

::: solution exr:isop-concave
Let $K_t \subset \mathbb{R}^{n-1}$ be the section at the height $t$, and let $K_s$ and $K_t$ be not empty. Because $K$ is convex, $(1 - \lambda) K_s + \lambda K_t \subset K_{(1 - \lambda) s + \lambda t}$ for $0 < \lambda < 1$. By @thm:isop-brunn-minkowski in $\mathbb{R}^{n-1}$ and the scaling of the volume
$$ v \big( (1 - \lambda) s + \lambda t \big)^{1/(n-1)} \ge (1 - \lambda) v(s)^{1/(n-1)} + \lambda v(t)^{1/(n-1)} . $$
:::

::: solution exr:isop-box
The two faces orthogonal to $e_i$ have the area $\frac{|E|}{a_i}$ each. So by @prop:lag-am-gm
$$ P(E) = 2 |E| \sum_i \frac{1}{a_i} \ge 2n |E| \Big( \prod_i \frac{1}{a_i} \Big)^{1/n} = 2n |E|^{(n-1)/n} . $$
There is equality only if all sides are equal, that is for a cube. The unit ball lies in a cube with the side $2$. So $\omega_n \le 2^n$ and $\kappa_n = n \omega_n^{1/n} \le 2n$. The bound for boxes is stronger than the bound for all sets.
:::

::: solution exr:isop-extremal
*The function $w = |u|$.* Let $p = \frac{n}{n-1}$. The proof of @thm:isop-sobolev shows $\lVert w \rVert_p \le \frac{1}{\kappa_n} |Dw|(\mathbb{R}^n) \le \frac{1}{\kappa_n} |Du|(\mathbb{R}^n)$, so equality holds in both steps. Take $g = w^{p-1} / \lVert w \rVert_p^{p-1}$ in @eq:isop-layers. The first term is $\lVert w \rVert_p$ and the last one is the same number. So for almost every $t > 0$ the set $A_t = \{w > t\}$ has
$$ \int_{A_t} g \, dx = |A_t|^{1/p} \qquad \text{and} \qquad P(A_t) = \kappa_n |A_t|^{(n-1)/n} . $$
Fix such a $t$ with $|A_t| > 0$. The first equation is equality in Hölder's inequality for $1_{A_t}$ and $g$. By @thm:lsp-holder $g^n$ is a multiple of $1_{A_t}$ almost everywhere. So $w$ has one value $c > 0$ on $A_t$ and is $0$ elsewhere. The second equation and @thm:isop-equality show that $A_t$ is a ball $B$ up to a null set.

*The sign.* So $u = c (1_{A^+} - 1_{A^-})$ with disjoint sets $A^\pm$ and $|(A^+ \cup A^-) \Delta B| = 0$. By @thm:fper-coarea $|Du|(\mathbb{R}^n) = c P(A^+) + c P(A^-)$. With @thm:isop-inequality the equality for $u$ gives
$$ \big( |A^+| + |A^-| \big)^{1/p} \ge |A^+|^{1/p} + |A^-|^{1/p} . $$
For $a, b > 0$ and $p > 1$ we have $(a + b)^{1/p} < a^{1/p} + b^{1/p}$. So one of the two sets is a null set, and $u = \pm c \, 1_B$ almost everywhere.
:::

::: solution exr:isop-lp
By the layer-cake formula $\int |u|^p = \int_0^\infty p t^{p-1} |\{|u| > t\}| \, dt$. The measures of the superlevel sets of $u^*$ are the same, so the norms are equal.

For the second claim we may take $u, v \ge 0$, because $\big| |u| - |v| \big| \le |u - v|$. First let $p > 1$. For numbers $a, b \ge 0$
$$ \big( (a - b)^+ \big)^p = p (p - 1) \int_0^\infty \int_0^\infty \tau^{p-2} \, 1_{\{ a > s + \tau, \ b \le s \}} \, ds \, d\tau . $$
Indeed, for $a > b$ and $\tau < a - b$ the set of $s$ is an interval of length $a - b - \tau$, and $\int_0^c \tau^{p-2} (c - \tau) \, d\tau = \frac{c^p}{p(p-1)}$. Let $A = \{u > s + \tau\}$ and $B = \{v > s\}$. Then
$$ |\{ u > s + \tau, \ v \le s \}| = |A| - |A \cap B| \ge |A| - \min(|A|, |B|) = |\{ u^* > s + \tau, \ v^* \le s \}| . $$
The last step holds because the superlevel sets of $u^*$ and $v^*$ are balls around $0$, so one contains the other. We integrate and get $\int ((u^* - v^*)^+)^p \le \int ((u - v)^+)^p$. Exchange $u$ and $v$, and add. For $p = 1$ use $(a - b)^+ = \int_0^\infty 1_{\{a > s \ge b\}} \, ds$ in the same way.
:::

::: solution exr:isop-product
By Tonelli's theorem $\int uv = \int_0^\infty \int_0^\infty |\{u > s\} \cap \{v > t\}| \, ds \, dt$. The measure of the intersection is at most $\min(|\{u > s\}|, |\{v > t\}|)$. For $u^*$ and $v^*$ the two sets are balls around $0$, so this minimum is the measure of the intersection. Hence $\int uv \le \int u^* v^*$.
:::

::: solution exr:isop-rope
Reflect the region in the shore. The region and its image together have a boundary of length at most $2L$, because the shore is inside. If the area of the region is $A$, then @thm:isop-inequality for $n = 2$ gives $4\pi \cdot 2A \le (2L)^2$, so $A \le \frac{L^2}{2\pi}$. A half-disc with the center on the shore and the radius $\frac L\pi$ has the area $\frac\pi2 \cdot \frac{L^2}{\pi^2} = \frac{L^2}{2\pi}$. By @thm:isop-equality only half-discs of this kind give equality. The best region has twice the area $\frac{L^2}{4\pi}$ that the rope encloses without a shore.
:::

::: solution exr:isop-random
The quotients for the seeds $1$ to $5$ are $0.9944$, $0.9992$, $0.9997$, $0.9990$ and $0.9916$. The number for the L-shaped polygon itself is $\frac{4\pi \cdot 5}{144} = 0.4363$.

If we use only the two axes, then after one step in each direction the set is symmetric to both axes. It is a plus sign with $12$ corners. Its sections in both directions are intervals with the middle point $0$, so more steps do not change it. The perimeter is still $12$, and the quotient is $0.4363$. So a set that no step in two directions changes can be far from a disc.
:::

::: solution exr:isop-wulff-max
The condition $x \cdot \nu < \max(|\nu_1|, |\nu_2|)$ for all $\nu$ means $|x_1| + |x_2| < 1$. If this holds, then $x \cdot \nu \le (|x_1| + |x_2|) \max(|\nu_1|, |\nu_2|)$. For the converse take the four directions $\nu = \frac{1}{\sqrt2} (\pm1, \pm1)$. So $W$ is a square on its corner with the area $2$. It has four sides of length $\sqrt2$ on which $f = \frac{1}{\sqrt2}$, so $P_f(W) = 4 = 2|W|$.

@thm:isop-wulff says $P_f(E) \ge 2\sqrt2 \, |E|^{1/2}$. For the unit disc $P_f = 8 \int_0^{\pi/4} \cos \theta \, d\theta = 4\sqrt2 = 5.657$, and the bound is $2\sqrt{2\pi} = 5.013$. For the square with the side $1$ and sides parallel to the axes $P_f = 4$, and the bound is $2.828$. For this weight that square is worse than the disc.
:::

::: solution exr:isop-half-space
Let $R$ be the reflection in $\partial H$, and $F = E \cup R(E)$, so $|F| = 2|E|$. We may assume $P(E; H) < \infty$. Let $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ with $|X| \le 1$, and let $Y = X + R \circ X \circ R$. The divergence of $R \circ X \circ R$ is $(\operatorname{div} X) \circ R$. So $\int_F \operatorname{div} X = \int_E \operatorname{div} Y$. We have $|Y| \le 2$, and $Y_n(x) = X_n(x) - X_n(Rx)$. So there is a $C$ with $|Y_n(x)| \le C x_n$ on $H$.

For $\varepsilon > 0$ let $\eta_\varepsilon(x) = \min \big( (\frac{x_n}{\varepsilon} - 1)^+, 1 \big)$. The field $\eta_\varepsilon Y$ on $H$ is Lipschitz with compact support in $H$, and its length is at most $2$. So
$$ 2 P(E; H) \ge \int_E \operatorname{div}(\eta_\varepsilon Y) \, dx = \int_E \eta_\varepsilon \operatorname{div} Y \, dx + \frac1\varepsilon \int_{E \cap \{\varepsilon < x_n < 2\varepsilon\}} Y_n \, dx . $$
In the last integral $\frac1\varepsilon |Y_n| \le 2C$, and $Y$ has a bounded support, so it tends to $0$ with $\varepsilon$. The integral before it tends to $\int_E \operatorname{div} Y = \int_F \operatorname{div} X$. The supremum over $X$ gives $P(F) \le 2 P(E; H)$. With @thm:isop-inequality
$$ P(E; H) \ge \tfrac12 \kappa_n (2|E|)^{(n-1)/n} = 2^{-1/n} \kappa_n |E|^{(n-1)/n} . $$
For the half-ball $E = B(0, r) \cap H$ the set $F$ is a ball up to a null set, and $P(E; H) = \frac12 P(F)$. So there is equality.
:::

::: solution exr:isop-double-bubble
Give each arc $\gamma_i$ the speed $1$ from $p$ to $q$. Let $\tau_i = \gamma_i'$, let $N_i$ be $\tau_i$ turned by $90°$ to the left, and let $\gamma_i'' = k_i N_i$. Let $\Gamma_1$ be the left arc, $\Gamma_3$ the wall and $\Gamma_2$ the right arc. If the points move with the field $X$, then the length of $\Gamma_i$ has the derivative $\int \tau_i \cdot (X \circ \gamma_i)' \, ds$. We integrate by parts. So the total length has the derivative
$$ \delta L = \sum_i \big( X(q) \cdot \tau_i(q) - X(p) \cdot \tau_i(p) \big) - \sum_i \int_{\Gamma_i} k_i \, X \cdot N_i \, ds . $$
Let $I_i = \int_{\Gamma_i} X \cdot N_i \, ds$. By @eq:isop-volume-variation the areas of the left and the right region have the derivatives $\delta A_1 = I_1 - I_3$ and $\delta A_2 = I_3 - I_2$. The linear functional $\delta L$ is $0$ where $\delta A_1$ and $\delta A_2$ are $0$. So by linear algebra $\delta L = \lambda_1 \, \delta A_1 + \lambda_2 \, \delta A_2$ for two numbers $\lambda_1, \lambda_2$ and all $X$.

*The arcs.* Take fields that are $0$ near $p$ and $q$ and whose support meets only one arc. We get $-k_1 = \lambda_1$, $-k_3 = \lambda_2 - \lambda_1$ and $-k_2 = -\lambda_2$. So the curvatures are constant, each arc is a part of a circle or of a line, and $k_1 + k_2 + k_3 = 0$.

*The corners.* Now the integrals on both sides are equal for every $X$. What remains is $X(q) \cdot \sum_i \tau_i(q) - X(p) \cdot \sum_i \tau_i(p) = 0$ for all $X$. So $\sum_i \tau_i(p) = 0$ and $\sum_i \tau_i(q) = 0$. From $|\tau_1 + \tau_2|^2 = |\tau_3|^2 = 1$ we get $\tau_1 \cdot \tau_2 = -\frac12$, and the same for the other pairs. So all angles are $120°$.

*The radii.* The radii are $r_i = \frac{1}{|k_i|}$. Three numbers with the sum $0$ have one whose absolute value is the sum of the other two. At $p$ let the wall make the angle $\theta$ with the segment from $p$ to $q$. The outer arcs make the angles $\theta + 120°$ and $\theta - 120°$. All three are between $-180°$ and $180°$, so $|\theta| < 60°$, and the outer angles have opposite signs. An arc of a circle that starts to the left of the segment bends to the right, and the other way round. So $k_1$ and $k_2$ have opposite signs. Let $r_1 \le r_2$. Then $|k_3| = |k_1| - |k_2|$. This is @eq:isop-bubble-radii.
:::

::: solution exr:isop-lean
If a factor is $0$, then the left side is $0$. Otherwise the logarithm is concave, so $\frac1n \sum_i \log a_i \le \log \big( \frac1n \sum_i a_i \big)$. Take the exponential function of both sides and multiply by $n$. Mathlib has the weighted inequality, and we use it with the weights $\frac1n$.

```lean
import Mathlib.Analysis.MeanInequalities

theorem mul_geom_mean_le_sum {ι : Type*} [Fintype ι] [Nonempty ι]
    (a : ι → ℝ) (ha : ∀ i, 0 ≤ a i) :
    Fintype.card ι * (∏ i, a i) ^ (1 / (Fintype.card ι : ℝ)) ≤ ∑ i, a i := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have h := Real.geom_mean_le_arith_mean_weighted Finset.univ
    (fun _ => 1 / (Fintype.card ι : ℝ)) a (fun _ _ => by positivity)
    (by simp [hn.ne']) (fun i _ => ha i)
  rw [Real.finsetProd_rpow _ _ (fun i _ => ha i), ← Finset.mul_sum] at h
  calc Fintype.card ι * (∏ i, a i) ^ (1 / (Fintype.card ι : ℝ))
      ≤ Fintype.card ι * (1 / (Fintype.card ι : ℝ) * ∑ i, a i) :=
        mul_le_mul_of_nonneg_left h hn.le
    _ = ∑ i, a i := by field_simp
```
:::

::: solution exr:isop-fuglede
Let $a = \int_0^{2\pi} u^2 \, d\theta$ and $b = \int_0^{2\pi} u'^2 \, d\theta$. Write $u = \sum_k c_k e^{ik\theta}$, so $a = 2\pi \sum_k |c_k|^2$ and $b = 2\pi \sum_k k^2 |c_k|^2$. Because $|u| \le \frac1{10}$, we have $a \le \frac{2\pi}{100}$.

*Step 1: the coefficients $c_0$ and $c_{\pm1}$ are small.* The area is $\frac12 \int (1 + u)^2 = \pi$, so $\int u = -\frac a2$ and $2\pi |c_0|^2 = \frac{a^2}{8\pi} \le 0.0025 \, a$. The center of mass is $0$, so $\int (1 + u)^3 e^{-i\theta} \, d\theta = 0$. This gives $3 \int u e^{-i\theta} = -\int (3u^2 + u^3) e^{-i\theta}$, and
$$ 2\pi |c_1| \le \int \Big( u^2 + \frac{|u|^3}{3} \Big) \, d\theta \le \frac{31}{30} \, a , \qquad 2\pi \big( |c_1|^2 + |c_{-1}|^2 \big) \le \frac1\pi \Big( \frac{31}{30} \Big)^2 a^2 \le 0.0214 \, a . $$

*Step 2: $a$ is less than about $\frac b4$.* The other coefficients have $k^2 \ge 4$. So $b \ge 4 (1 - 0.0025 - 0.0214) \, a \ge 3.9 \, a$.

*Step 3: the length.* For $x \ge 0$ we have $\sqrt{1 + x} \ge 1 + \frac x2 - \frac{x^2}{8}$. With $\rho = 1 + u$, $0.9 \le \rho \le 1.1$ and $u'^2 \le 0.01$
$$ \sqrt{\rho^2 + u'^2} \ge \rho + \frac{u'^2}{2\rho} - \frac{u'^4}{8 \rho^3} \ge 1 + u + \Big( \frac{1}{2.2} - \frac{0.01}{8 \cdot 0.9^3} \Big) u'^2 \ge 1 + u + 0.452 \, u'^2 . $$
We integrate and use $\int u = -\frac a2 \ge -\frac{b}{7.8}$. So $P(E) - 2\pi \ge \big( 0.452 - \frac{1}{7.8} \big) b \ge 0.32 \, b \ge \frac b4$.

*Step 4: the area of the difference.* We have
$$ |E \Delta D| = \int_0^{2\pi} \Big| u + \frac{u^2}{2} \Big| \, d\theta \le 1.05 \int_0^{2\pi} |u| \, d\theta \le 1.05 \sqrt{2\pi a} . $$
So $|E \Delta D|^2 \le 6.93 \, a \le \frac{6.93}{3.9} \, b \le 1.78 \, b \le \frac{1.78}{0.32} (P(E) - 2\pi) \le 8 \, (P(E) - 2\pi)$.
:::
