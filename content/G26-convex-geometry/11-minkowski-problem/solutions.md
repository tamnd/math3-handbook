---
title: Solutions
---

::: solution exr:mnkp-three-bodies
*The box.* It has six facets. The two with the normals $\pm e_1$ have the area $bc$, and so on. So
$$ S_K = bc(\delta_{e_1} + \delta_{-e_1}) + ca(\delta_{e_2} + \delta_{-e_2}) + ab(\delta_{e_3} + \delta_{-e_3}) . $$
The atoms come in pairs of equal mass at $\pm e_i$, so the centroid is $0$.

*The cylinder.* Let $Z$ be the cylinder, let $u(\theta) = (\cos\theta, \sin\theta, 0)$, and let $\lambda$ be the length measure on the great circle $S^2 \cap e_3^\perp$. For $m \ge 3$ let $P_m$ be the prism of height $t$ over the regular $m$-gon with the corners $r u(2\pi k/m)$. Its top and bottom have the area $\frac{m}{2} r^2 \sin(2\pi/m)$ and the normals $\pm e_3$. Its $m$ side facets are rectangles of the area $2 r t \sin(\pi/m)$ with the normals $u(\theta_k)$, $\theta_k = (2k + 1)\pi/m$. So for $f \in C(S^2)$,
$$ \int f \, dS_{P_m} = \frac{m r^2 \sin(2\pi/m)}{2} \big( f(e_3) + f(-e_3) \big) + \frac{r t \sin(\pi/m)}{\pi/m} \sum_{k=0}^{m-1} f(u(\theta_k)) \, \frac{2\pi}{m} . $$
The first factor tends to $\pi r^2$, the second factor tends to $rt$, and the sum is a Riemann sum of $\int_0^{2\pi} f(u(\theta)) \, d\theta$. The prism satisfies $P_m \subseteq Z$, and each point of $Z$ lies within $r(1 - \cos(\pi/m))$ of $P_m$. So $P_m \to Z$, and $S_{P_m} \to S_Z$ weakly by part 5 of @thm:mixv-area-measure. The map $\theta \mapsto u(\theta)$ runs once around the great circle with speed $1$, so $\int f \, d\lambda = \int_0^{2\pi} f(u(\theta)) \, d\theta$. So the right side tends to $\int f \, d\mu$ for the measure $\mu = \pi r^2 (\delta_{e_3} + \delta_{-e_3}) + r t \, \lambda$, and $\int f \, dS_Z = \int f \, d\mu$ for all $f \in C(S^2)$. A finite Borel measure on $S^2$ is fixed by these integrals (@thm:rmk-riesz, @thm:rmk-regular). So
$$ S_Z = \pi r^2 (\delta_{e_3} + \delta_{-e_3}) + r t \, \lambda . $$
The mass is $2\pi r^2 + 2\pi r t$, the area of the boundary. The centroid is $0$, since $\int_0^{2\pi} u(\theta) \, d\theta = 0$.

*The half ball.* Let $H = B \cap \{x_3 \ge 0\}$ and $\mu = \sigma|_{\{u_3 > 0\}} + \pi \delta_{-e_3}$. We show $S_H = \mu$ in three steps.

*Step 1: the support.* Let $F = \{u \in S^2 : u_3 \ge 0\} \cup \{-e_3\}$, a closed set. For $k \ge 1$ let $W_k$ be a finite set in $\{u_3 \ge 0\} \cap S^2$ such that each point of this half sphere lies within $1/k$ of $W_k$. Let $P_k = \{x : x_3 \ge 0, \; \langle x, w \rangle \le 1 \text{ for } w \in W_k\}$. Then $H \subseteq P_k$. Let $x \in P_k$ with $|x| > 1$. Then $x/|x|$ is in the half sphere, and some $w \in W_k$ has $|w - x/|x|| \le 1/k$, so $\langle x/|x|, w \rangle \ge 1 - 1/(2k^2)$. Since $\langle x, w \rangle \le 1$, $|x| \le (1 - 1/(2k^2))^{-1} = R_k$. So $H \subseteq P_k \subseteq R_k H$, and $P_k \to H$. By part 2 of @thm:pltp-facets the facet normals of $P_k$ lie in $W_k \cup \{-e_3\} \subseteq F$. Let $f \ge 0$ be continuous and zero on $F$. Then $\int f \, dS_{P_k} = 0$, and the weak limit gives $\int f \, dS_H = 0$. The functions $\min(1, j \operatorname{dist}(u, F))$ increase to the indicator of the complement of $F$, so $S_H(S^2 \setminus F) = 0$ by @thm:mct-dominated.

*Step 2: the shadows.* Let $v$ be a unit vector, and since $H|v^\perp = H|(-v)^\perp$, let $v_3 \ge 0$. Turn about the $x_3$-axis so that $v = (s, 0, c)$ with $s, c \ge 0$. The vectors $e_2$ and $w = (c, 0, -s)$ are an orthonormal basis of $v^\perp$, and $x$ has the coordinates $y = x_2$ and $z = \langle x, w \rangle$. The line over the point $(y, z)$ of the unit disc meets $B$ in the points $(cz, y, -sz) + \tau v$ with $|\tau| \le \rho = (1 - y^2 - z^2)^{1/2}$. Their largest third coordinate is $-sz + c\rho$. So the line meets $H$ if and only if $z \le 0$, or $z > 0$ and $c^2 (1 - y^2 - z^2) \ge s^2 z^2$, that is, $z \le c(1 - y^2)^{1/2}$. The shadow is a half disc and a half ellipse with the half axes $1$ and $c$:
$$ |H | v^\perp|_2 = \frac{\pi}{2} (1 + |v_3|) . $$
Now compute the shadows of $\mu$. By part 2 of @thm:mixv-cauchy, $\int_{S^2} |\langle u, v \rangle| \, d\sigma = 2\pi$. The map $u \mapsto -u$ keeps $\sigma$ and the kernel, so the half $\{u_3 > 0\}$ gives $\pi$. So $\frac12 \int |\langle u, v \rangle| \, d\mu = \frac12 (\pi + \pi |v_3|)$, the same value. By @eq:mnkp-shadow and @thm:mnkp-cosine, $S_H$ and $\mu$ have the same even part.

*Step 3: the odd part.* Let $A$ be a Borel set in $\{u_3 > 0\} \setminus \{e_3\}$. Then $-A$ misses $F$, so $S_H(-A) = 0$ by Step 1, and the same holds for $\mu$. The even parts agree, so $S_H(A) = \mu(A) = \sigma(A)$. For the equator $E = \{u_3 = 0\}$, $E = -E$, so $S_H(E) = \mu(E) = 0$. The even parts at $e_3$ give $S_H\{e_3\} + S_H\{-e_3\} = \mu\{e_3\} + \mu\{-e_3\} = \pi$. The centroid is $0$ by part 2 of @prop:mnkp-area-measure, and its third coordinate is
$$ 0 = \int_{\{u_3 > 0\}} u_3 \, d\sigma + S_H\{e_3\} - S_H\{-e_3\} = \pi + S_H\{e_3\} - S_H\{-e_3\} . $$
So $S_H\{e_3\} = 0$ and $S_H\{-e_3\} = \pi$. With Step 1 this gives $S_H = \mu$. The mass $2\pi + \pi$ is the area of the boundary, and the computation of the centroid is part 2 for $H$.
:::

::: solution exr:mnkp-six-vectors
The vectors are in the order of their angles. The edges are $J^{-1} v$ with the quarter turn $J$ of Section 11.1, so $J^{-1}(x, y) = (-y, x)$: $(0, 4)$, $(-3, 1)$, $(-2, -2)$, $(1, -3)$, $(2, -1)$, $(2, 1)$. Start at $0$ and add them. The corners are
$$ (0, 0), \; (0, 4), \; (-3, 5), \; (-5, 3), \; (-4, 0), \; (-2, -1) . $$
The polygon runs in the positive sense, so the outer normal of the edge $J^{-1} v$ is $J J^{-1} v / |v| = v / |v|$, and the edge has the length $|v|$. The lengths are $4$, $\sqrt{10}$, $2\sqrt2$, $\sqrt{10}$, $\sqrt5$, $\sqrt5$. The formula of the shoelace gives
$$ \frac12 \big( 0 + 12 + 16 + 12 + 4 + 0 \big) = 22 . $$
The test `TestPolygons` of `examples/G26/minkowski` finds the same area.
:::

::: solution exr:mnkp-cube-diagonal
Let $v = (1, 1, 1)/\sqrt3$. The cube has $S_C = \sum_i (\delta_{e_i} + \delta_{-e_i})$, and $|\langle \pm e_i, v \rangle| = 1/\sqrt3$. By @eq:mixv-cauchy,
$$ |C | v^\perp|_2 = \frac12 \cdot 6 \cdot \frac{1}{\sqrt3} = \sqrt3 . $$
The corners $0$ and $(1, 1, 1)$ both go to $0$, the centre of the shadow. The corner $e_1$ goes to $e_1 - \frac13(1, 1, 1) = \frac13(2, -1, -1)$, a vector of length $\sqrt{2/3}$. The six other corners give the vectors $\frac13(2, -1, -1)$, $\frac13(1, 1, -2)$ and their images under the permutations and $-I$. Each has the length $\sqrt{2/3}$, and neighbours have the angle $60^\circ$, since $\langle (2, -1, -1), (1, 1, -2) \rangle = 3 = \frac12 \cdot 6$. The shadow is the convex hull of these points, a regular hexagon of side $\sqrt{2/3}$. Its area is $\frac{3\sqrt3}{2} \cdot \frac23 = \sqrt3$.
:::

::: solution exr:mnkp-blaschke-plane
In the plane, $n - 1 = 1$, so $S_K = S(K, \cdot)$ is linear in $K$ by part 4 of @thm:mixv-area-measure. This is also part (a) of @exr:mnkp-plane-sum. So $S_{K + L} = S_K + S_L = S_{K \# L}$. The body $K + L$ contains a translate of $K$, so it has interior points. By @thm:mnkp-uniqueness, $K \# L$ is a translate of $K + L$. The words are necessary, since @def:mnkp-blaschke-sum fixes $K \# L$ only up to a translation. For example $K \# L$ may be $K + L + x$ for any $x$, and $K + L$ itself is one choice.
:::

::: solution exr:mnkp-why-balance
Let $\pi$ be the orthogonal projection onto $v^\perp$, and let $P = \{x : \langle x, u_i \rangle \le h_i\}$, with $F_i = P \cap \{\langle x, u_i \rangle = h_i\}$. Let $I_+$ be the set of the $i$ with $\langle u_i, v \rangle > 0$.

*The top points.* Let $y \in \pi(P)$. The set $\{\tau : y + \tau v \in P\}$ is a compact interval $[s, t]$, and $x = y + t v$ is in $P$. If each $i$ with $\langle x, u_i \rangle = h_i$ had $\langle u_i, v \rangle \le 0$, then $x + \varepsilon v \in P$ for small $\varepsilon > 0$. So $x \in F_i$ for some $i \in I_+$, and $\pi(P) = \bigcup_{i \in I_+} \pi(F_i)$. Conversely, let $i \in I_+$ and $x \in F_i$. Then $\langle x + \varepsilon v, u_i \rangle > h_i$ for $\varepsilon > 0$, so $x$ is the top point over $\pi(x)$. So a point of $\pi(F_i) \cap \pi(F_j)$ with $i \ne j$ in $I_+$ is the image of a point of $F_i \cap F_j$. This is a face of dimension at most $n - 2$, and its image has the $(n-1)$-volume $0$.

*The factor.* Let $c = \langle u_i, v \rangle$, and let $b$ be a unit vector of $u_i^\perp$ orthogonal to $E = u_i^\perp \cap v^\perp$, or any unit vector of $u_i^\perp$ if $c = \pm 1$. The map $\pi$ fixes $E$, and $v = \langle v, b \rangle b + c u_i$ gives $\pi b \perp E$ and $|\pi b|^2 = 1 - \langle v, b \rangle^2 = c^2$, so $|\pi(F_i)|_{n-1} = |c| \, a_i$ by @thm:cvar-linear in dimension $n - 1$.

So $|P | v^\perp|_{n-1} = \sum_{i \in I_+} a_i \langle u_i, v \rangle$. The same argument for $-v$ gives the second sum. The difference of the two sums is $\langle \sum_i a_i u_i, v \rangle = 0$ for all unit vectors $v$, so $\sum_i a_i u_i = 0$. The measure $\delta_{e_1} + \delta_{e_2} + \delta_{-e_1}$ has the centroid $e_2 \ne 0$. So no polygon has it. In terms of shadows, a polygon would have the shadow $1$ on the $x_1$-axis from above and $0$ from below.
:::

::: solution exr:mnkp-gradient
*The balance.* $2e_1 - 2e_1 + 4e_2 - e_2 + 4e_3 + 5(0, -0.6, -0.8) = (0, 3 - 3, 4 - 4) = 0$, and the normals span $\mathbb{R}^3$.

*The exact body.* The normals $\pm e_1$ and four normals in $e_1^\perp$ suggest a prism of length $\ell$ along $e_1$ over a polygon $Q$ in the plane of $x_2$ and $x_3$. The facets $\pm e_1$ are copies of $Q$, so $\operatorname{area}(Q) = 2$. A side facet has the area $\ell$ times an edge of $Q$. So $Q$ has the edges $4/\ell$, $1/\ell$, $4/\ell$, $5/\ell$ with the normals $e_2$, $-e_2$, $e_3$ and $w = (-0.6, -0.8)$ in this plane. This is a right trapezoid. Its top has the width $4/\ell$, its sides have the heights $4/\ell$ and $1/\ell$, and its slanted bottom falls by $0.6 \cdot 5/\ell = 3/\ell$ over the width $0.8 \cdot 5/\ell = 4/\ell$. So $\operatorname{area}(Q) = \frac{4}{\ell} \cdot \frac12 \big( \frac{4}{\ell} + \frac{1}{\ell} \big) = 10/\ell^2$, and $\ell = \sqrt5$. The prism has all six facets with the right areas, and by @thm:mnkp-polytopes it is the solution, up to a translation. Its volume is $2\sqrt5 \approx 4.472135955$.

*The program.* `Solve` starts at $h_i = 1 / \sum_j a_j$ and takes the steps of Section 11.4 along the projected gradient `g`. The main loop below accepts a step if the volume grows, and then makes the next step $1.5$ times longer. It halves the step if not. After the loop `Solve` applies the dilation of the proof. In the listing, `u` and `a` are the normals and the areas, `m` is the number of normals and `aa` is $\langle a, a \rangle$. The slice `h` holds the support numbers, `steps` is the number of steps, and `Cut(u, h)` returns the volume of $P(h)$ and its facet areas.

```go file=examples/G26/minkowski/minkowski.go region=solve
vol, f := Cut(u, h)
tau := 1.0
for s := 0; s < steps; s++ {
    fa := 0.0
    for i := range f {
        fa += f[i] * a[i]
    }
    g := make([]float64, m)
    for i := range g {
        g[i] = f[i] - fa/aa*a[i]
    }
    for {
        k := make([]float64, m)
        for i := range k {
            k[i] = h[i] + tau*g[i]
        }
        v, fk := Cut(u, k)
        if v > vol {
            h, vol, f = k, v, fk
            tau *= 1.5
            break
        }
        tau /= 2
        if tau < 1e-14 {
            break
        }
    }
}
```

With $400$ steps, `TestGradient` finds the volume $2\sqrt5$ within $10^{-6}$, the six areas within $10^{-5}$, and $h_1 + h_2 = \sqrt5$, the length of the prism.
:::

::: solution exr:mnkp-plane-sum
(a) Let $P$ and $Q$ be polygons. By @cor:cbod-face-sum, $F(P + Q, u) = F(P, u) + F(Q, u)$. Two segments with the same direction, or a segment and a point, add to a segment whose length is the sum of the lengths. So the length of $F(P + Q, u)$ is the sum of the lengths of $F(P, u)$ and $F(Q, u)$ for every $u$. By @eq:mixv-polytope-measure with $n - 1 = 1$, the measure $S(P, \cdot)$ puts the length of $F(P, u)$ at each $u$, so $S_{P + Q} = S_P + S_Q$. For bodies $K$ and $L$, choose polygons $P_k \to K$ and $Q_k \to L$ by @thm:cbod-polytopes. Then $P_k + Q_k \to K + L$ by @prop:cbod-metric and part 1 of @prop:cbod-support-rules. By part 5 of @thm:mixv-area-measure, $S_{P_k + Q_k} \to S_{K + L}$ and $S_{P_k} + S_{Q_k} \to S_K + S_L$ weakly. Weak limits are unique (@thm:rmk-riesz, @thm:rmk-regular).

(b) By part 4 of @thm:mixv-area-measure and $S(B, B, \cdot) = \sigma$ (@prop:mixv-ball-measure),
$$ S_{C + tB} = S_C + 2t \, S(C, B, \cdot) + t^2 \sigma , \qquad S(C, B, \cdot) = \sum_{i=1}^3 S([0, e_i], B, \cdot) , $$
since $C = [0, e_1] + [0, e_2] + [0, e_3]$. Fix a convex body $L$, let $E = e_1^\perp$, $D = B | E$, and $L' = L | E$. For $\alpha, \beta \ge 0$, @eq:mixv-cauchy for $\alpha B + \beta L$ gives
$$ 3 V(\alpha B + \beta L, \alpha B + \beta L, [0, e_1]) = \operatorname{area}(\alpha D + \beta L') . $$
Both sides are polynomials in $\alpha$ and $\beta$ (@thm:mixv-rules and @thm:mixv-polynomial in the plane $E$). The terms in $\alpha\beta$ give $6 V(B, L, [0, e_1]) = 2 V_E(D, L')$, where $V_E$ is the mixed area in $E$. By @eq:mixv-area-measure in $E$ and @prop:mixv-ball-measure, $2 V_E(D, L') = \int h_{L'} \, d\lambda_1$, and $h_{L'} = h_L$ on $E$ by part 5 of @prop:cbod-support-rules. So
$$ 3 V([0, e_1], B, L) = \frac12 \int h_L \, d\lambda_1 \quad \text{for every convex body } L . $$
By the uniqueness in part 1 of @thm:mixv-area-measure, $S([0, e_1], B, \cdot) = \frac12 \lambda_1$. With the same result for $e_2$ and $e_3$, we get for $t > 0$
$$ S_{C + tB} = S_C + t(\lambda_1 + \lambda_2 + \lambda_3) + t^2 \sigma \ne S_C + t^2 \sigma = S_C + S_{tB} . $$
The mass is $6 + 6\pi t + 4\pi t^2$, the derivative of $\operatorname{vol}(C + tB) = 1 + 6t + 3\pi t^2 + \frac43 \pi t^3$, as @thm:mixv-steiner says. The term $6\pi t$ comes from the twelve quarter cylinders along the edges of $C$.
:::

::: solution exr:mnkp-two-tetrahedra
The tetrahedron $T$ lies in the box $[-p, p] \times [-q, q] \times [-r, r]$. It is the box with four corner pieces cut off, each of the volume $\frac16 (2p)(2q)(2r)$. So $\operatorname{vol}(T) = 8pqr - \frac{16}{3} pqr = \frac83 pqr$. The opposite edges of $T$ have the same length, so its four facets are congruent triangles with the sides
$$ 2\sqrt{q^2 + r^2}, \qquad 2\sqrt{p^2 + r^2}, \qquad 2\sqrt{p^2 + q^2} . $$
For $p = q = r = 1$ all sides are $2\sqrt2$, the facets have the area $\frac{\sqrt3}{4} \cdot 8 = 2\sqrt3$, and the volume is $\frac83$. For $p = q = \sqrt{3/2}$ and $r = \frac12$ the sides are $\sqrt7$, $\sqrt7$ and $2\sqrt3$. The height on the base $2\sqrt3$ is $\sqrt{7 - 3} = 2$, so the area is again $2\sqrt3$, and the volume is $\frac83 \cdot \frac32 \cdot \frac12 = 2$.

The two measures differ. If they were equal, @thm:mnkp-uniqueness would make the two bodies translates, with the same volume, but the volumes are $\frac83$ and $2$. Both measures put the mass $2\sqrt3$ at four normals, so the two sets of normals differ. @thm:mnkp-polytopes fixes a polytope by the normals and the areas together, and it does not say that the areas without the normals fix the volume. The test `TestTwoTetrahedra` reproduces both bodies with `Solve`.
:::

::: solution exr:mnkp-lean-triangle
On paper. Each coordinate of $\rho(b - a) + \rho(c - b) + \rho(a - c)$ is a sum of three differences that cancel: the first coordinate is $(b_2 - a_2) + (c_2 - b_2) + (a_2 - c_2) = 0$. For the second claim, $p_1 p_2 + p_2(-p_1) = 0$.

```lean
import Mathlib

/-- The quarter turn of the plane in the negative sense. -/
def g26_mnkp_rot (p : ℝ × ℝ) : ℝ × ℝ := (p.2, -p.1)

theorem g26_mnkp_rot_sum (a b c : ℝ × ℝ) :
    g26_mnkp_rot (b - a) + g26_mnkp_rot (c - b) + g26_mnkp_rot (a - c) = 0 := by
  ext <;> simp only [g26_mnkp_rot, Prod.fst_add, Prod.snd_add, Prod.fst_sub, Prod.snd_sub,
    Prod.fst_zero, Prod.snd_zero] <;> ring

theorem g26_mnkp_rot_perp (p : ℝ × ℝ) :
    p.1 * (g26_mnkp_rot p).1 + p.2 * (g26_mnkp_rot p).2 = 0 := by
  simp only [g26_mnkp_rot]
  ring
```

In the first theorem, `ext` splits the equation of pairs into two equations of numbers. Then `simp only` writes out the coordinates of sums and differences, and `ring` cancels the terms. The second theorem is one line of algebra after `simp only` unfolds the turn.
:::

::: solution exr:mnkp-ellipsoids
(a) The segment $[-x/2, x/2]$ has the support function $v \mapsto \frac12 |\langle x, v \rangle|$. By @eq:mnkp-defining and part 1 of @prop:mnkp-projection-body,
$$ n V(K[n-1], [-x/2, x/2]) = \frac12 \int |\langle x, v \rangle| \, dS_K(v) = h_{\Pi K}(x) . $$
(b) The segment $[-x/2, x/2]$ is $A [-A^{-1}x/2, A^{-1}x/2]$. By (a) and part 4 of @thm:mixv-rules,
$$ h_{\Pi(AK)}(x) = n V(AK, \dots, AK, A[-A^{-1}x/2, A^{-1}x/2]) = |\det A| \, h_{\Pi K}(A^{-1} x) . $$
By part 3 of @prop:cbod-support-rules, $h_{A^{-\mathsf T} \Pi K}(x) = h_{\Pi K}(A^{-1} x)$. So $\Pi(AK) = |\det A| \, A^{-\mathsf T} \Pi K$ by @thm:cbod-support. By @thm:cvar-linear, $\operatorname{vol}(\Pi(AK)) = |\det A|^n |\det A|^{-1} \operatorname{vol}(\Pi K)$.

(c) Each shadow of $B$ is a ball of dimension $n - 1$, so $\Pi B = \kappa_{n-1} B$. By (b), $\Pi E = \kappa_{n-1} |\det A| \, A^{-\mathsf T} B$, an ellipsoid, and the shadow of $E$ on $u^\perp$ has the area $h_{\Pi E}(u) = \kappa_{n-1} |\det A| \, |A^{-1} u|$. For $A = \operatorname{diag}(a, b, c)$ and $u = e_3$ this is $\pi a b c / c = \pi a b$, the area of the ellipse with the half axes $a$ and $b$.
:::

::: solution exr:mnkp-plane-projection
For a unit vector $u$ in the plane, $K | u^\perp$ is a segment on the line $\mathbb{R} Ju$, of the length $h_K(Ju) + h_K(-Ju) = h_{K - K}(Ju)$. By part 1 of @prop:mnkp-projection-body, $h_{\Pi K}(u) = h_{K - K}(Ju)$. By part 3 of @prop:cbod-support-rules, $h_{J(K - K)}(u) = h_{K - K}(J^{\mathsf T} u) = h_{K - K}(-Ju)$, and this is $h_{K - K}(Ju)$, since $K - K$ is symmetric. Both functions are positively homogeneous, so they agree on the plane, and $\Pi K = J(K - K)$ by @thm:cbod-support.

For $T = \operatorname{conv}\{0, e_1, e_2\}$, $T - T$ is the hexagon with the corners $\pm e_1$, $\pm e_2$, $\pm(e_1 - e_2)$, of area $3$. So $\Pi T$ is the hexagon with the corners $\pm e_2$, $\pm e_1$, $\pm(e_1 + e_2)$, also of area $3$. As a check, $h_{\Pi T}(x) = \frac12 (|x_1| + |x_2| + |x_1 + x_2|)$, so $\Pi T$ is a translate of $[0, e_1] + [0, e_2] + [0, e_1 + e_2]$, and @thm:mixv-zonotope gives the area $1 + 1 + 1 = 3$.
:::

::: solution exr:mnkp-simplex-projection
Each simplex with interior points is $A T_0 + x$ for the simplex $T_0 = \operatorname{conv}\{0, e_1, \dots, e_n\}$ and an invertible $A$. By part 3 of @prop:mnkp-projection-body and @exr:mnkp-ellipsoids, the ratio is the same for $T$ and $T_0$. The simplex $T_0$ has $n$ facets with the normals $-e_j$ and the area $1/(n-1)!$, and one facet with the normal $(1, \dots, 1)/\sqrt n$ and the area $\sqrt n/(n-1)!$. With $w = a u / 2$ for each facet,
$$ h_{\Pi T_0}(x) = \sum_{\text{facets}} |\langle x, w \rangle| , $$
so $\Pi T_0$ is a translate of the zonotope $\sum [0, 2w]$ (@prop:pltp-zonotope, @thm:cbod-support). The vectors $2w$ are $-e_j/(n-1)!$ and $(1, \dots, 1)/(n-1)!$. By @thm:mixv-zonotope the volume is the sum of $|\det|$ over the $n + 1$ choices of $n$ of these vectors, and each choice gives $((n-1)!)^{-n}$. So
$$ \frac{\operatorname{vol}(\Pi T_0)}{\operatorname{vol}(T_0)^{n-1}} = \frac{(n + 1) \, (n!)^{n-1}}{((n-1)!)^n} = \frac{(n + 1) \, n^{n-1}}{(n - 1)!} . $$
For $n = 2$ this is $6$, the ratio $\operatorname{area}(T - T)/\operatorname{area}(T)$, and for $n = 3$ it is $18$, as in Section 11.7.
:::

::: solution exr:mnkp-uniform-cosine
(a) Let $u(\theta) = (\cos\theta, \sin\theta, 0)$ and write $(x_1, x_2) = s(\cos\theta_0, \sin\theta_0)$ with $s \ge 0$. Then
$$ C\lambda(x) = \int_0^{2\pi} |s \cos(\theta - \theta_0)| \, d\theta = 4 s = 4 \sqrt{x_1^2 + x_2^2} . $$
This is the support function of the disc $D$ of radius $4$ in the plane $x_3 = 0$, since $\max \{ \langle (x_1, x_2), y \rangle : |y| \le 4 \} = 4 \sqrt{x_1^2 + x_2^2}$. The measure $\lambda$ is even, so by @thm:mnkp-zonoid this disc is a zonoid. The measure $\frac{r}{4} \lambda$ and a point $c$ give the disc $c + \frac{r}{4} D$ of radius $r$. For an orthogonal map $g$, $C(g_* \lambda)(x) = C\lambda(g^{-1} x) = h_{gD}(x)$, so every flat disc is a zonoid.

(b) Let $|u| = 1$ and $I = \int_{\mathbb{R}^n} |\langle u, y \rangle| e^{-|y|^2} \, dy$. An orthogonal map takes $u$ to $e_1$, and by @thm:cvar-linear and @thm:fub-tonelli,
$$ I = \int_{\mathbb{R}} |t| e^{-t^2} \, dt \cdot \Big( \int_{\mathbb{R}} e^{-t^2} \, dt \Big)^{n-1} = 1 \cdot \pi^{(n-1)/2} , $$
with @prop:cvar-gaussian. In polar coordinates (@thm:cvar-polar),
$$ I = \int_{S^{n-1}} \int_0^\infty r |\langle u, v \rangle| e^{-r^2} r^{n-1} \, dr \, d\sigma(v) = \frac12 \Gamma\Big(\frac{n+1}{2}\Big) \int_{S^{n-1}} |\langle u, v \rangle| \, d\sigma(v) . $$
So the integral is $2\pi^{(n-1)/2} / \Gamma(\frac{n+1}{2}) = 2\kappa_{n-1}$, by the formula for $\kappa_{n-1}$ in @prop:cvar-sphere-area, where it is called $\omega_{n-1}$.
:::

::: solution exr:mnkp-zonotopes
Let $P$ be a polytope and a zonoid. By @thm:mnkp-zonoid, $h_P = \langle c, \cdot \rangle + C\rho$, and after a translation $c = 0$. Let $W$ be the finite set of the nonzero differences of vertices of $P$, and $Z = \bigcup_{w \in W} w^\perp$.

*Where $h_P$ is linear.* Let $y \notin Z$. The function $x \mapsto \langle x, p \rangle$ over the vertices $p$ has its maximum at only one vertex $p_0$ for $x = y$, and by continuity also for $x$ near $y$. So $h_P(x) = \langle x, p_0 \rangle$ for $|x - y| < \varepsilon$, with some $\varepsilon > 0$.

*The measure misses a band.* For $|z| < \varepsilon$, $C\rho(y + z) + C\rho(y - z) - 2C\rho(y) = 0$. With $a = \langle y, v \rangle$ and $b = \langle z, v \rangle$, the integrand $|a + b| + |a - b| - 2|a|$ is at least $0$, and it is positive when $|b| > |a|$. So $\rho\{v : |\langle z, v \rangle| > |\langle y, v \rangle|\} = 0$. Let $z$ run through a countable dense subset of the ball of radius $\varepsilon$. These sets then cover the band $U_y = \{v \in S^{n-1} : |\langle y, v \rangle| < \varepsilon\}$, so $\rho(U_y) = 0$.

*The rest of the sphere.* Let $v \in S^{n-1}$ not be one of the points $\pm w/|w|$, $w \in W$. Then the hyperplane $v^\perp$ is different from each $w^\perp$, and each $v^\perp \cap w^\perp$ is a subspace of $v^\perp$ of smaller dimension, with the $(n-1)$-volume $0$ in $v^\perp$. So $v^\perp \not\subseteq Z$. Choose $y \in v^\perp \setminus Z$. Then $v \in U_y$. So the open sets $U_y$ cover the complement $O$ of a finite set $F$. Each compact subset of $O$ lies in finitely many $U_y$ and has the measure $0$. By @thm:rmk-regular, $\rho(O) = 0$.

*The end.* So $\rho$ is concentrated on the finite set $F = -F$, and it is even: $\rho = \sum_k \frac{b_k}{2} (\delta_{d_k} + \delta_{-d_k})$ with unit vectors $d_k$ and $b_k \ge 0$. Then $h_P(x) = \sum_k b_k |\langle x, d_k \rangle|$, the support function of $\sum_k [-b_k d_k, b_k d_k]$ by @prop:pltp-zonotope. By @thm:cbod-support, $P$ is this zonotope.
:::

::: solution exr:mnkp-cauchy-projection
By @eq:mnkp-defining and part 1 of @prop:mnkp-projection-body,
$$ V(K[n-1], \Pi L) = \frac1n \int h_{\Pi L} \, dS_K = \frac{1}{2n} \int_{S^{n-1}} \int_{S^{n-1}} |\langle u, v \rangle| \, dS_L(v) \, dS_K(u) . $$
The integrand is continuous and at least $0$, and @thm:fub-tonelli lets us exchange the integrals. The result is the same expression with $K$ and $L$ exchanged, which is $V(L[n-1], \Pi K)$.

Put $L = B$. Then $\Pi B = \kappa_{n-1} B$, and part 1 of @prop:mnkp-area-measure gives $V(K[n-1], \kappa_{n-1} B) = \frac{\kappa_{n-1}}{n} S(K)$. Since $S_B = \sigma$, the other side is $V(B[n-1], \Pi K) = \frac1n \int |K | u^\perp|_{n-1} \, d\sigma(u)$. Divide by $\kappa_n$ to get @eq:mixv-mean-shadow.
:::

::: solution exr:mnkp-continuity
*A centre that moves with the body.* For a convex body $L$ put $s(L) = \frac{1}{\kappa_n} \int h_L(u) \, u \, d\sigma(u)$. By @prop:cvar-gaussian and @thm:cvar-polar, $\int y_i y_j e^{-|y|^2} dy$ is $0$ for $i \ne j$ and $\frac12 \pi^{n/2}$ for $i = j$, and it equals $\frac12 \Gamma(\frac n2 + 1) \int u_i u_j \, d\sigma$. So $\int \langle x, u \rangle u \, d\sigma(u) = \kappa_n x$, and $s(L + x) = s(L) + x$ by part 2 of @prop:cbod-support-rules. Also $|s(L) - s(L')| \le n \max_{S^{n-1}} |h_L - h_{L'}|$, so $s$ is continuous (@prop:cbod-metric). After a translation of $K$ we take $s(K) = 0$, and we put $L_i = K_i - s(K_i)$. We show $L_i \to K$.

*A bound.* With $f = 1$, $S_{K_i}(S^{n-1}) \to S_K(S^{n-1})$, so the masses are at most a number $m$. Let $f_v(u) = \langle u, v \rangle_+$ and $c = \min_v \int f_v \, dS_K$, which is positive by part 5 of @prop:mnkp-area-measure. Since $|f_v - f_{v'}| \le |v - v'|$, a finite $\delta$-net of the sphere with $\delta = c/(8m)$ and the weak convergence give $\int f_v \, dS_{K_i} \ge c/2$ for all $v$ and all large $i$. Let $x, y \in K_i$, $x \ne y$, and $v = (x - y)/|x - y|$. Then $h_{K_i}(u) - \langle y, u \rangle \ge |x - y| f_v(u)$, and the integral of the left side against $S_{K_i}$ is $n \operatorname{vol}(K_i)$, by parts 1 and 2 of @prop:mnkp-area-measure. As in Step 2 of the proof of @thm:mnkp-general, the volumes are bounded, so the diameters of the $K_i$ are at most some $D$ for all large $i$. Choose $p_i \in K_i$. Then $|h_{K_i - p_i}| \le D$ on the sphere, so $|s(K_i) - p_i| \le nD$, and $L_i \subseteq (n + 1) D B$ for these $i$.

*The limit.* Take a subsequence of $(L_i)$. By @thm:cbod-blaschke, a further subsequence converges to a body $M$. By part 5 of @thm:mixv-area-measure, $S_{L_i} \to S_M$ along it, and $S_{L_i} = S_{K_i} \to S_K$. So $S_M = S_K$ by @thm:rmk-riesz and @thm:rmk-regular. Then $M$ has interior points by part 7 of @prop:mnkp-area-measure, and $M = K + t$ by @thm:mnkp-uniqueness. By continuity, $s(M) = \lim s(L_i) = 0$, and $s(M) = s(K) + t = t$. So $M = K$. Each subsequence of $(L_i)$ has a further subsequence that converges to $K$, so $L_i \to K$. For the given body, before the translation, $x_i = s(K) - s(K_i)$ works.
:::

::: solution exr:mnkp-simplex-sum
Let $P$ have interior points and $S_P = \sum_i a_i \delta_{u_i}$, with $a_i \ge 0$. Let $\mathcal C$ be the set of the $b \in [0, \infty)^m$ with $\sum_i b_i u_i = 0$, and let $I(b) = \{i : b_i > 0\}$.

*Small supports.* If $b \in \mathcal C$ and $b \ne 0$, then the vectors $u_i$, $i \in I(b)$, are linearly dependent, so $|I(b)| \ge n + 1$ by general position.

*Splitting.* Let $b \in \mathcal C$ with $|I(b)| \ge n + 2$. The vectors $u_i$, $i \in I = I(b)$, span $\mathbb{R}^n$, so the solutions $c \in \mathbb{R}^I$ of $\sum_{i \in I} c_i u_i = 0$ form a space of dimension $|I| - n \ge 2$. Choose a solution $c$ that is not a multiple of $b$. Let $s = \min_{i \in I} c_i / b_i$ and $c' = c - s b$. Then $c' \ge 0$, $c' \ne 0$, and $c'_i = 0$ for some $i \in I$. Let $t = \min \{ b_i / c'_i : c'_i > 0 \} > 0$. Then $b = t c' + (b - t c')$, with both terms in $\mathcal C$, both supports smaller than $I$, and $b - tc' \ne 0$, since $tc'$ has a zero in $I$. By induction on $|I(b)|$, each $b \in \mathcal C \setminus \{0\}$ is a sum of elements of $\mathcal C$ whose supports have exactly $n + 1$ elements.

*Simplices.* Let $b \in \mathcal C$ with $|I(b)| = n + 1$. The $n + 1$ vectors $u_i$, $i \in I(b)$, span $\mathbb{R}^n$, so @thm:mnkp-polytopes gives a polytope $T$ with $S_T = \sum_{i \in I(b)} b_i \delta_{u_i}$. At a vertex $x$ of $T$ the normals of the facets through $x$ span $\mathbb{R}^n$, since otherwise a segment through $x$ stays in $T$. So at least $n$ facets contain $x$, and $n$ of them, with independent normals, fix $x$. So $T$ has at most $n + 1$ vertices. It has interior points, so it has exactly $n + 1$ affinely independent vertices, and it is a simplex.

*The sum.* Apply the splitting to $a$: $S_P = S_{T_1} + \dots + S_{T_k}$ for simplices $T_j$ with normals among the $u_i$. By @thm:mnkp-uniqueness, $P$ is a translate of $T_1 \# \dots \# T_k$.
:::

::: solution exr:mnkp-lp
Let $\mu = S_p(K, \cdot) = S_p(L, \cdot)$. Since $0$ is an interior point, $h_K$ and $h_L$ are positive on the sphere, and $dS_K = h_K^{p-1} d\mu$, $dS_L = h_L^{p-1} d\mu$. By part 1 of @prop:mnkp-area-measure,
$$ \operatorname{vol}(K) = \frac1n \int h_K^p \, d\mu , \qquad \operatorname{vol}(L) = \frac1n \int h_L^p \, d\mu . $$
By @eq:mnkp-defining and Hölder's inequality with the exponents $p$ and $p/(p-1)$,
$$ V(K[n-1], L) = \frac1n \int h_L h_K^{p-1} \, d\mu \le \operatorname{vol}(L)^{1/p} \operatorname{vol}(K)^{1 - 1/p} . $$
By @thm:mixv-first, $V(K[n-1], L) \ge \operatorname{vol}(K)^{1 - 1/n} \operatorname{vol}(L)^{1/n}$. Together,
$$ \operatorname{vol}(L)^{1/n - 1/p} \le \operatorname{vol}(K)^{1/n - 1/p} . $$
For $p > n$ the exponent is positive, so $\operatorname{vol}(L) \le \operatorname{vol}(K)$. The same argument with $K$ and $L$ exchanged gives equality. Then both inequalities for $V(K[n-1], L)$ are equalities, and the case of equality in @thm:mixv-first gives $L = \lambda K + t$. Equal volumes give $\lambda = 1$. For $1 < p < n$ the exponent is negative, and the same steps work with the inequality turned.

So $L = K + t$, $S_L = S_K$, and $h_L(u) = h_K(u) + \langle t, u \rangle$. Then $h_K^{1-p} S_K = (h_K + \langle t, \cdot \rangle)^{1-p} S_K$. The map $s \mapsto s^{1-p}$ is injective on $(0, \infty)$, so $\langle t, u \rangle = 0$ for $S_K$-almost every $u$. If $t \ne 0$, part 5 of @prop:mnkp-area-measure with $v = t/|t|$ gives a set of positive measure where $\langle t, u \rangle > 0$. So $t = 0$ and $L = K$.

The proof uses $p \ne n$ in the last display: for $p = n$ the exponent is $0$ and the display says nothing. The statement fails for $p = n$. In fact $S_p(\lambda K, \cdot) = \lambda^{1-p} \lambda^{n-1} S_p(K, \cdot) = \lambda^{n-p} S_p(K, \cdot)$, so for $p = n$ all the dilates $\lambda K$ have the same measure.
:::

::: answer chk:mnkp-opening

1. The edges are the three vectors, so the corners are $(0, 0)$, $(2, 0)$ and $(2, 1)$. The area is $1$. The outer normals $J e_k / |e_k|$ are $-e_2$, $e_1$ and $w = (-1, 2)/\sqrt5$. So $S_P = 2\delta_{-e_2} + \delta_{e_1} + \sqrt5 \, \delta_w$. Check: $2(0, -1) + (1, 0) + (-1, 2) = 0$.
2. Three vectors with the sum $0$ lie in the plane of two of them. So they do not span $\mathbb{R}^3$, and a polytope with interior points needs normals that span the space.
3. Three facets have the area $\frac12$ and the normals $-e_i$, and one facet has the area $\frac{\sqrt3}{2}$ and the normal $(1, 1, 1)/\sqrt3$. The sum is $-\frac12(1, 1, 1) + \frac12 (1, 1, 1) = 0$.
:::

::: answer chk:mnkp-measure

1. $S_P = \delta_{e_1} + \delta_{-e_1} + \delta_{e_2} + \delta_{-e_2}$. The mass $4$ is the perimeter, and $\frac12 \int h_P \, dS_P = \frac12 (1 + 0 + 1 + 0) = 1$. The centroid is $0$. With $v = (1, 1)/\sqrt2$, $\int |\langle u, v \rangle| \, dS_P = 4/\sqrt2 = 2\sqrt2$, and the shadow of the square on the line $v^\perp$ has the length $\sqrt2$. The positive part gives $2/\sqrt2 = \sqrt2$.
2. By part 5 with $v = e_3$, $K$ has no interior points. If $\dim K = 2$, part 6 gives the mass at $\pm v$, so $v_3 = 0$, and $K$ lies in a vertical plane. If $\dim K \le 1$, $S_K = 0$, and every such $K$ is possible.
3. $S_{2B + e_1} = S_{2B} = 4\sigma$, since $S_B = \sigma$.
:::

::: answer chk:mnkp-uniqueness

1. A box with the sides $a, b, c$ needs $bc = 1$, $ca = 4$ and $ab = 4$. So $abc = 4$, $a = 4$ and $b = c = 1$: the box $[0, 4] \times [0, 1] \times [0, 1]$ and its translates.
2. It divides by the positive volumes, and it uses the case of equality in @thm:mixv-first, which needs interior points in both bodies.
3. By part 2 of @cor:mnkp-symmetry, $K - c(K)$ is symmetric, so $c(K)$ is a centre of symmetry. Nothing in the proof depends on the dimension.
:::

::: answer chk:mnkp-polytopes

1. With $s = h_1 + h_3$ and $t = h_2 + h_4$, $V = st$ on the line $s + 2t = 1$. The maximum is $V^* = \frac18$ at $s = \frac12$, $t = \frac14$. Then $\lambda = 2V^* = \frac14$, and $P = 4 P(h')$ is a rectangle with the width $2$ and the height $1$. Its edges with the normals $\pm e_1$ have the length $1$, and those with $\pm e_2$ have the length $2$.
2. The rule of Lagrange needs an open set where $V$ is of class $C^1$ and the constraint $h \ge 0$ is not active. After the translation all $h_i' > 0$, so the maximum lies in the open set $U$.
3. $P(h + \langle x, u \rangle) = P(h) + x$, so the volume is the same. The derivative in the direction $x$ is $\sum_i f_i(h) \langle x, u_i \rangle = 0$ for all $x$, by @lem:mnkp-volume-derivative. This is the balance $\sum_i f_i u_i = 0$ of @prop:mixv-closed.
:::

::: answer chk:mnkp-general

1. Step 1 uses $\int u \, d\mu = 0$ to give the $\mu_k$ the centroid $0$, which @thm:mnkp-polytopes needs. The other condition gives $c > 0$ in @lem:mnkp-discrete. Step 2 uses $c$ to bound the $P_k$, and Step 4 uses the condition for the interior points.
2. $S_{K \# K \# K} = 3 S_K = S_{\sqrt3 K}$, so $K \# K \# K$ is a translate of $\sqrt3 K$.
3. $S_Q$ puts $1$ at each of $\pm e_1, \pm e_2, \pm e_3$, and $S_R$ puts $2$, $2$ and $1$ at $\pm e_1$, $\pm e_2$ and $\pm e_3$. So $S_Q + S_R$ puts $3$, $3$ and $2$ there. A box $[0, x] \times [0, y] \times [0, z]$ has this measure when $yz = 3$, $zx = 3$ and $xy = 2$. Then $(xyz)^2 = 18$, so $xyz = 3\sqrt2$, $x = y = \sqrt2$ and $z = 3/\sqrt2$. By @thm:mnkp-uniqueness, $Q \# R$ is a translate of $[0, \sqrt2]^2 \times [0, 3/\sqrt2]$, with the volume $3\sqrt2$. Then $\operatorname{vol}(Q \# R)^{2/3} = 18^{1/3} \approx 2.6207$, and $\operatorname{vol}(Q)^{2/3} + \operatorname{vol}(R)^{2/3} = 1 + 2^{2/3} \approx 2.5874$. The inequality is strict, as it must be, since $Q$ and $R$ are not homothetic.
:::

::: answer chk:mnkp-cosine

1. $C(\delta_{e_1} + \delta_{-e_1})(x) = 2|x_1|$, the support function of the segment $[-2e_1, 2e_1]$.
2. Try $f = \alpha + \beta \cos 2\theta$. Then $Cf = 4\alpha + \lambda_1 \beta \cos 2\varphi$, with $\lambda_1 = \int_0^{2\pi} |\cos\psi| \cos 2\psi \, d\psi = \frac43$. So $\alpha = \frac34$, $\beta = \frac34$, and $f = \frac34 (1 + \cos 2\theta) \ge 0$.
3. Each of $h(x)$, $h(y)$, $h(z)$ is $2$, and $h(x + y + z) = h(2, 2, 2) = 6$, so the left side is $12$. Each of $h(x + y)$, $h(y + z)$, $h(z + x)$ is $4$, so the right side is $12$. Equality holds; the cube is a zonotope.
:::

::: answer chk:mnkp-projections

1. The shadow on $u^\perp$ has the area $bc|u_1| + ca|u_2| + ab|u_3|$, so $\Pi K = [-bc, bc] \times [-ca, ca] \times [-ab, ab]$.
2. $S_K = \pi(\delta_{e_3} + \delta_{-e_3})$, so $h_{\Pi K}(x) = \pi |x_3|$, and $\Pi K$ is the segment $[-\pi e_3, \pi e_3]$.
3. The function $x \mapsto \frac12 \int |\langle x, v \rangle| \, dS_K(v)$ is even, and a body whose support function is even is symmetric by part 1 of @prop:cbod-support-rules.
:::

::: answer chk:mnkp-smooth

1. $S_{rB} = r^2 \sigma$ in $\mathbb{R}^3$, and $S_{rB} = r^{n-1} \sigma$ in general, so the density is $r^{n-1}$. By part 3 of @prop:mnkp-gauss-curvature, $\kappa = r^{1-n}$.
2. The ellipse is $AB$ with $A = \operatorname{diag}(3, 2)$, and $(0, 2)$ has the normal $e_2$, at the angle $\theta = \pi/2$. Since $A$ is symmetric, $h(y) = \max_{|x| \le 1} \langle x, A y \rangle = |A y|$, so $g(\theta) = (9 \cos^2\theta + 4 \sin^2\theta)^{1/2} = G^{1/2}$ with $G = 4 + 5 \cos^2\theta$. By the paragraph after @prop:mnkp-gauss-curvature, the radius of curvature is $g + g''$. Here $G' = -5 \sin 2\theta$, $G'' = -10 \cos 2\theta$ and $g'' = G''/(2g) - G'^2/(4g^3)$. At $\theta = \pi/2$ we have $G = 4$, $G' = 0$ and $G'' = 10$, so $g + g'' = 2 + \frac{10}{4} = \frac92$.
3. A symmetric body with this measure has its mass only at $\pm e_1$ and $\pm e_2$, since $h_K > 0$. So it is a rectangle $[-a, a] \times [-b, b]$, with $S_K = 2b(\delta_{e_1} + \delta_{-e_1}) + 2a(\delta_{e_2} + \delta_{-e_2})$. Then $V_K = \frac12 h_K S_K$ puts $ab$ at each of the four points. So $\alpha = \beta$ is needed, and the boxes with $ab = \alpha$ are the bodies.
:::
