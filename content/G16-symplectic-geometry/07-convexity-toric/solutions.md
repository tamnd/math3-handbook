---
title: Solutions
---

## Check yourself

::: answer chk:delz-opening
1. If $a_{33} = 0$, then $a_{11} + a_{22} = 4$. This is the side from $(3, 1)$ to $(1, 3)$. If $a_{33} = 3$, then $a_{11} + a_{22} = 1$. This is the side from $(1, 0)$ to $(0, 1)$.
2. The first two entries of the permutations are $(1, 1)$, $(1, 0)$ and $(0, 1)$. They are the corners of the triangle.
3. By @thm:momt-torus-dimension the torus has at most half the dimension of the manifold. This is $3$ for $\mathcal{O}_\lambda$.
:::

::: answer chk:delz-normal-form
1. $C_0$ is the whole line, since both signs occur. The fiber is $\{\lvert z_1\rvert = \lvert z_2\rvert\}$. It is a cone over a torus with the vertex $0$, so it is connected.
2. The element $t$ fixes $(1, 0)$ exactly if $2t$ is an integer. So $H = \{0, \frac12\}$, $H_0$ is trivial, $K = T$ and $\Gamma = H$. The space $\mathbb{C}^{n - r}$ is the second coordinate, and $\frac12$ acts on it by $e^{-\pi i} = -1$.
3. Property 2 fails. In a small ball the fiber over $c \ne 0$ is a hyperbola with two branches. The first property holds with the cone $\mathbb{R}$.
:::

::: answer chk:delz-local-global
1. It is used in @lem:delz-components, where fibers have finitely many components and $Y$ is compact. It is used again in @lem:delz-length-metric, where the points $m_i$ have a limit. In the ring, two points on opposite sides of the hole have no shortest path between them, so the points $m_i$ have no limit in the space.
2. The condition on the fibers fails at the two saddle points. Near them a fiber has two branches. At the maximum and the minimum the cones are half-lines.
3. No. The image would be open in $\mathbb{R}^k$ and compact, and it is nonempty. For $k \ge 1$ there is no such set.
:::

::: answer chk:delz-convexity
1. The image is an interval with two different ends. By part 2 it is the hull of the values at the fixed points, so both ends are such values.
2. The image is the triangle, and the fixed points are $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ over the three corners.
3. The inclusion $P \subseteq \Delta$ uses it. The other inclusion uses the local cones of part 3.
:::

::: answer chk:delz-schur-horn
1. Yes. It is the midpoint of $(3, 1, 0)$ and $(1, 3, 0)$.
2. The diagonals are the points $(s, 1 - s)$ with $0 \le s \le 1$. A matrix with the diagonal $(\frac12, \frac12)$ has the determinant $0$, so $\lvert a_{12}\rvert = \frac12$. These matrices form a circle.
3. The set $\mathcal{O}_\lambda$ is a compact connected symplectic manifold for each $\lambda$, and the convexity theorem has no condition on its dimension or on the action.
:::

::: answer chk:delz-construction
1. Yes. Its normals are $(1, 0)$, $(0, 1)$, $(-1, -1)$, as for the small triangle. $M_\Delta$ is $\mathbb{C}P^2$ with line area $3$.
2. The condition is $t_1 = t_3$ and $t_2 = 2t_3$, so $N$ consists of the elements $(t, 2t, t)$. Over the corner $(0, 1)$ we have $s = (0, 1, 0)$, so the point $z = (0, 1/\sqrt\pi, 0)$ lies in $Z$. The element with $t = \frac12$ fixes it.
3. The normals are $(1, 0)$, $(0, 1)$, $(-1, 0)$, $(0, -1)$. So $N = \{(t, t', t, t')\}$, a torus of dimension $2$.
:::

::: answer chk:delz-uniqueness
1. $A_f$ is the action of the element $(\frac12, 0)$ of $T^2$. For linear $f$ the map $A_f$ is the identity exactly if the coefficients of $f$ are integers.
2. It is used for part 2 of @lem:delz-local-automorphisms. There the map to the torus is lifted to $\mathbb{R}^n$, and $f$ is an integral along segments.
3. Let $\theta(a) = \frac{1}{\lvert a\rvert^2}(-a_2, a_1)$. This is locally the gradient of the polar angle, so $(q, a) \mapsto (q + \theta(a), a)$ is symplectic. If it were $A_f$, then $\nabla f - \theta$ would be constant. But the integral of $\theta$ along a circle around the hole is $2\pi$, and the integrals of a gradient and of a constant are $0$.
:::

::: answer chk:delz-reading
1. The volume is $2$, and there are four vertices, so $\chi = 4$. By @exr:delz-second-betti $b_2 = 4 - 2 = 2$.
2. The area is $3 - 1 = 2$, and the self-intersection is $1 - 1 = 0$.
3. It would be a toric manifold with $b_1 = 4$, against @prop:delz-euler.
:::

## Exercises

::: solution exr:delz-two-spheres
The image is the rectangle $[0, 1] \times [0, 2]$. The weights are the primitive edge vectors. They are $(1, 0), (0, 1)$ at $(0, 0)$, and $(-1, 0), (0, 1)$ at $(1, 0)$. At $(1, 2)$ they are $(-1, 0), (0, -1)$, and at $(0, 2)$ they are $(1, 0), (0, -1)$.
:::

::: solution exr:delz-four-triangles
We go around counterclockwise and take the determinants of consecutive primitive edge vectors.

1. The vectors are $(1, 0)$, $(0, 1)$, $(-1, -1)$, with the determinants $1, 1, 1$. This is a Delzant polygon.
2. The vectors are $(1, 0)$, $(-3, 2)$, $(0, -1)$. The determinant at $(3, 0)$ is $2$, so it is not.
3. The vectors are $(2, 1)$, $(-1, 1)$, $(-1, -2)$. The first determinant is $3$, so it is not.
4. The vectors are $(1, 2)$, $(-1, -1)$, $(0, -1)$. The determinants are $-1 + 2 = 1$, $1$ and $1$. This is a Delzant polygon.
:::

::: solution exr:delz-real-two
Such a matrix is the orthogonal projection onto a line. For the line spanned by $(\cos s, \sin s)$ it is
$$ \begin{pmatrix} \cos^2 s & \cos s\sin s \\ \cos s\sin s & \sin^2 s \end{pmatrix} . $$
The diagonals are the points of the segment from $(1, 0)$ to $(0, 1)$. The off-diagonal entry satisfies $a_{12}^2 = a_{11}a_{22}$. So there is one matrix over each end, and there are two over each inner point. In the Hermitian case there is a circle over each inner point, which is connected.
:::

::: solution exr:delz-cut-volume
Take the triangle $(0, 0)$, $(3, 0)$, $(0, 3)$, and cut $(0, 0)$ by $1$ and $(3, 0)$ by $\frac32$. This is allowed, because after the first cut the edges at $(3, 0)$ have the lengths $2$ and $3$. The volume is $\frac92 - \frac12 - \frac98 = \frac{23}{8}$. The lower edge keeps the length $3 - 1 - \frac32 = \frac12$. The left edge has $2$, the third old edge has $\frac32$, and the new edges have $1$ and $\frac32$.
:::

::: solution exr:delz-cp3
By @ex:momt-cpn-simplex, scaled to line area $1$, the image is the simplex $a_1, a_2, a_3 \ge 0$, $a_1 + a_2 + a_3 \le 1$. The normals are $e_1, e_2, e_3$ and $(-1, -1, -1)$. Any three of them have the determinant $\pm 1$. The volume is $\frac16$, and $\chi = 4$. The six edges have the directions $e_i$ and $e_i - e_j$, which are primitive. Each has the lattice length $1$, so each sphere has the area $1$.
:::

::: solution exr:delz-schur
Suppose that $x$ is not in the hull. As in the proof of @thm:delz-convexity there is a vector $\xi$ with $\langle x, \xi\rangle > \langle\lambda_\sigma, \xi\rangle$ for all $\sigma$. Permute the rows of $P$ and the entries of $\lambda$, with the columns of $P$, such that $\xi_1 \ge \dots \ge \xi_n$ and $\lambda_1 \ge \dots \ge \lambda_n$. For each $k$
$$ X_k := x_1 + \dots + x_k = \sum_{j = 1}^n q_j\lambda_j , \qquad q_j = \sum_{i \le k} p_{ij} \in [0, 1] , \quad \sum_j q_j = k . $$
Such a sum is at most $\Lambda_k := \lambda_1 + \dots + \lambda_k$, because $\Lambda_k - X_k = \sum_{j \le k} (1 - q_j)(\lambda_j - \lambda_k) + \sum_{j > k} q_j(\lambda_k - \lambda_j) \ge 0$. Also $X_n = \Lambda_n$. Now
$$ \langle x, \xi\rangle = \sum_{k < n} (\xi_k - \xi_{k + 1})X_k + \xi_nX_n \le \sum_{k < n} (\xi_k - \xi_{k + 1})\Lambda_k + \xi_n\Lambda_n = \langle\lambda, \xi\rangle , $$
a contradiction.
:::

::: solution exr:delz-largest-eigenvalue
Each vector $\lambda_\sigma$ has entries $\le \lambda_1$, and so does each point of the convex hull. Now let $a_{11} = \lambda_1$. Then $A$ is a maximum of the component $\pi a_{11}$ of the moment map on $\mathcal{O}_\lambda$. So its differential is $0$ at $A$, and by @eq:momt-moment-map the field of $e_1 \in \mathfrak{t}$ is $0$ at $A$. Hence the circle of the matrices $\operatorname{diag}(e^{-2\pi it}, 1, \dots, 1)$ fixes $A$. It multiplies $a_{1j}$ by $e^{-2\pi it}$ for $j \ne 1$, so $a_{1j} = 0$.
:::

::: solution exr:delz-subcircle
The moment map is $m_1\mu_1 + m_2\mu_2$. Its image is the image of the triangle under $(a_1, a_2) \mapsto m_1a_1 + m_2a_2$. This is the interval from the least to the largest of the numbers $0$, $cm_1$, $cm_2$. The circle acts by $[z_1 : z_2 : z_3] \mapsto [e^{-2\pi im_1t}z_1 : e^{-2\pi im_2t}z_2 : z_3]$. A point is fixed exactly if the exponents $m_1$, $m_2$, $0$ of its nonzero coordinates agree. So there are exactly three fixed points if $0$, $m_1$, $m_2$ are different. If two of them agree, a line consists of fixed points.
:::

::: solution exr:delz-three-fixed-points
The manifold is toric, and its image is a Delzant polygon. It has inner points, so it has at least three vertices. Each point over a vertex is fixed. If there are exactly three fixed points, the polygon is a triangle. By @exr:delz-triangles a change of the basis of $\mathbb{Z}^2$, that is an automorphism of the torus, and a translation give the triangle $(0, 0)$, $(c, 0)$, $(0, c)$. By @thm:delz-uniqueness the manifold is $\mathbb{C}P^2$ with line area $c$.
:::

::: solution exr:delz-second-betti
A symplectic manifold is oriented. By @prop:drc-poincare-duality $b_4 = b_0 = 1$ and $b_3 = b_1$, and $b_1 = 0$ by @prop:delz-euler. A polygon with $d$ sides has $d$ vertices. So $d = \chi(M) = 2 + b_2$.
:::

::: solution exr:delz-triangles
Let $\nu_1, \nu_2, \nu_3$ be the normals in counterclockwise order. The determinants $\det(\nu_1, \nu_2)$, $\det(\nu_2, \nu_3)$ and $\det(\nu_3, \nu_1)$ are $1$. A matrix $g \in GL_2(\mathbb{Z})$ on the plane changes the normals by the inverse transposed matrix. So we can assume $\nu_1 = (1, 0)$ and $\nu_2 = (0, 1)$. For $\nu_3 = (p, q)$ the determinants are $-p = 1$ and $-q = 1$. Hence the triangle is $a_1 \ge c_1$, $a_2 \ge c_2$, $a_1 + a_2 \le c_3$. A translation makes $c_1 = c_2 = 0$, and $c = c_3 - c_1 - c_2$ is positive.
:::

::: solution exr:delz-circle-valued
The field is $\xi_M = 2\partial_q$, and $\omega(\xi_M, \cdot) = 2\,dp$. So $f(q, p) = 2p$ modulo $1$ has the property. The fiber over $c$ consists of the circles $p = \frac c2$ and $p = \frac{c + 1}2$. The action has no moment map with values in $\mathbb{R}$, because $2\,dp$ is not exact on the torus.
:::

::: solution exr:delz-first-step
We write $b_j = -e_j$, so $\nu_{j - 1} + \nu_{j + 1} = b_j\nu_j$. Neighbors have the determinant $1$.

1. In the first case take coordinates with $\nu_p = (1, 0)$ and $\nu_q = (0, 1)$, and let $h(x, y) = x + y$. In the second case let $\nu_p = (1, 0)$, let the normals between lie in $y > 0$, and let $h(x, y) = y$. In both cases $h$ is a positive integer on the normals between and is $\ge 0$ at $\nu_p$ and $\nu_q$. In the first case the normals between have coordinates $\ge 1$, so $h \ge 2$ there, and $h = 1$ at the ends. Let $\nu_j$ be the first normal between with the largest $h$. Then $h(\nu_{j - 1}) < h(\nu_j)$ and $h(\nu_{j + 1}) \le h(\nu_j)$. In the second case at least one neighbor of $\nu_j$ is between, so in both cases $h(\nu_{j - 1}) + h(\nu_{j + 1}) > 0$. Therefore $0 < b_jh(\nu_j) < 2h(\nu_j)$, and $b_j = 1$.
2. Let $\nu_i$ be a normal of the largest Euclidean length. Then $\lvert b_i\rvert\lvert\nu_i\rvert \le \lvert\nu_{i - 1}\rvert + \lvert\nu_{i + 1}\rvert \le 2\lvert\nu_i\rvert$. Equality needs that both neighbors are parallel to $\nu_i$, which is false. So $b_i \in \{1, 0, -1\}$. For $b_i = 1$ we are done. The other $d - 3 \ge 2$ normals lie between $\nu_{i + 1}$ and $\nu_{i - 1}$. If $b_i = 0$, then $\nu_{i - 1} = -\nu_{i + 1}$, and the second case of part 1 applies. If $b_i = -1$, then $\nu_{i - 1} = -\nu_i - \nu_{i + 1}$. So $\det(\nu_{i + 1}, \nu_{i - 1}) = \det(\nu_i, \nu_{i + 1}) = 1$, and the first case applies.
3. Let $e_j = -1$, so $\nu_j = \nu_{j - 1} + \nu_{j + 1}$ and $\det(\nu_{j - 1}, \nu_{j + 1}) = 1$. Let $\ell$ be the lattice length of the side number $j$, with the ends $P$ and $Q$. At $P$ we have $s_{j - 1} = 0$ and $s_{j + 1} = \ell$, and at $Q$ the values are exchanged. So $s_j = s_{j - 1} + s_{j + 1} - \ell$. Let $v$ be the point with $s_{j - 1}(v) = s_{j + 1}(v) = 0$. Another normal $\nu_i$ is not in the sector between $\nu_{j - 1}$ and $\nu_{j + 1}$, so $\nu_i = \alpha\nu_{j - 1} + \beta\nu_{j + 1}$ with $\alpha < 0$ or $\beta < 0$. Now $s_i(v) = s_i(P) - \beta\ell = s_i(Q) - \alpha\ell$. Both $s_i(P)$ and $s_i(Q)$ are $\ge 0$, so $s_i(v) > 0$.

    Leave out the inequality number $j$. This adds the points with $s_{j - 1}, s_{j + 1} \ge 0$ and $s_{j - 1} + s_{j + 1} < \ell$ for which the other $s_i$ are $\ge 0$. They lie in the triangle $v, P, Q$, and all points of this triangle satisfy the other inequalities. So the new set $\Delta'$ is $\Delta$ together with this triangle. It is compact and has $d - 1$ sides. At the new vertex $v$ the normals $\nu_{j - 1}, \nu_{j + 1}$ are a basis, and the other vertices were vertices of $\Delta$. By @lem:delz-facets $\Delta'$ is a Delzant polygon. The edges of $\Delta'$ at $v$ are longer than $\ell$, and $\Delta$ is $\Delta'$ with the corner $v$ cut by $\ell$.
:::

::: solution exr:delz-twelve
*Three sides.* By @exr:delz-triangles we can take the normals $(1, 0)$, $(0, 1)$, $(-1, -1)$. Their sum is $0$, so $e_i = 1$ for each $i$, and the sum is $3 = 12 - 9$.

*Four sides.* We can take $\nu_1 = (1, 0)$ and $\nu_2 = (0, 1)$. The conditions $\det(\nu_2, \nu_3) = 1$ and $\det(\nu_4, \nu_1) = 1$ give $\nu_3 = (-1, p)$ and $\nu_4 = (q, -1)$. From $\det(\nu_3, \nu_4) = 1 - pq = 1$ we get $pq = 0$. Now $\nu_1 + \nu_3 = (0, p)$ gives $e_2 = -p$. The vector $\nu_2 + \nu_4 = (q, 0)$ gives $e_1 = -q$. If $q = 0$, then $e_3 = 0$. If $p = 0$, then $\nu_3 = (-1, 0)$ and $e_3 = q$. So $e_3 = q$ in both cases, and in the same way $e_4 = p$. The sum is $0$.

*More sides.* For $d \ge 5$ the polygon comes from one with $d - 1$ sides by cutting a corner (@exr:delz-first-step). The new side has $e = -1$. A neighbor $\nu$ of the new side had the neighbors $\nu'$ and $\nu''$ with $\nu' + \nu'' = -e\nu$. Now its neighbors are $\nu'$ and $\nu + \nu''$, so its number is $e - 1$. The other numbers stay the same. So the sum changes by $-3$, and induction gives the formula.
:::

::: solution exr:delz-real-schur-horn
Let $D$ be the set of the diagonals of the real symmetric matrices with the spectrum $\lambda$. Permutation matrices show that $D$ is closed under permutations of the coordinates.

*One step.* Let $y \in D$ be the diagonal of $A$, let $y_j \ge y_k$ and $0 \le \delta \le y_j - y_k$. We claim that $y - \delta(e_j - e_k) \in D$. Rotate in the plane of the coordinates $j$ and $k$ by an angle from $0$ to $\frac\pi2$. The entries $y_j$ and $y_k$ change continuously, their sum is constant, and at the end they are exchanged. All other diagonal entries stay the same. By the intermediate value theorem the entry number $j$ has the value $y_j - \delta$ for some angle.

*Many steps.* Let $x$ be in the hull. We can assume that $x$ and $\lambda$ are sorted from large to small. The sum of the first $k$ entries of each $\lambda_\sigma$ is at most $\lambda_1 + \dots + \lambda_k$. So the partial sums of $x$ satisfy $X_k \le \Lambda_k$, with equality for $k = n$. We start with $y = \lambda \in D$. Suppose that $y \in D$ is sorted with $X_k \le Y_k$, $X_n = Y_n$ and $y \ne x$. The first entry where $x$ and $y$ differ has $x_i < y_i$. Let $j$ be the largest index with $x_j < y_j$. As the sums agree, there is a $k > j$ with $x_k > y_k$, and we take the smallest. Between $j$ and $k$ the entries agree. Let $\delta = \min(y_j - x_j, x_k - y_k)$ and $y' = y - \delta(e_j - e_k)$. Then $y'_j \ge x_j \ge x_k \ge y'_k$. So $\delta \le y_j - y_k$ and $y' \in D$.

The vector $y'$ is sorted, because $y'_j \ge x_j$ and $y'_k \le x_k$, and the entries between are those of $x$. For $j \le i < k$ we have $Y_i - X_i = Y_{j - 1} - X_{j - 1} + y_j - x_j \ge \delta$, so $X_i \le Y'_i$. The other partial sums do not change. The vector $y'$ agrees with $x$ in at least one more place than $y$. After at most $n$ steps we reach $x$, so $x \in D$.
:::

::: solution exr:delz-corner-balls
1. The ball of size $c$ lies in the domain of the chart exactly if $c$ is at most the lattice length of each edge at the corner. For a larger $c$ the ball contains a point that belongs to the other end of an edge. For a smaller or equal $c$ use the proof of @prop:delz-corner. The edges have the lengths $b$, $a$, $b$, $a + kb$. So the largest size is $\min(a, b)$ at the two right corners, and $\min(b, a + kb)$ at the two left corners. For $k \ge 1$ the last number is $b$.
2. The area of $\Delta_{1, 1, 1}$ is $\frac32$. A corner ball of size $c$ lies over a triangle of area $\frac{c^2}2$. Two corner balls at one corner are not disjoint. Let $c_1, c_2$ be the sizes at the ends of the lower side, and $c_3, c_4$ at the ends of the upper side, with $0$ if there is no ball. Each of these sides has the lattice length $1$, and the balls cover pieces of the lengths $c_1$ and $c_2$ on it. So $c_1 + c_2 \le 1$ and $c_3 + c_4 \le 1$. Then $\frac12(c_1^2 + c_2^2 + c_3^2 + c_4^2) \le \frac12 + \frac12 = 1$, which is $\frac23$ of $\frac32$. For the value take balls of size $1$ at $(0, 0)$ and $(0, 2)$. The first lies over points with $x + y < 1$, so $y < 1$. The second lies over the points $(0, 2) + s(1, -1) + r(0, -1)$ with $s + r < 1$, so $y > 1$.
:::

::: solution exr:delz-level-set
The numbers are $s_1 = y$, $s_2 = 1 - x$, $s_3 = 1 + 2(1 - x) - y$ and $s_4 = x$. The normals satisfy $\nu_2 + \nu_4 = 0$ and $\nu_1 + \nu_3 + 2\nu_4 = 0$. So $Z$ is given by
$$ \pi(\lvert z_2\rvert^2 + \lvert z_4\rvert^2) = 1 , \qquad \pi(\lvert z_1\rvert^2 + \lvert z_3\rvert^2 + 2\lvert z_4\rvert^2) = 3 . $$
The test `TestLevel` in `examples/G16/toric` checks them on $1000$ points. For the volume take the chart at $(0, 0)$, with $x = \pi\lvert z_1\rvert^2$ and $y = \pi\lvert z_2\rvert^2$. The test `TestVolume` takes $10^6$ random points of a box in $\mathbb{C}^2$ and counts those with $x < 1$ and $y < 1 + 2(1 - x)$. It prints $2.001$. The exact volume is $ab + \frac12kb^2 = 2$.
:::

::: solution exr:delz-lean
The rows have the sum $1$ because $UU^* = 1$, and the columns because $U^*U = 1$. The last statement is the formula for the product.

```lean
open Matrix in
example {n : ℕ} (U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ unitaryGroup (Fin n) ℂ) (l : Fin n → ℝ) :
    (of fun i j => Complex.normSq (U i j)) ∈ doublyStochastic ℝ (Fin n) ∧
    ∀ i, (U * diagonal (fun j => (l j : ℂ)) * Uᴴ) i i =
      ((∑ j, Complex.normSq (U i j) * l j : ℝ) : ℂ) := by
  have h1 : U * Uᴴ = 1 := mem_unitaryGroup_iff.mp hU
  have h2 : Uᴴ * U = 1 := mem_unitaryGroup_iff'.mp hU
  refine ⟨mem_doublyStochastic_iff_sum.mpr ⟨fun i j => ?_, fun i => ?_, fun j => ?_⟩, fun i => ?_⟩
  · exact Complex.normSq_nonneg _
  · have h := congrFun (congrFun h1 i) i
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq, Complex.star_def,
      Complex.mul_conj] at h
    simp only [of_apply]
    exact_mod_cast h
  · have h := congrFun (congrFun h2 j) j
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq, Complex.star_def,
      ← Complex.normSq_eq_conj_mul_self] at h
    simp only [of_apply]
    exact_mod_cast h
  · rw [Matrix.mul_apply]
    push_cast
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Matrix.mul_diagonal, Matrix.conjTranspose_apply, Complex.star_def, ← Complex.mul_conj]
    ring
```
:::
