---
title: Solutions
---

::: solution exr:mixv-perimeter
By Steiner's formula with $n = 2$, $\operatorname{area}(K + tB) = \operatorname{vol}(K) + 2V(K, B) \, t + \pi t^2$, so $S(K) = 2W_1(K) = 2V(K, B)$. For a polygon $P$ with interior points, @eq:mixv-facet-formula with $Q = B$ gives $2V(P, B) = \sum_u h_B(u) \ell_u = \sum_u \ell_u$, the perimeter. For a segment of length $\ell$, the perimeter is $2\ell$, and $\operatorname{area}(K + tB) = 2\ell t + \pi t^2$ gives the same. For a general body, $S(K) = 2V(K, B) = \int_{S^1} h_K \, d\sigma = \pi w(K)$ by @eq:mixv-ball-measure, and this is $\operatorname{per}(K)$ by @prop:cbod-perimeter. For the unit square, @eq:mixv-cube with $n = 2$ is $1 + 4t + \pi t^2$, so $V(Q, B) = 2$, half of $4$.
:::

::: solution exr:mixv-segments
Put $L_j = [0, a_j]$ in @eq:mixv-alternating. For $|J| < n$ the sum $\sum_{j \in J} L_j$ lies in a linear subspace of dimension less than $n$, so its volume is $0$. For $J = \{1, \dots, n\}$ the sum is $M[0, 1]^n$, where the matrix $M$ has the columns $a_j$. By @thm:cvar-linear its volume is $|\det M|$.
:::

::: solution exr:mixv-box-steiner
Cut $Q + tB$ into parts as in @ex:mixv-cube, by the set of coordinates that lie outside their intervals. No coordinate outside gives $Q$. One coordinate gives six slabs, of total volume $2(ab + bc + ca) t$. Two coordinates give twelve quarter cylinders of radius $t$ along the edges, of total volume $\pi (a + b + c) t^2$. Three coordinates give eight eighths of $tB$. So
$$ \operatorname{vol}(Q + tB) = abc + 2(ab + bc + ca) t + \pi (a + b + c) t^2 + \frac{4\pi}{3} t^3 . $$
By @def:mixv-intrinsic-volume, $\binom{3}{j} W_j = \kappa_j V_{3-j}$, so the coefficient of $t^j$ is $\kappa_j V_{3-j}$ with $\kappa_0 = 1$, $\kappa_1 = 2$, $\kappa_2 = \pi$. So $V_3 = abc$, $V_2 = ab + bc + ca$, $V_1 = a + b + c$ and $V_0 = 1$.
:::

::: solution exr:mixv-diagonal
With $L_j = K$ we get $\operatorname{vol}(\sum_{j \in J} L_j) = |J|^n \operatorname{vol}(K)$ by @prop:omeas-dilation, so
$$ n! \, V(K, \dots, K) = \operatorname{vol}(K) \sum_{k=1}^n (-1)^{n-k} \binom{n}{k} k^n . $$
The sum counts the maps from $\{1, \dots, n\}$ onto $\{1, \dots, n\}$ by inclusion and exclusion: $\binom{n}{k} k^n$ counts the maps into a set of $k$ chosen values. The maps onto are the $n!$ permutations.
:::

::: solution exr:mixv-disc-space
Always $V_0 = W_n/\kappa_n = 1$. A segment lies in a line, so by @prop:mixv-intrinsic $V_1 = \ell$ and $V_2 = V_3 = 0$. A disc $D$ lies in a plane, so $V_3 = 0$, $V_2 = \pi r^2$, and $V_1$ is computed in the plane. There $V_1 = \binom{2}{1} W_1/\kappa_1 = V(D, B)$, which is half the perimeter by @exr:mixv-perimeter. So $V_1 = \pi r$.
:::

::: solution exr:mixv-edge-formula
The edges of $P$ have the normals $\pm e_1, \pm e_2$ and the length $1$. With $h_Q(e_1) = 2$, $h_Q(e_2) = 1$ and $h_Q(-e_1) = h_Q(-e_2) = 0$ we get $2V(P, Q) = 3$. The edges of $Q$ have the normals $-e_2$, $-e_1$ and $(1, 2)/\sqrt{5}$, with the lengths $2$, $1$ and $\sqrt{5}$. Here $h_P(-e_1) = h_P(-e_2) = 0$ and $h_P((1, 2)/\sqrt{5}) = 3/\sqrt{5}$, at the corner $(1, 1)$. So $2V(Q, P) = 3$ again. The sum $P + Q$ has the corners $(0, 0)$, $(3, 0)$, $(3, 1)$, $(1, 2)$, $(0, 2)$ and the area $5$, and $5 - 1 - 1 = 3$. The Go test `TestMixedAreaSquareTriangle` checks $V(P, Q) = V(Q, P) = 1.5$.
:::

::: solution exr:mixv-reflection
An invertible affine map $x \mapsto Ax + b$ multiplies $\operatorname{vol}(T)$, $\operatorname{vol}(T - T)$ and $V(T, -T)$ by $|\det A|$ (@thm:mixv-rules, parts 3 and 4). So let $T = \operatorname{conv}\{0, e_1, e_2\}$. The sum of two polytopes is the convex hull of the sums of their corners, so $T - T$ is the convex hull of $0, \pm e_1, \pm e_2, \pm(e_1 - e_2)$. This is the hexagon with the corners $(1, 0)$, $(0, 1)$, $(-1, 1)$, $(-1, 0)$, $(0, -1)$, $(1, -1)$, and the shoelace formula gives the area $3 = 6 \operatorname{vol}(T)$. By @eq:mixv-binomial, $3 = \operatorname{vol}(T) + 2V(T, -T) + \operatorname{vol}(-T) = 1 + 2V(T, -T)$, so $V(T, -T) = 1 = 2 \operatorname{vol}(T)$.
:::

::: solution exr:mixv-three
Let $L_1 = [0, e_1]$, $L_2 = [0, e_2]$, $L_3 = B$. Sets in a plane have volume $0$. By Steiner's formula, $\operatorname{vol}(L_1 + B) = \kappa_3 + \kappa_2 = \frac{4\pi}{3} + \pi$, and for the unit square $L_1 + L_2$, with the intrinsic volumes $1, 2, 1, 0$, $\operatorname{vol}(L_1 + L_2 + B) = \frac{4\pi}{3} + 2\pi + 2$. Then
$$ 6V(L_1, L_2, B) = \Big( \frac{4\pi}{3} + 2\pi + 2 \Big) - 2 \Big( \frac{4\pi}{3} + \pi \Big) + \frac{4\pi}{3} = 2 , $$
so $V(L_1, L_2, B) = \frac13$.
:::

::: solution exr:mixv-lean-polar
On paper. Expand $\langle sx + ty, A(sx + ty) \rangle$ by linearity in each slot. The two middle terms are $st \langle x, Ay \rangle$ and $st \langle y, Ax \rangle$, and $\langle y, Ax \rangle = \langle A^T y, x \rangle = \langle x, Ay \rangle$ since $A^T = A$. Put $s = t = 1$ for the second claim.

```lean
import Mathlib
open Matrix

theorem g26_mixv_polarization {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (hA : Aᵀ = A)
    (x y : Fin n → ℝ) (s t : ℝ) :
    (s • x + t • y) ⬝ᵥ (A *ᵥ (s • x + t • y))
      = s ^ 2 * (x ⬝ᵥ (A *ᵥ x)) + 2 * s * t * (x ⬝ᵥ (A *ᵥ y))
        + t ^ 2 * (y ⬝ᵥ (A *ᵥ y)) := by
  have hsym : y ⬝ᵥ (A *ᵥ x) = x ⬝ᵥ (A *ᵥ y) := by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hA, dotProduct_comm]
  simp only [Matrix.mulVec_add, Matrix.mulVec_smul, dotProduct_add, add_dotProduct,
    dotProduct_smul, smul_dotProduct, smul_eq_mul, hsym]
  ring

theorem g26_mixv_polar_form {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (hA : Aᵀ = A)
    (x y : Fin n → ℝ) :
    x ⬝ᵥ (A *ᵥ y) = ((x + y) ⬝ᵥ (A *ᵥ (x + y)) - x ⬝ᵥ (A *ᵥ x) - y ⬝ᵥ (A *ᵥ y)) / 2 := by
  have h := g26_mixv_polarization A hA x y 1 1
  simp only [one_smul] at h
  rw [h]; ring
```

In the first theorem, `hsym` is the symmetry $\langle y, Ax \rangle = \langle x, Ay \rangle$, and `simp only` expands the products by linearity. The second theorem is the first with $s = t = 1$.
:::

::: solution exr:mixv-parallel-surface
For $s > 0$ we have $(K + tB) + sB = K + (t + s)B$. Steiner's formula for the body $K + tB$ gives $S(K + tB) = \lim_{s \downarrow 0} (\operatorname{vol}(K + (t + s)B) - \operatorname{vol}(K + tB))/s$, the derivative of $f(t) = \sum_j \binom{n}{j} W_j(K) t^j$ from the right. Since $f$ is a polynomial, this is $f'(t) = \sum_{j \ge 1} j \binom{n}{j} W_j t^{j-1}$, and $j \binom{n}{j} = n \binom{n-1}{j-1}$.
:::

::: solution exr:mixv-permutahedron
A translation does not change volumes. So $p(\Pi_4)$ has the volume of the zonotope of the six vectors $p(e_i - e_j)$, $i < j$, where $p(e_4) = 0$. By @eq:mixv-zonotope this is the sum of $|\det|$ over the $20$ triples. A triple is a set of $3$ edges of the complete graph on $\{1, 2, 3, 4\}$. If the edges form a triangle, the three vectors with signs add to $0$, and $\det = 0$. Otherwise the $3$ edges have no cycle on $4$ points, so they form a tree. A tree has a leaf $v \ne 4$, and row $v$ of the matrix has one entry $\pm 1$. Expand along it and remove the leaf; by induction $\det = \pm 1$. There are $4$ triangles, so $\operatorname{vol}_3(p(\Pi_4)) = 20 - 4 = 16$.

The body $\Pi_4$ lies in the hyperplane $x_1 + x_2 + x_3 + x_4 = 10$ with the unit normal $\nu = \frac12 (1, 1, 1, 1)$. By @prop:mixv-flat, $S_{\Pi_4} = |\Pi_4|_3 (\delta_\nu + \delta_{-\nu})$, and @eq:mixv-cauchy with $u = e_4$ gives $\operatorname{vol}_3(p(\Pi_4)) = |\Pi_4|_3 \, |\langle e_4, \nu \rangle| = \frac12 |\Pi_4|_3$. So $|\Pi_4|_3 = 32$.
:::

::: solution exr:mixv-tetra-shadow
The four faces are equilateral triangles of area $\frac{\sqrt{3}}{4} a^2$, so $S = \sqrt{3} \, a^2$. By @eq:mixv-mean-shadow with $n = 3$, the mean shadow is $\frac{\pi}{4\pi} S = \frac{\sqrt{3}}{4} a^2$, the area of one face.
:::

::: solution exr:mixv-radius
Let $L \subseteq x + RB$. By parts 6, 3 and 2 of @thm:mixv-rules, $V(K, \dots, K, L) \le V(K, \dots, K, x + RB) = R \, V(K, \dots, K, B) = R \, W_1(K)$, and $nW_1(K) = S(K)$. The translation is needed, since $L$ need not lie in $RB$ itself.
:::

::: solution exr:mixv-box-measures
Let all $a_i, b_i > 0$; the general case follows by part 5 of @thm:mixv-area-measure. Then $U(Q_a + Q_b) = \{\pm e_1, \pm e_2, \pm e_3\}$. The faces $F(Q_a, \pm e_1)$ and $F(Q_b, \pm e_1)$ are translates of the rectangles $[0, a_2] \times [0, a_3]$ and $[0, b_2] \times [0, b_3]$, and @prop:mixv-boxes with $n = 2$ gives their mixed area $c_1 = \frac12 (a_2 b_3 + a_3 b_2)$. So @eq:mixv-polytope-measure gives
$$ S(Q_a, Q_b, \cdot) = \sum_{i=1}^3 c_i (\delta_{e_i} + \delta_{-e_i}) , \quad c_2 = \tfrac12 (a_1 b_3 + a_3 b_1) , \ c_3 = \tfrac12 (a_1 b_2 + a_2 b_1) . $$
For a third box $Q_d$ we have $h_{Q_d}(e_i) + h_{Q_d}(-e_i) = d_i$, so $3V(Q_a, Q_b, Q_d) = \sum_i c_i d_i$. This is half the permanent of the matrix with the rows $a, b, d$, so $V = \operatorname{per}/3!$.
:::

::: solution exr:mixv-product
Let $f(x) = d(x, K)$. Then $\{f \le t\} = K + tB$, and $e^{-\pi f(x)^2} = \int_0^\infty 1[f(x) \le t] \, 2\pi t e^{-\pi t^2} \, dt$. By @thm:fub-tonelli and Steiner's formula,
$$ \int_{\mathbb{R}^n} e^{-\pi f^2} \, dx = \int_0^\infty 2\pi t e^{-\pi t^2} \operatorname{vol}(K + tB) \, dt = \sum_{j=0}^n \kappa_j V_{n-j}(K) \int_0^\infty 2\pi t^{j+1} e^{-\pi t^2} \, dt . $$
We show that the last integral is $1/\kappa_j$. For $j = 0$ it is $1$. For $j \ge 1$, integration by parts gives $j \int_0^\infty t^{j-1} e^{-\pi t^2} dt$. By Tonelli, $\int_{\mathbb{R}^j} e^{-\pi |y|^2} dy$ is the $j$-th power of $\int_{\mathbb{R}} e^{-\pi s^2} ds = 1$, and by @thm:cvar-polar it is $j \kappa_j \int_0^\infty r^{j-1} e^{-\pi r^2} dr$. So the integral is $1/\kappa_j$, and the first claim follows.

For $K \subseteq \mathbb{R}^n$ and $L \subseteq \mathbb{R}^m$ the nearest point of $K \times L$ to $(x, y)$ is the pair of nearest points, so $d((x, y), K \times L)^2 = d(x, K)^2 + d(y, L)^2$. By Tonelli the integral for $K \times L$ is the product of the integrals for $K$ and for $L$:
$$ \sum_k V_k(K \times L) = \Big( \sum_i V_i(K) \Big) \Big( \sum_j V_j(L) \Big) . $$
Replace $K$ and $L$ by $\lambda K$ and $\lambda L$. Since $V_j(\lambda K) = \lambda^j V_j(K)$, both sides are polynomials in $\lambda > 0$. Compare the coefficients of $\lambda^k$.
:::

::: solution exr:mixv-two-equations
If $x = 0$ or $y = 0$, then $x^2 y - 4 = -4$. So all zeros lie in the torus, and $y = 4/x^2$. The second equation becomes $16/x^3 + 4/x - 4 = 0$, that is $x^3 - x^2 - 4 = (x - 2)(x^2 + x + 2) = 0$. The zeros are $(2, 1)$ and $\big( \frac{-1 \pm i\sqrt{7}}{2}, \frac{-3 \pm i\sqrt{7}}{2} \big)$, since $y = 4/x^2 = -4/(x + 2)$ there.

The Newton polygons are $P_1 = [0, (2, 1)]$ and the triangle $P_2 = \operatorname{conv}\{0, (1, 1), (1, 2)\}$. The edges of $P_2$ have the outer normals $(1, -1)/\sqrt{2}$, $(1, 0)$ and $(-2, 1)/\sqrt{5}$, the lengths $\sqrt{2}$, $1$ and $\sqrt{5}$, and $h_{P_1}$ takes the values $1/\sqrt{2}$, $2$ and $0$ there. By @eq:mixv-facet-formula, $2V(P_1, P_2) = 1 + 2 + 0 = 3$. So the bound is $3$, it is exact, and each zero has the multiplicity $1$. The product of the degrees is $3 \cdot 3 = 9$.
:::

::: solution exr:mixv-curvatures
The map $H_K(u)$ is symmetric, so it has real eigenvalues $r_1, r_2 \ge 0$. By part 3 of @thm:mixv-smooth, $S(K, K, \cdot)$ has the density $\det H_K = r_1 r_2$, and $S(K, B, \cdot)$ has the density $D(H_K, I) = \frac12 \operatorname{tr} H_K = \frac12 (r_1 + r_2)$, by the answer to Question 3 of @chk:mixv-smooth and $H_B = I$. Steiner's formula is $\operatorname{vol}(K + tB) = W_0 + 3W_1 t + 3W_2 t^2 + W_3 t^3$. With $h_B = 1$ on the sphere, @eq:mixv-area-measure gives $3W_1 = 3V(K, K, B) = \int r_1 r_2 \, d\sigma$ and $3W_2 = 3V(K, B, B) = \frac12 \int (r_1 + r_2) \, d\sigma$, and $W_3 = \kappa_3$. For the ball $rB$ we get $\frac{4\pi}{3} r^3 + 4\pi r^2 t + 4\pi r t^2 + \frac{4\pi}{3} t^3 = \kappa_3 (r + t)^3$.
:::

::: solution exr:mixv-binomials
The proof is complete here. The general theorem is [@mondal2021, Theorem VII.5].

*Solutions and cosets.* Each nonzero complex number is $e^{2\pi i w}$ for some $w \in \mathbb{C}$. Write $c_i = e^{2\pi i \gamma_i}$ and $x_j = e^{2\pi i z_j}$. Then $x^{a_i} = e^{2\pi i \langle a_i, z \rangle}$, so $x$ is a solution if and only if $Az \in \gamma + \mathbb{Z}^n$, that is $z = A^{-1}(\gamma + m)$ with $m \in \mathbb{Z}^n$. Two vectors $z, z'$ give the same $x$ if and only if $z - z' \in \mathbb{Z}^n$. For $z = A^{-1}(\gamma + m)$ and $z' = A^{-1}(\gamma + m')$ this means $m - m' \in \Lambda = A\mathbb{Z}^n$. So the number of solutions is the index $N = [\mathbb{Z}^n : \Lambda]$.

*The index.* Let $d = |\det A|$. The matrix $dA^{-1} = \pm \operatorname{adj} A$ has integer entries, so $d\mathbb{Z}^n \subseteq \Lambda$. A fundamental domain of a lattice $\Gamma$ is a Borel set $F$ whose translates $F + \lambda$, $\lambda \in \Gamma$, are disjoint and cover $\mathbb{R}^n$. Two fundamental domains $F, F'$ have the same volume:
$$ \operatorname{vol}(F) = \sum_{\lambda \in \Gamma} \operatorname{vol}(F \cap (F' + \lambda)) = \sum_{\lambda \in \Gamma} \operatorname{vol}((F - \lambda) \cap F') = \operatorname{vol}(F') . $$
The set $A[0, 1)^n$ is a fundamental domain of $\Lambda$, of volume $d$ (@thm:cvar-linear). If $R$ is a set of representatives of $\Lambda / d\mathbb{Z}^n$, then $\bigcup_{r \in R} (A[0, 1)^n + r)$ is a fundamental domain of $d\mathbb{Z}^n$. So is $[0, d)^n$, so $|R| \cdot d = d^n$. In the same way $[\mathbb{Z}^n : d\mathbb{Z}^n] = d^n$, with $[0, 1)^n$. Then $d^n = N \cdot d^{n-1}$, and $N = d$.

*Bernstein's bound.* The Newton polytope of $x^{a_i} - c_i$ is $[0, a_i]$, and $n! \, V([0, a_1], \dots, [0, a_n]) = |\det A|$ by @exr:mixv-segments. So the bound of @thm:mixv-bernstein is exact for every $c$.
:::

::: answer chk:mixv-opening

1. For $n = 1$, $\operatorname{vol}(Q + tB) = 1 + 2t$, since $\kappa_0 = 1$ and $\kappa_1 = 2$. The interval $[-t, 1 + t]$ has the length $1 + 2t$.
2. The square gives $1$, the four rectangles $1 \times \frac12$ give $2$, and the four quarter discs of radius $\frac12$ give $\frac{\pi}{4}$. The sum $3 + \frac{\pi}{4}$ is $1 + 4t + \pi t^2$ at $t = \frac12$.
3. These points lie in finitely many hyperplanes, which are null sets. So they do not change the volume.
:::

::: answer chk:mixv-cones

1. For $[0, 1]^2$: $h = 1$ at $e_1, e_2$ and $h = 0$ at $-e_1, -e_2$, so the sum is $2 = 2 \operatorname{vol}$. For $[-\frac12, \frac12]^2$: $4 \cdot \frac12 = 2$.
2. The facets with the normals $-e_1, -e_2, -e_3$ have the area $\frac12$, and the facet with the normal $(1, 1, 1)/\sqrt{3}$ has the area $\frac{\sqrt{3}}{2}$. The sum is $-\frac12 (1, 1, 1) + \frac12 (1, 1, 1) = 0$.
3. A facet parallel to $w$ projects to a set of $(n-1)$-volume $0$ by Step 1. It belongs to neither $U_+$ nor $U_-$, and it adds $0$ to the claim.
:::

::: answer chk:mixv-polynomial

1. $V(R, R) = V(S, S) = 4$ and $V(R, S) = \frac{17}{2}$. The area of $2R + 3S$ is $4 \cdot 4 + 17 \cdot 6 + 4 \cdot 9 = 154 = 14 \cdot 11$.
2. $2V(L_1, L_2) = \operatorname{vol}(L_1 + L_2) - \operatorname{vol}(L_1) - \operatorname{vol}(L_2)$, and $6V(L_1, L_2, L_3) = \operatorname{vol}(L_1 + L_2 + L_3) - \operatorname{vol}(L_1 + L_2) - \operatorname{vol}(L_1 + L_3) - \operatorname{vol}(L_2 + L_3) + \operatorname{vol}(L_1) + \operatorname{vol}(L_2) + \operatorname{vol}(L_3)$.
3. With $\lambda_i = 0$ the faces of $P_i$ drop out of the sum, and the facet normals can change. For $[0, 1]^2 + \lambda T$ the normal $(1, 2)/\sqrt{5}$ is a facet normal for $\lambda > 0$ only.
:::

::: answer chk:mixv-rules

1. Only the edge with the normal $e_1$ has $h_S > 0$, so @eq:mixv-facet-formula gives $2V(Q, S) = 1$. The alternating sum is $\operatorname{vol}(Q + S) - 1 - 0 = 2 - 1 = 1$.
2. $V([0, e_1], [0, e_1 + e_2]) = \frac12$ by @exr:mixv-segments, and $V([0, e_1], [0, 2e_1]) = 0$, since the sum is a segment.
3. With $0 \in K_n$ we have $h_{K_n} \ge 0$, so each term of @eq:mixv-facet-formula is $\ge 0$. Without it some terms can be negative, and the sign of the sum is not clear.
:::

::: answer chk:mixv-examples

1. $\operatorname{per} = 1 \cdot 1 + 2 \cdot 3 = 7$, so $V = \frac72$. Also $B_1 + B_2 = [0, 4] \times [0, 3]$, and $12 - 2 - 3 = 7 = 2V$.
2. $|\det| = 1, 2, 1$ for the three pairs, so the area is $4$.
3. The Newton polygon is $\operatorname{conv}\{0, (1, 0), (1, 1)\}$. Only its edge with the normal $e_1$ has $h_{P_1} > 0$, so the bound is $2V = 1$. From $xy = 6$ we get $x = 1$, and the only zero is $(1, 6)$.
:::

::: answer chk:mixv-area

1. $S_Q = \delta_{e_1} + \delta_{-e_1} + \delta_{e_2} + \delta_{-e_2}$. The mass $4$ is $2V(Q, B)$, the perimeter, and $\int u \, dS_Q = 0$.
2. $2V(T, [0, e_2]) = 2 \cdot 0 + 1 \cdot 0 + \sqrt{5} \cdot \frac{2}{\sqrt{5}} = 2$. Also $\operatorname{area}(T + [0, e_2]) = 1 + 2 = 3$, and $3 - 1 - 0 = 2$.
3. $S_K = \delta_{e_2} + \delta_{-e_2}$ by @prop:mixv-flat. So $2V(K, L) = h_L(e_2) + h_L(-e_2)$, the width of $L$ in the direction $e_2$.
:::

::: answer chk:mixv-steiner

1. $ab + 2(a + b) t + \pi t^2$, so $W_1 = a + b$ and $V_1 = 2W_1/\kappa_1 = a + b$.
2. $V_0 = 1$, $V_1 = 2$, $V_2 = 1$, $V_3 = 0$.
3. $\kappa_3 (r + t)^3$ has the coefficients $4\pi r^2$ of $t$ and $4\pi r$ of $t^2$. These are $\kappa_1 V_2$ and $\kappa_2 V_1$, so $V_2 = 2\pi r^2$ and $V_1 = 4r$.
:::

::: answer chk:mixv-projections

1. $S$ has the masses $bc, ac, ab$ at $\pm e_1, \pm e_2, \pm e_3$, so the shadow is $bc |u_1| + ac |u_2| + ab |u_3|$. The mean of $|u_i|$ is $2\kappa_2/(4\pi) = \frac12$, so the mean shadow is $\frac12 (ab + bc + ca)$.
2. $M_1(Q)$ is the mean width $w(Q) = \frac32$, and $c_{3,1} = 3\kappa_3/(\kappa_1 \kappa_2) = 2$. So $V_1(Q) = 3$, which is the coefficient $3\pi$ of $t^2$ in @ex:mixv-cube divided by $\kappa_2$.
3. $S(D) = 2\pi$ by @prop:mixv-flat, so the mean shadow is $\frac{\pi}{4\pi} \cdot 2\pi = \frac{\pi}{2}$.
:::

::: answer chk:mixv-smooth

1. $2D = \det \operatorname{diag}(4, 7) - 2 - 15 = 11$, so $D = \frac{11}{2} = \frac12 (1 \cdot 5 + 2 \cdot 3)$.
2. $h_K(u) = r|u| + \langle c, u \rangle$, so $g = r + c_1 \cos\theta + c_2 \sin\theta$ and $g + g'' = r$. Then $\frac12 \int_0^{2\pi} g \, r \, d\theta = \pi r^2$.
3. $\det(\lambda A + \mu I) = \lambda^2 \det A + \lambda\mu \operatorname{tr} A + \mu^2$, so $2D(A, I) = \operatorname{tr} A$.
:::
