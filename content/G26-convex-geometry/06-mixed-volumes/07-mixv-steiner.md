---
title: The Steiner formula
---

In @ex:mixv-cube the volume of the parallel body of a cube is a polynomial in $t$. The same is true for every convex body, and the coefficients are mixed volumes with copies of the ball.

## Quermassintegrals

::: theorem thm:mixv-steiner (Steiner's formula) {lean="none: Mathlib has no Steiner formula"}
Let $K$ be a convex body in $\mathbb{R}^n$. For all $t \ge 0$,
$$ \operatorname{vol}(K + tB) = \sum_{j=0}^n \binom{n}{j} W_j(K) \, t^j , \qquad W_j(K) = V(K[n - j], B[j]) . $$ {#eq:mixv-steiner}
:::

::: proof
Put $s = 1$ and $L = B$ in @eq:mixv-binomial, and write $j$ for the number of copies of $B$.
:::

::: definition def:mixv-quermassintegral (Quermassintegrals and the Steiner polynomial) {lean="none: Mathlib has no mixed volumes"}
The number $W_j(K)$ in @eq:mixv-steiner is the $j$-th **quermassintegral** of $K$, and the polynomial on the right side is the **Steiner polynomial** of $K$. The surface area of $K$ is $S(K) = nW_1(K) = nV(K, \dots, K, B)$.
:::

Here $W_0(K) = \operatorname{vol}(K)$ and $W_n(K) = \operatorname{vol}(B) = \kappa_n$. By @eq:mixv-ball-measure, $W_{n-1}(K) = V(B, \dots, B, K) = \kappa_n w(K)/2$. For the unit cube, @ex:mixv-cube gives $W_1 = 2$, $W_2 = \pi$ and $S(Q) = 6$, the total area of the six faces.

@fig:mixv-steiner shows the plane case for the triangle $T = \operatorname{conv}\{0, (2, 0), (0, 1)\}$. The rectangles over the edges have the total area $(3 + \sqrt{5}) t$, and the sectors at the corners fill a disc of radius $t$. So the Steiner polynomial of $T$ is $1 + (3 + \sqrt{5}) t + \pi t^2$. The program of the figure checks it by counting the points of a fine grid.

::: figure fig:mixv-steiner {fig=g26-mixv-steiner width=0.85}
The parallel body $T + tB$ of a triangle. Left: the triangle, a rectangle of height $t$ on each edge and a sector at each corner. Right: the three sectors make the disc $tB$.
:::

The surface area is defined for every convex body, also for a body without interior points. By part 3 of @thm:mixv-area-measure, $S(K) = S_K(S^{n-1})$. For a polytope $P$ with interior points, @eq:mixv-polytope-measure gives $S(P) = \sum_{u \in U(P)} |F(P, u)|_{n-1}$, the sum of the areas of the facets. Steiner's formula gives $(\operatorname{vol}(K + sB) - \operatorname{vol}(K))/s \to nW_1(K)$ as $s \downarrow 0$. So $S(K)$ is the Minkowski content $\mathcal{M}(K)$ of @def:brmk-content, and @prop:brmk-content gives the isoperimetric inequality $S(K) \ge n \kappa_n^{1/n} \operatorname{vol}(K)^{(n-1)/n}$ for convex bodies. @thm:mixv-first with $L = B$ gives it too. Section 8.2 shows that $S(K)$ measures the boundary of $K$.

::: proposition prop:mixv-flat (Flat bodies) {lean="none: Mathlib has no mixed volumes"}
Let $n \ge 2$, and let $K$ be a convex body of dimension $n - 1$ in a hyperplane orthogonal to the unit vector $u$. Then $S_K = |K|_{n-1} (\delta_u + \delta_{-u})$ and $S(K) = 2|K|_{n-1}$.
:::

::: proof
By part 3 of @thm:mixv-rules and the uniqueness in @thm:mixv-area-measure, $S_K$ does not change under translations, so let $K \subseteq u^\perp$. Let $P$ be a polytope in $u^\perp$. If $\dim P = n - 1$, then $U(P) = \{u, -u\}$, $F(P, \pm u) = P$ and $v(P, \dots, P) = |P|_{n-1}$ by part 3 of @prop:mixv-alternating. If $\dim P < n - 1$, then $U(P)$ is empty and $|P|_{n-1} = 0$. In both cases @eq:mixv-polytope-measure gives $S_P = |P|_{n-1} (\delta_u + \delta_{-u})$. By @thm:cbod-polytopes there are polytopes $P_k \subseteq K$ with $P_k \to K$. Then $S_{P_k} \to S_K$ weakly by part 5 of @thm:mixv-area-measure, and $|P_k|_{n-1} \to |K|_{n-1}$ by @prop:cbod-volume in $u^\perp$.
:::

## Intrinsic volumes

::: definition def:mixv-intrinsic-volume (Intrinsic volumes) {lean="none: Mathlib has no intrinsic volumes"}
For a convex body $K$ in $\mathbb{R}^n$ and $j = 0, \dots, n$, the $j$-th **intrinsic volume** of $K$ is
$$ V_j(K) = \binom{n}{j} \frac{W_{n-j}(K)}{\kappa_{n-j}} . $$
:::

Then Steiner's formula reads $\operatorname{vol}(K + tB) = \sum_{j=0}^n \kappa_{n-j} V_j(K) \, t^{n-j}$. We have $V_n(K) = \operatorname{vol}(K)$, $V_0(K) = 1$, and $V_{n-1}(K) = S(K)/2$ since $\kappa_1 = 2$. By @eq:mixv-ball-measure,
$$ V_1(K) = \frac{n W_{n-1}(K)}{\kappa_{n-1}} = \frac{n \kappa_n}{2 \kappa_{n-1}} \, w(K) . $$ {#eq:mixv-first-intrinsic}

Let $Q = [0, a_1] \times \dots \times [0, a_n]$ be a box. The proof of @ex:mixv-cube with the sides $a_i$ in place of $1$ gives $\operatorname{vol}(Q + tB) = \sum_J \kappa_{|J|} t^{|J|} \prod_{i \notin J} a_i$, the sum over all $J \subseteq \{1, \dots, n\}$. So $V_j(Q)$ is the elementary symmetric function $e_j(a_1, \dots, a_n)$, the sum of the products of $j$ different sides. For the rectangle $[0, 1] \times [0, 2]$ we find $V_0 = 1$, $V_1 = 3$ and $V_2 = 2$. As a flat box $1 \times 2 \times 0$ in space it has $e_1 = 3$, $e_2 = 2$ and $e_3 = 0$: the same numbers, and a $0$ at the end. The name "intrinsic" says that this always happens.

::: proposition prop:mixv-intrinsic (Intrinsic volumes do not depend on the space) {lean="none: Mathlib has no intrinsic volumes"}
Let $K$ be a convex body in $\mathbb{R}^n$, and identify $\mathbb{R}^n$ with $\mathbb{R}^n \times \{0\} \subseteq \mathbb{R}^{n+1}$. Then $V_j(K)$ is the same in $\mathbb{R}^n$ and in $\mathbb{R}^{n+1}$ for $j \le n$, and $V_{n+1}(K) = 0$ in $\mathbb{R}^{n+1}$. So if $K$ lies in an affine subspace $E$ of dimension $k$, then $V_j(K)$ for $j \le k$ is the intrinsic volume of $K$ in $E$, $V_k(K) = |K|_k$, and $V_j(K) = 0$ for $j > k$.
:::

::: proof
Write $B'$ for the unit ball of $\mathbb{R}^{n+1}$ and $W_i'$ for the quermassintegrals in $\mathbb{R}^{n+1}$. A point $(x, s)$ lies in $K + tB'$ if and only if $|s| \le t$ and $x \in K + \sqrt{t^2 - s^2} \, B$. By @thm:fub-tonelli and @eq:mixv-steiner,
$$ \operatorname{vol}_{n+1}(K + tB') = \int_{-t}^{t} \operatorname{vol}(K + \sqrt{t^2 - s^2} \, B) \, ds = \sum_{j=0}^n \binom{n}{j} W_j(K) \int_{-t}^{t} (t^2 - s^2)^{j/2} \, ds . $$
The same computation for the ball $tB_{j+1}$ of $\mathbb{R}^{j+1}$, with $\operatorname{vol}(rB_j) = \kappa_j r^j$, gives $\int_{-t}^{t} (t^2 - s^2)^{j/2} \, ds = t^{j+1} \kappa_{j+1}/\kappa_j$. The left side is $\sum_{i=0}^{n+1} \binom{n+1}{i} W_i'(K) t^i$. Both sides are polynomials in $t > 0$, so their coefficients agree: $W_0'(K) = 0$, and
$$ \binom{n+1}{j+1} \frac{W_{j+1}'(K)}{\kappa_{j+1}} = \binom{n}{j} \frac{W_j(K)}{\kappa_j} \qquad (0 \le j \le n) . $$
With $m = n - j$ the left side is $V_m(K)$ in $\mathbb{R}^{n+1}$, and the right side is $V_m(K)$ in $\mathbb{R}^n$. Also $V_{n+1}(K) = W_0'(K) = 0$.

For the last claim, $V_j$ does not change under the maps $x \mapsto gx + y$ with $g \in O(n)$, by parts 3 and 4 of @thm:mixv-rules and $gB = B$. Such a map takes $E$ onto $\mathbb{R}^k \times \{0\}$. Apply the first part $n - k$ times, and use $V_k = \operatorname{vol}_k$ in $\mathbb{R}^k$.
:::

A test: the segment $K = [0, (1, 0)]$ in the plane has $w_K(u) = |u_1|$ and $w(K) = \frac{1}{2\pi} \int_0^{2\pi} |\cos \theta| \, d\theta = 2/\pi$. Then @eq:mixv-first-intrinsic gives $V_1(K) = \frac{2\pi}{2 \cdot 2} \cdot \frac{2}{\pi} = 1$, the length of $K$, as @prop:mixv-intrinsic says.

::: example ex:mixv-tetrahedron (The mean width of a regular tetrahedron)
Let $P \subseteq \mathbb{R}^3$ be a regular tetrahedron with edge $1$, written as $\{x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, 4\}$ with unit vectors $a_i$. For the vertices $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$, $(-1, -1, 1)$, scaled by $1/(2\sqrt{2})$, the outer normals are minus the vertices divided by $\sqrt{3}$, so $\langle a_i, a_k \rangle = -1/3$ for $i \ne k$. Let $\theta = \arccos(1/3)$ be the angle between two faces.

Let $p(x)$ be the nearest point of $P$ to $x$ (@prop:cvxh-nearest). The criterion there says that $x - p(x)$ lies in the normal cone $N(P, p(x))$. Conversely, if $y \in P$, $v \in N(P, y)$ and $0 < |v| \le t$, then $p(y + v) = y$. So $(P + tB) \setminus P$ is the disjoint union of the sets $y + v$ with $y \in P$, $v \in N(P, y)$ and $0 < |v| \le t$. Sort the points $y$ by their active set $I(y)$. By @lem:pltp-normal-cone, $N(P, y) = \operatorname{pos}\{a_i : i \in I(y)\}$, and by part 2 of @prop:pltp-faces the points with $I(y) = I$ form the relative interior of a face.

- $|I(y)| = 1$: the four facets give the volume $t$ times the total area of the facets.
- $|I(y)| = 2$: for an edge in the facets $i$ and $k$, the cone $\operatorname{pos}\{a_i, a_k\}$ is a plane angle orthogonal to the edge, with the opening $\arccos(-1/3) = \pi - \theta$. By @thm:fub-tonelli and @prop:cvar-rotation the six edges give $6 \cdot \frac{(\pi - \theta) t^2}{2}$.
- $|I(y)| = 3$: at a vertex $y$ the set is $N(P, y) \cap tB$ without $0$, which is $t$ times a fixed set. These give $c \, t^3$.

Comparison with @eq:mixv-steiner gives $3W_2(P) = 3(\pi - \theta)$. So
$$ V_1(P) = \frac{3 W_2(P)}{\kappa_2} = \frac{3(\pi - \arccos(1/3))}{\pi} = 1.8245\ldots , $$
and by @eq:mixv-first-intrinsic the mean width is $w(P) = V_1(P)/2 = 0.9123$. The program `examples/G26/mixed` computes $w(P)$ from @eq:cbod-mean-width by quadrature on the sphere, and it finds the same value to four digits.
:::

```go file=examples/G26/mixed/mixed.go region=meanwidth
// MeanWidth returns the mean width (1/(4 pi)) * integral of h(u) + h(-u)
// over the unit sphere, for the polytope with the given corners in space.
// The rule uses k layers of equal area in z = cos(theta) and 2k angles phi.
func MeanWidth(corners [][3]float64, k int) float64 {
    h := func(u [3]float64) float64 {
        m := math.Inf(-1)
        for _, c := range corners {
            m = math.Max(m, c[0]*u[0]+c[1]*u[1]+c[2]*u[2])
        }
        return m
    }
    sum := 0.0
    for i := 0; i < k; i++ {
        z := -1 + (float64(i)+0.5)*2/float64(k)
        r := math.Sqrt(1 - z*z)
        for j := 0; j < 2*k; j++ {
            phi := (float64(j) + 0.5) * math.Pi / float64(k)
            u := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
            v := [3]float64{-u[0], -u[1], -u[2]}
            sum += h(u) + h(v)
        }
    }
    // Each point carries the area 4 pi / (2 k^2), and the mean divides by 4 pi.
    return sum / (2 * float64(k) * float64(k))
}
```

At the volume $1$ the regular tetrahedron has $V_1 = 3.7214$, the cube has $V_1 = 3$, and the ball has $V_1 = 4r = 2.4814$ with $r = (3/(4\pi))^{1/3}$. Urysohn's inequality in Section 8.5 says that among all convex bodies of a given volume the ball has the smallest mean width.

::: check chk:mixv-steiner

1. Find the Steiner polynomial of the rectangle $[0, a] \times [0, b]$, and read off $W_1$ and $V_1$.
2. Find $V_0, \dots, V_3$ of the square $[0, 1]^2 \times \{0\}$ in $\mathbb{R}^3$.
3. Use $\operatorname{vol}(rB + tB) = \kappa_3 (r + t)^3$ to find $V_1$ and $V_2$ of a ball of radius $r$ in $\mathbb{R}^3$.
:::
