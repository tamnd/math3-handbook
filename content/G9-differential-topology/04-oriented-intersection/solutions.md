---
title: Solutions
---

## Check yourself

::: answer chk:oint-opening
1. A crossing upwards counts $+1$ and a crossing downwards $-1$. So the curve goes round $4 - 1 = 3$ times counterclockwise.
2. The parity cannot. After a small change $z^2$ has two zeros and $(x^2, y)$ has two or none, so both numbers are even. The numbers of turns are $2$ and $0$, and they are different.
3. The count is the sum of the turns. For $z^2 - \varepsilon$ it is $1 + 1 = 2$ for both signs of $\varepsilon$. For $(x^2 - \varepsilon, y)$ it is $1 - 1 = 0$ with two zeros, and $0$ without zeros.
:::

::: answer chk:oint-orientation
1. The basis of $T_xX$ comes first, then $\mathbf{e}_3$. The determinant of $(\mathbf{e}_2, \mathbf{e}_1, \mathbf{e}_3)$ is $-1$, so the sign is $-1$.
2. The complement $H$ gets its orientation from $Z$, so it stays. By $T_xX = H \oplus T_xW$ the arrow of $W$ turns around. So the point has the sign $+1$ in $\partial W$. The boundary $\partial X$ also changes its orientation, so the sign in $(\partial f)^{-1}(Z)$ is $-1$.
3. The outward vector is $-\mathbf{e}_2$, and $(-\mathbf{e}_2, \mathbf{e}_1)$ is positive. So the $x$-axis runs in the direction $\mathbf{e}_1$, with the half plane on its left.
:::

::: answer chk:oint-number
1. The degree is a sum of three signs, so it is $3$, $1$, $-1$ or $-3$.
2. In dimension $4$ the factor is $(-1)^{2 \cdot 2} = 1$, so the numbers are equal. For two curves in a surface it is $(-1)^{1 \cdot 1} = -1$, so they are opposite.
3. The oriented boundary is the outer circle minus the two inner circles. By @thm:oint-boundary $2 - 5 - d = 0$, so $d = -3$. By @thm:oint-hopf-degree $u$ then extends.
:::

::: answer chk:oint-hopf
1. The antipodal map of $S^n$ has the degree $(-1)^{n+1}$. For $n = 3$ this is $1$, so the map is homotopic to the identity. For $n = 2$ it is $-1$, so the map is not.
2. Let $p$ and $q$ be points in the two holes, and $u(z) = (z - p)(z - q)/|(z - p)(z - q)|$. This is a map on $W$. With the counterclockwise direction its degree is $2$ on the outer circle and $1$ on each inner circle.
3. When the zeros move. For $n = 1$ the circle without the points of $f^{-1}(b)$ is not connected if there are two or more. Also the points on a line cannot pass each other. So @prop:trnv-complement and @lem:oint-move-points need $n \geq 2$. The claim for the maps $S^0 \to S^0$ is true, but we cannot start the induction from it.
:::

::: answer chk:oint-index
1. The field $-V$ has the direction $-v/|v|$, so the antipodal map of $S^{m-1}$ follows. Its degree is $(-1)^m$. So the index is $(-1)^m i$.
2. The sum of the indices is the degree of $z^3$ on the circle, which is $3$. Each nondegenerate zero has the index $\pm 1$, so there are at least three. The field $F(z) = z^3 - c(1 - |z|^2)$ with $c > 0$ has exactly three. A zero has $z^3 = c(1 - |z|^2) > 0$, so $z = r e^{2\pi ij/3}$ with the one $r \in (0, 1)$ for which $r^3 = c(1 - r^2)$. At $z = r$ the derivative is $(a, b) \mapsto (3r^2a + 2cra, \, 3r^2b)$, with a positive determinant. The other two zeros are the same up to a rotation, since $F(e^{2\pi i/3}z) = F(z)$.
3. We get $-w^2 \cdot w^{-2} \, \partial_w = -\partial_w$. This field has no zero at $w = 0$. So the field $z^2 \partial_z$ continues to the whole sphere, and its only zero is $0$, with the index $2 = \chi(S^2)$.
:::

::: answer chk:oint-duality
1. Now $s = 0$, and a closed $0$-form $\omega$ is constant on each component. For a point $p$ with the sign $+1$ the rule is $\omega(p) = \int_M \eta_S \, \omega$. So the integral of $\eta_S$ over the component of $p$ is $1$.
2. Let $x$ be the coordinate of $S^1 = \mathbb{R}/\mathbb{Z}$, and $\sigma$ the area form of $S^2$. The classes are $\pm \sigma/4\pi$ for $\eta_S$ and $\pm dx$ for $\eta_T$. So $S \cdot T = \int_S \eta_T = \pm 1$. With the product orientations all signs are $+1$.
3. Only $E_{R_0}$, which is a product. For $m \neq 0$ the Euler number is $m \neq 0$, so each section has a zero.
:::

::: answer chk:oint-poincare-hopf
1. The sum is $-2$, so $\chi = -2$. If the surface is connected, it is the oriented surface of genus $2$ or the connected sum of four projective planes.
2. The indices are $1$ at $0$ and $-1$ at $\frac{1}{2}$, and $\chi(S^1) = 0$. For $\theta_{-t}$ the signs at the two fixed points are $1$ and $-1$, and $L(\theta_{-t}) = L(\mathrm{id}) = 0$.
3. The Lefschetz number is $1 + \deg f$. For the degree $1$ it is $2$, so by @thm:lef-lefschetz there is a fixed point. The antipodal map has the degree $-1$ and no fixed point.
:::

::: answer chk:oint-linking
1. It is $0$. Lift $L$ out of the plane, at right angles to it. The curves stay disjoint, and then the disc bounded by $K$ does not meet $L$.
2. The factor is $(-1)^{(k+1)^2}$. So the order matters exactly for even $k$.
3. $L$ passes three times upwards through the unit disc, so $\operatorname{lk}(K, L) = 3$ if $K$ runs counterclockwise. A new direction of $K$ gives $\operatorname{lk}(-K, L) = -3$.
:::

::: answer chk:oint-computing
1. If both directions change, both factors of @eq:oint-crossing-sign change their sign, so the crossing stays positive. If one changes, it becomes negative. From below the upper and the lower curve are exchanged, and so is the direction of the $z$-axis. Both change the sign, so the crossing stays positive.
2. The sum of the signs over the crossings with $K$ above and the sum over those with $L$ above are both $\operatorname{lk}(K, L)$. A sum of $r$ signs has the parity of $r$. So the two numbers of crossings have the same parity, and their sum is even.
3. It gives $\operatorname{sign} Q(1) - \operatorname{sign} Q(0) = 1 - 1 = 0$. This is right, since the arrow stays in the first quadrant and does not cross the $x$-axis.
:::

## Exercises

::: solution exr:oint-sine
1. A crossing is at $x = n\pi$. Tangent vectors are $(1, \cos n\pi)$ for $X$ and $(1, 0)$ for $Z$. The determinant is $-\cos n\pi = (-1)^{n+1}$. So the sign is $-1$ where the graph goes up and $+1$ where it goes down.
2. The crossings are those with $-3 \leq n \leq 3$. Four of them have odd $n$ and three have even $n$, so the sum is $4 - 3 = 1$. The part is not a closed curve and has end points, so @thm:oint-homotopy does not apply to it. The signs alternate along the graph, so their sum is $-1$, $0$ or $1$.
:::

::: solution exr:oint-double
1. With $z = x + iy$ the field is $z^2$. At $e^{is}$ it has the angle $2s$, so the index is $2$.
2. The field is $z^2 - \varepsilon$. The zeros are $(\pm\sqrt{\varepsilon}, 0)$ for $\varepsilon > 0$ and $(0, \pm\sqrt{-\varepsilon})$ for $\varepsilon < 0$. The derivative is $\begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$ with the determinant $4(x^2 + y^2) > 0$. So both zeros have the index $1$, with the sum $2$ as in part 1.
:::

::: solution exr:oint-gradients
1. The gradient of $xy$ is $(y, x)$. It is linear with the determinant $-1$, so the index is $-1$. The gradient of $x^3 - 3xy^2$ is $(3x^2 - 3y^2, -6xy) = 3\bar{z}^2$, so the index is $-2$.
2. Let $f = \operatorname{Re} z^n$. By the Cauchy-Riemann equations the complex derivative is $n z^{n-1} = f_x - i f_y$. So $f_x + i f_y = n\bar{z}^{n-1}$. By @ex:oint-powers the index is $1 - n$.
3. On the unit circle $f = \cos ns$. It is negative on $n$ arcs, so $n$ valleys go down from $\mathbf{0}$, and $n$ ridges go up. The index is $1$ minus the number of valleys. For $n = 2$ this is an ordinary saddle.
:::

::: solution exr:oint-square-plus-one
1. With $w = 1/z$ at both ends the map is $w \mapsto w^2/(1 + w^2)$, which is smooth near $0$. The preimages of $0$ are $\pm i$. The derivative there is multiplication by $2z \neq 0$, and its real determinant is $|2z|^2 > 0$. So the degree is $2$.
2. The map is $f$ followed by the complex conjugation, which has the degree $-1$ on the sphere. So the degree is $-2$.
3. The point $\infty$ is fixed, with $df = 0$ in the coordinate $w$. So $\det(1 - df) = 1$. The other fixed points solve $z^2 - z + 1 = 0$, so $z = (1 \pm i\sqrt{3})/2$. There $1 - df$ is multiplication by $1 - 2z = \mp i\sqrt{3}$, with the determinant $3 > 0$. The sum of the signs is $3$, and $L(f) = 1 + \deg f = 3$.
:::

::: solution exr:oint-lean-index
On the circle $z \neq 0$, so $(z^k)'/z^k = kz^{k-1}/z^k = k/z$ for each integer $k$. The integral of $1/z$ over the circle is $2\pi i$.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral
import Mathlib.Analysis.Calculus.Deriv.ZPow

open Complex Real

example (k : ℤ) (R : ℝ) (hR : 0 < R) :
    (2 * π * I)⁻¹ * ∮ z in C(0, R), deriv (fun w : ℂ => w ^ k) z / z ^ k = k := by
  have h : ∀ z ∈ Metric.sphere (0 : ℂ) R,
      deriv (fun w : ℂ => w ^ k) z / z ^ k = k * (z - 0)⁻¹ := by
    intro z hz
    have hz0 : z ≠ 0 := by
      rintro rfl
      simp [hR.ne] at hz
    rw [deriv_zpow, zpow_sub_one₀ hz0, sub_zero]
    field_simp
  rw [circleIntegral.integral_congr hR.le h, circleIntegral.integral_const_mul,
    circleIntegral.integral_sub_center_inv 0 hR.ne']
  field_simp
```
:::

::: solution exr:oint-circle-self
1. The surface and $C$ are oriented, so the normal bundle of $C$ is an oriented line bundle and has a unit section. By @lem:trnv-compact-tube a neighbourhood of $C$ is $C \times (-1, 1)$, with $C = C \times \{0\}$. The curve $C \times \{\frac{1}{2}\}$ is homotopic to $C$ and does not meet it. So $C \cdot C = 0$.
2. Let $N \setminus C$ be connected. Take a short arc that crosses $C$ once with the sign $+1$, and join its ends by a path in $N \setminus C$. This is a loop with one crossing, so $I(f, C) = 1$.
   Now let $N \setminus C$ not be connected. Each component has points of the tube, since $N$ is connected. The two sides $C \times (0, 1)$ and $C \times (-1, 0)$ are connected. So there are exactly two components $U_+$ and $U_-$, one for each side. A loop $f$ that is transverse to $C$ passes from $U_-$ to $U_+$ at the crossings of one sign and back at the crossings of the other sign. These alternate along the loop, so $I(f, C) = 0$.
:::

::: solution exr:oint-symmetry-linear
1. Let $D$ be the space $A \cap B$ with the preimage orientation, and let $B \cap A = \epsilon D$ with a sign $\epsilon$. By the definition there is an oriented complement $H$ of $D$ in $A$ with $H \oplus B = V$ and $A = H \oplus D$. In the same way there is $H'$ in $B$ with $H' \oplus A = V$ and $B = H' \oplus \epsilon D$. Here $\dim H = \beta$ and $\dim H' = \alpha$. Hence
$$ V = H \oplus B = H \oplus H' \oplus \epsilon D , \qquad V = H' \oplus A = H' \oplus H \oplus D . $$
By @eq:oint-swap $\epsilon = (-1)^{\alpha\beta}$.
2. Then $D$ is a point with a sign, $\dim A = \beta$ and $\dim B = \alpha$. This is the rule $Z \cdot S = (-1)^{pq} S \cdot Z$ in part 3, at one crossing.
3. For $A \cap B$ the normal vector of $B$ is $\mathbf{e}_1$, since $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ is positive. It lies in $A$, and $(\mathbf{e}_1, \mathbf{e}_2)$ is positive in $A$. So $A \cap B$ has the direction $\mathbf{e}_2$. For $B \cap A$ the normal vector of $A$ is $\mathbf{e}_3$, since $(\mathbf{e}_3, \mathbf{e}_1, \mathbf{e}_2)$ is positive. In $B$ the basis $(\mathbf{e}_3, -\mathbf{e}_2)$ is positive, so the direction is $-\mathbf{e}_2$. This agrees with $(-1)^{1 \cdot 1}$.
:::

::: solution exr:oint-outward-ball
1. For $\mathbf{x} \in \partial D$ and $t \in [0, 1]$ the vector $(1 - t)V(\mathbf{x}) + t\mathbf{x}$ has a positive product with $\mathbf{x}$. So it is not $\mathbf{0}$, and $V/|V|$ is homotopic to the identity on $\partial D$. The degree is $1$. If $V$ had no zero, $V/|V|$ would extend to $D$, and the degree would be $0$ by @thm:oint-boundary.
2. For $t < 1$ the vector $(1 - t)V(\mathbf{x}) + t\mathbf{x}$ is $\mathbf{0}$ only if $V(\mathbf{x}) = -c\mathbf{x}$ with $c = t/(1 - t) \geq 0$. So the homotopy of part 1 exists under this weaker condition too.
3. Let $V(\mathbf{x}) = \mathbf{x} - f(\mathbf{x})$. If $V(\mathbf{x}) = -c\mathbf{x}$ at a point of $\partial D$ with $c \geq 0$, then $f(\mathbf{x}) = (1 + c)\mathbf{x}$. Since $|f(\mathbf{x})| \leq 1$, we have $c = 0$ and $\mathbf{x}$ is a fixed point. In the other case $V$ has a zero by part 2, and this is a fixed point.
4. By @lem:oint-direction the sum is the degree on the boundary, which is $1$.
:::

::: solution exr:oint-hairy-sphere
1. A field without zeros has finitely many zeros, namely none, and the sum over them is $0$. But $\chi(S^{2n}) = 2$.
2. Take the constant field $\partial_z$ on $\mathbb{C}$. In the coordinate $w = 1/z$ it is $-w^2 \partial_w$, by the rule of @chk:oint-index. So it continues to $S^2$ with one zero at $\infty$, of index $2$.
3. No in both cases. A zero with an index is isolated, so there are finitely many zeros. The sums would be a number $\leq 0$ in the first case and $3$ in the second, but the sum is $2$.
:::

::: solution exr:oint-product-field
1. At $(\theta, u)$ take the unit vector $\partial_\theta$ of the first factor. It has no zero.
2. Let both dimensions be positive. The proof of @thm:oint-hopf-field gives fields $V$ and $W$ with nondegenerate zeros only. The field $(V, W)$ is $\mathbf{0}$ exactly at the pairs $(p, q)$ of zeros. The derivative there is $\begin{pmatrix} dV_p & 0 \\ 0 & dW_q \end{pmatrix}$, so the index is the product of the indices. The sum over all pairs is the product of the two sums. If a factor has the dimension $0$, the formula counts copies of the other factor.
3. Yes. By part 2 $\chi(M)\chi(N) = 0$, so one factor has the Euler characteristic $0$. It has a positive dimension, and by @thm:oint-hopf-field it has a field without zeros.
:::

::: solution exr:oint-link-direction
1. A new direction of $K$ changes the orientation of $K \times L$, so the degree changes its sign. The same holds for $L$. If both change, the number stays the same.
2. The map $\rho$ is an isometry with a linear part $R$ of determinant $-1$. The direction from $\rho(x)$ to $\rho(y)$ is $R\lambda(x, y)$. The map $R \colon S^2 \to S^2$ has the degree $-1$, so the linking number changes its sign.
3. During the motion the images of $K$ and $L$ stay disjoint, so the linking number does not change. With part 2 $\operatorname{lk}(K, L) = -\operatorname{lk}(K, L)$. So it is $0$. For example, the Hopf link cannot be moved to its mirror image with these directions.
:::

::: solution exr:oint-surface-sphere
1. The integral is $4\pi \deg f$ by @lem:oint-degree-homology. By part 2 of @thm:oint-hopf-degree $f$ is homotopic to a constant map exactly if $\deg f = 0$.
2. The vector $V(x)$ is the part of $\mathbf{v}$ at right angles to $n(x)$, so it is tangent to $\Sigma$. It is $\mathbf{0}$ exactly if $n(x) = \pm\mathbf{v}$. At such a point $\mathbf{v} \cdot n$ has a maximum or a minimum on $\Sigma$, so its derivative is $0$. Hence $dV = -(\mathbf{v} \cdot n) \, dn = \mp dn$. This is an endomorphism of $T_x\Sigma$, and the spaces $T_x\Sigma$ and $T_{n(x)}S^2$ are the same plane with the same orientation, since $n(x)$ comes first in both cases. The dimension is $2$, so $\det(\mp dn) = \det dn$. This is not $0$, since $\pm\mathbf{v}$ are regular values. So the zeros are nondegenerate, and the index is the sign of $x$ as a preimage under $n$. The points over $\mathbf{v}$ have the sum $\deg n$, and so have the points over $-\mathbf{v}$. By @thm:oint-poincare-hopf $2 \deg n = \chi(\Sigma)$.
3. Exactly if $\deg n = 0$, so if $\chi(\Sigma) = 0$. This is the case of the torus, for each embedding.
:::

::: solution exr:oint-gauss-random
1. The two functions below make the curves and the polygons. The functions `Linking` and `Gauss` are those of Section 4.9 and its file. For the seed $1833$ and polygons with $200$ corners the linking number is $0$ for $32$ pairs, $1$ for $9$, $-1$ for $8$ and $2$ for one pair. For $400$ points on each curve the largest error of the integral is $2 \cdot 10^{-7}$.

```go file=examples/G9/index/index_test.go region=random
// fourier returns a random closed curve with the frequencies 1, 2 and 3.
func fourier(rng *rand.Rand) Curve {
    var a, b [4][3]float64
    for f := 1; f <= 3; f++ {
        for i := range a[f] {
            a[f][i] = rng.NormFloat64() / float64(f)
            b[f][i] = rng.NormFloat64() / float64(f)
        }
    }
    return func(t float64) (x, dx [3]float64) {
        for f := 1; f <= 3; f++ {
            w := float64(f)
            s, c := math.Sincos(w * t)
            for i := range x {
                x[i] += a[f][i]*c + b[f][i]*s
                dx[i] += w * (b[f][i]*c - a[f][i]*s)
            }
        }
        return x, dx
    }
}

// inscribe returns the polygon through n points of the curve, with the unit
// 1/10000.
func inscribe(c Curve, n int) Polygon {
    out := make(Polygon, n)
    for i := range out {
        x, _ := c(2 * math.Pi * float64(i) / float64(n))
        out[i] = round(x)
    }
    return out
}
```

2. Where the curves have the distance $\delta$, the integrand has a peak with a height of the order $1/\delta^2$ and a width of the order $\delta$. If the step of the parameter is not much smaller than $\delta$, the rule misses the peak or counts it too often. So the error grows quickly when $\delta$ gets close to the step.
   For the polygon, move each point of the curve on a straight way to the point of the polygon with the same parameter. If $|x''| \leq C$ and the step is $h$, this way has a length of at most $Ch^2/8$. If the sum of these bounds for both curves is less than the distance of the curves, then they stay disjoint on the way, and the linking numbers are equal.
:::

::: solution exr:oint-torus-fixed
1. Lift a homotopy from $f_A$ to $f$ to $\mathbb{R}^n$, starting with $x \mapsto Ax$. This gives $F_t$ with $F_0(x) = Ax$. For $k \in \mathbb{Z}^n$ the vector $F_t(x + k) - F_t(x)$ is in $\mathbb{Z}^n$ and is continuous in $t$ and $x$, so it is $Ak$ for all $t$. Let $F = F_1$ and $g(x) = F(x) - Ax$. Then $g(x + k) = g(x)$.
2. The equation is $x = (1 - A)^{-1}(g(x) - c)$. The function $g$ is continuous and periodic, so it is bounded. The right side is a continuous map from $\mathbb{R}^n$ to a closed ball, and it maps this ball to itself. By the theorem of Brouwer it has a fixed point.
3. Let $x$ solve the equation for $c$, and let $x' = x + k$ solve it for $c'$. Then $c' = F(x + k) - x - k = c + (A - 1)k$. So solutions for $c$ and $c'$ give the same point of $T^n$ only if $c - c' \in (1 - A)\mathbb{Z}^n$. The index of this subgroup in $\mathbb{Z}^n$ is $|\det(1 - A)|$. So there are at least so many fixed points.
4. By @thm:oint-lefschetz-count the sum is $L(f) = L(f_A)$. All $|\det(1 - A)|$ fixed points of $f_A$ have the sign of $\det(1 - A)$. So the sum is $\det(1 - A)$.
:::

::: solution exr:oint-odd-euler
1. Let $V$ be a field with finitely many zeros. The field $-V$ has the same zeros, and by @chk:oint-index each index is multiplied by $(-1)^m$. By @thm:oint-poincare-hopf both sums are $\chi(M)$. So $\chi(M) = (-1)^m \chi(M)$, and $\chi(M) = 0$ for odd $m$. The index and the theorem need no orientation.
2. The diagonal is the graph of the identity, so by @thm:oint-lefschetz-count $\Delta \cdot \Delta = L(\mathrm{id}) = \chi(M)$. For odd $m$ the submanifold $\Delta$ has odd dimension in a manifold of the dimension $2m$. By part 4 of @prop:oint-symmetry $\Delta \cdot \Delta = 0$.
3. Let $F_j$ be the set of the fixed points of $\phi_t$ for $t = 2^{-j}$. The map $\phi_t$ is homotopic to the identity, so $L(\phi_t) = \chi(M) \neq 0$, and $F_j$ is not empty by @thm:lef-lefschetz. It is closed, and $F_{j+1} \subseteq F_j$, since $\phi_{2t} = \phi_t \circ \phi_t$. The manifold is compact, so there is a point $x$ in all $F_j$. It is fixed by $\phi_t$ for all $t = r \, 2^{-j}$ with $r \in \mathbb{Z}$. These numbers are dense in $\mathbb{R}$, so $\phi_t(x) = x$ for all $t$ by continuity.
:::

::: solution exr:oint-hopf-map
1. The fibres are $L = \{(0, w) : |w| = 1\}$ over $0$ and $K = \{(z, 0) : |z| = 1\}$ over $\infty$. The disc
$$ D = \{ (e^{i\theta}\sin\varphi, \, \cos\varphi) : 0 \leq \varphi \leq \pi/2 \} \subset S^3 $$
has the boundary $K$. It meets $L$ only in $(0, 1)$. There the tangent space of $D$ is the $z$-plane, and the tangent of $L$ is $(0, i)$. So the crossing is transverse. Project from the point $(1, -1)/\sqrt{2}$, which is outside $D$ and $L$. By @prop:oint-linking-bound the linking number is $\pm 1$. *Any two fibres.* The fibres are the circles $e^{is}c$ with $c \in S^3$. The direction of growing $s$ is the preimage orientation of all fibres, or of none, since $S^2$ is connected. By @lem:oint-move-points there is a family of diffeomorphisms of $S^2$ that moves $0$ and $\infty$ to two given different points, on smooth paths $a_t \neq b_t$. A path in $S^2$ lifts to a path in $S^3$, since $p$ is a fibre bundle. So the fibres over $a_t$ and $b_t$ move continuously, and they are disjoint. The paths do not fill $S^2$ by @thm:pou-sard, so we can project from a point that no fibre meets on the way. Hence the linking number stays the same.
2. Let $q^{-1}(a) = \{a_1, \dots, a_r\}$ with the signs $\alpha_i$, and $q^{-1}(b) = \{b_1, \dots, b_s\}$ with the signs $\beta_j$. The preimage of $a$ under $q \circ p$ is the union of the fibres $p^{-1}(a_i)$. The map $dq$ carries the normal space of the fibre to $T_aS^2$ and multiplies the orientation by $\alpha_i$. So the orientation of $p^{-1}(a_i)$ in $(q \circ p)^{-1}(a)$ is $\alpha_i$ times the one of part 1. The degree of a map on a disjoint union is the sum of the degrees. All points $a_i$ and $b_j$ are different. So the linking number is
$$ \sum_{i, j} \alpha_i \beta_j h = \Bigl( \sum_i \alpha_i \Bigr) \Bigl( \sum_j \beta_j \Bigr) h = d^2 h . $$
:::

::: solution exr:oint-cp2-maps
1. Scale a fixed point such that one coordinate is $1$. Then $[x^d, y^d, z^d] = [x, y, z]$ says that each other coordinate is $0$ or satisfies $x^{d-1} = 1$. There are $3$ points with one coordinate that is not $0$, $3(d - 1)$ points with two, and $(d - 1)^2$ with three. The sum is $d^2 + d + 1$. In the chart $z = 1$ the map is $(x, y) \mapsto (x^d, y^d)$. At a fixed point its derivative is the diagonal matrix with the entries $dx^{d-1}$ and $dy^{d-1}$, and each entry is $0$ or $d$. So $1 - df$ is a complex matrix with the entries $1$ or $1 - d \neq 0$ on the diagonal. Its real determinant is positive, and the sign is $+1$.
2. The Lefschetz number is $L(f) = 1 + d + d^2$. It is odd for each integer $d$, so it is not $0$, and $f$ has a fixed point. For $d \neq 0, -1$ we have $1 + d + d^2 \geq 3$. By @eq:oint-lefschetz the sum of the signs is at least $3$, so there are at least three points.
3. The degree is the factor on $H^4$, which is $d^2 \geq 0$. So it is never $-1$. In particular no diffeomorphism of $\mathbb{C}P^2$ reverses the orientation.
:::

::: solution exr:oint-calugareanu
1. Let $q(s, t) = \int_0^1 x'(s + r(t - s)) \, dr$, which is smooth. Then $x(t) - x(s) = (t - s) q(s, t)$ and $q(s, s) = T(s)$. The curve has no double points, so $q(s, t) \neq \mathbf{0}$ for $s \leq t < s + \ell$. So $e = q/|q|$ there, also for $t = s$. Near $t = s + \ell$ we have $x(t) - x(s) = (t - s - \ell) \, q(s + \ell, t)$ with a negative factor. So $e = -q(s + \ell, t)/|q(s + \ell, t)|$, which is smooth, and its value for $t = s + \ell$ is $-T(s)$.
   By the computation of @eq:oint-gauss $e^*\sigma(\partial_s, \partial_t)$ is the integrand of $\operatorname{Wr}$. The set $A$ is compact, and it covers each pair of different points of the curve once. So the integral is finite and is $4\pi \operatorname{Wr}$.
2. We have $c_\varphi = -\sin\varphi \, u + \cos\varphi \, T$, so $c_\varphi \times c = T \times u$. Hence
$$ c^*\sigma(\partial_s, \partial_\varphi) = \det(c, c_s, c_\varphi) = (T \times u) \cdot c_s = \cos\varphi \, \det(T, u, u') + \sin\varphi \, \det(T, u, T') . $$
The integral over $|\varphi| \leq \pi/2$ is $2\det(T, u, u')$, and the integral over $s$ is $4\pi \operatorname{Tw}$.
3. For small $\varepsilon$ the number $\operatorname{lk}(K, K_\varepsilon)$ does not depend on $\varepsilon$, and $4\pi \operatorname{Lk} = \int \lambda_\varepsilon^* \sigma$ with
$$ \lambda_\varepsilon(s, t) = \frac{x(t) + \varepsilon u(t) - x(s)}{|x(t) + \varepsilon u(t) - x(s)|} . $$

*The part $|t - s| \geq h$.* There $|x(t) - x(s)|$ has a positive minimum. So $\lambda_\varepsilon$ and its derivatives converge uniformly to those of $e$ for $\varepsilon \to 0$. The limit is the integral of $e^*\sigma$ over this part. It differs from $4\pi \operatorname{Wr}$ by at most $C_1h$, since $e^*\sigma$ is bounded.

*The strip.* Put $t = s + \varepsilon r$ with $|r| \leq h/\varepsilon$. This keeps the orientation. Then $\lambda_\varepsilon = G/|G|$ with
$$ G(s, r) = r \, q(s, s + \varepsilon r) + u(s + \varepsilon r) . $$
The integrand is $\det(G, G_s, G_r)/|G|^3$, as in @eq:oint-gauss. For small $h$ the vectors $q$ and $u$ are close to $T(s)$ and $u(s)$, which are orthogonal unit vectors. So $|G| \geq (1 + |r|)/4$. The derivative of $q(s, s + \varepsilon r)$ in $s$ is bounded, so $|G_s| \leq C(1 + |r|)$. We have $G_r = q + \varepsilon R$ with $|R| \leq C(1 + |r|)$, and $G \times q = u \times q$. So $|G \times G_r| \leq C(1 + \varepsilon(1 + |r|)^2)$. Together the integrand is at most
$$ C' \bigl( (1 + |r|)^{-2} + \varepsilon \bigr) . $$
The term $\varepsilon$ gives at most $2C'\ell h$ to the integral. The other term has a finite integral over all $r$, so by dominated convergence we may take the limit $\varepsilon \to 0$ under the integral. In the limit $G = rT + u$. With $r = \tan\varphi$ the direction of $G$ is $\cos\varphi \, u + \sin\varphi \, T$, the map $c$ of part 2, and $r$ from $-\infty$ to $\infty$ is $\varphi$ from $-\pi/2$ to $\pi/2$. So the integral over the strip differs from $4\pi \operatorname{Tw}$ by at most $C_2h$ in the limit $\varepsilon \to 0$.

*The end.* We have $|4\pi \operatorname{Lk} - 4\pi \operatorname{Wr} - 4\pi \operatorname{Tw}| \leq (C_1 + C_2)h$ for all small $h$. So the formula holds.

4. In a plane the three vectors in the determinant are dependent, so $\operatorname{Wr} = 0$ and $\operatorname{Tw} = \operatorname{Lk}$ is an integer. In general only $\operatorname{Lk}$ is an integer. Only $\operatorname{Wr}$ is determined by the curve $x$; $\operatorname{Lk}$ and $\operatorname{Tw}$ depend on the ribbon. So all ribbons on the same curve have the same difference $\operatorname{Lk} - \operatorname{Tw}$. Fuller takes this as the definition of the writhe [@fuller1971].
:::
