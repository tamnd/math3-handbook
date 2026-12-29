---
title: Solutions
---

::: solution exr:vltn-parallelogram
The vertical segment from $(2, 0)$ to $(2, 2)$ cuts the parallelogram into the triangle $T = \operatorname{conv}\{(0, 0), (2, 0), (2, 2)\}$ and the quadrilateral $Q = \operatorname{conv}\{(2, 0), (3, 0), (5, 2), (2, 2)\}$. Move $T$ by the translation $x \mapsto x + (3, 0)$ to $\operatorname{conv}\{(3, 0), (5, 0), (5, 2)\}$. This triangle lies below the line through $(3, 0)$ and $(5, 2)$, and $Q$ lies above it. So the two pieces have no common interior point, and their union is the rectangle $[2, 5] \times [0, 2]$ with the sides $3$ and $2$. Its area $6$ is the base $3$ times the height $2$ of the parallelogram.
:::

::: solution exr:vltn-two-boxes
The box $K$ has the sides $2, 1, 1$, so $V_1(K) = 4$, $V_2(K) = 2 + 2 + 1 = 5$ and $V_3(K) = 2$. The box $L$ has the sides $2, 2, 1$, so $V_1(L) = 5$, $V_2(L) = 8$ and $V_3(L) = 4$. The intersection $K \cap L = [1, 2] \times [0, 1] \times [0, 1]$ is a unit cube with $V_1 = V_2 = 3$ and $V_3 = 1$. By @eq:vltn-inclusion-exclusion,
$$ V_0(A) = 1, \quad V_1(A) = 6, \quad V_2(A) = 10, \quad V_3(A) = 5 . $$
The set $A$ is the prism of height $1$ over the plane set $M = [0, 2] \times [0, 1] \cup [1, 3] \times [0, 2]$, which has the area $5$ and the boundary path $(0, 0)$, $(3, 0)$, $(3, 2)$, $(1, 2)$, $(1, 1)$, $(0, 1)$ of length $10$. So $\partial A$ has the area $2 \cdot 5 + 10 = 20$, and half of it is $V_2(A)$.

The edges of $A$ in the top and the bottom have the total length $20$ and the angle $\pi/2$. The six vertical edges have the length $1$. Five of them have the angle $\pi/2$, and the one over the corner $(1, 1)$ has the angle $3\pi/2$. So the sum is $\frac{1}{2\pi} \big( 20 \cdot \frac{\pi}{2} + 5 \cdot \frac{\pi}{2} - \frac{\pi}{2} \big) = 6 = V_1(A)$. `BoxUnionV` returns $1, 6, 10, 5$.
:::

::: solution exr:vltn-six-figures
We use @eq:vltn-nerve. (a) Two disjoint points give $\chi = 2$. (b) The three edges meet two by two, and no point lies on all three, so $\chi = 3 - 3 = 0$. This agrees with $\chi(\partial P) = 1 - (-1)^2$. (c) Two edges meet if and only if they have a common corner. Each corner lies on three edges, so there are $4 \cdot 3 = 12$ meeting pairs and $4$ meeting triples, and no four edges meet. So $\chi = 6 - 12 + 4 = -2$. (d) $\chi = 1 - (-1)^3 = 2$. (e) The frame is the union of $[0, 3] \times [0, 1]$, $[0, 3] \times [2, 3]$, $[0, 1] \times [0, 3]$ and $[2, 3] \times [0, 3]$. The two horizontal strips are disjoint, and so are the two vertical strips. Each horizontal strip meets each vertical strip, and each triple contains a disjoint pair. So $\chi = 4 - 4 = 0$. (f) Two pairs meet and no triple meets, so $\chi = 3 - 2 = 1$.
:::

::: solution exr:vltn-dehn-box
The facets of $R$ are the three squares $x_i = 1$, the three triangles $x_i = 0$, $x_j + x_k \ge 1$, and the triangle $\operatorname{conv}\{e_1, e_2, e_3\}$. The edges are the nine edges of the cube that do not contain $0$, with the length $1$ and the angle $\pi/2$, and the three segments $[e_i, e_j]$, with the length $\sqrt{2}$. Near a point of $[e_1, e_2]$ the cube is the half-space $x_3 \ge 0$, and the cut divides the angle $\pi$ into the angle $\varphi = \arccos(1/\sqrt{3})$ of $T$ and the angle $\pi - \varphi$ of $R$. Let $\theta = \arccos(1/3)$ and $V$ the $\mathbb{Q}$-span of $\pi$ and $\theta$; it contains $\varphi = (\pi - \theta)/2$ and $\pi/2$. Then
$$ D_f(R) = 9 f(\pi/2) + 3\sqrt{2} f(\pi - \varphi) = -3\sqrt{2} f(\varphi) = \frac{3\sqrt{2}}{2} f(\theta) . $$
With $D_f(T) = -\frac{3\sqrt{2}}{2} f(\theta)$ the sum is $0 = D_f([0, 1]^3)$, as @prop:vltn-dehn-invariant requires.
:::

::: solution exr:vltn-diameter
Let $K = [0, 1]^2$ and $L = [1, 2] \times [0, 1]$. Then $K \cup L = [0, 2] \times [0, 1]$ is convex and $K \cap L = \{1\} \times [0, 1]$. The diameters give $\sqrt{5} + 1 \approx 3.236$ on the left of @eq:vltn-valuation and $2\sqrt{2} \approx 2.828$ on the right. So the diameter is not a valuation.

Let $K \cup L$ be convex and $u$ a vector. Then $h_{K \cup L} = \max(h_K, h_L)$ and $h_{K \cap L} \le \min(h_K, h_L)$. Let $h_K(u) \le h_L(u)$, and pick $k \in K$ and $l \in L$ with $\langle k, u \rangle = h_K(u)$ and $\langle l, u \rangle = h_L(u)$. As in the proof of @prop:vltn-intrinsic, the segment $[k, l]$ contains a point $z \in K \cap L$. So $h_{K \cap L}(u) \ge \langle z, u \rangle \ge \min(\langle k, u \rangle, \langle l, u \rangle) = h_K(u)$, and $h_{K \cap L} = \min(h_K, h_L)$. Since $\max(a, b) + \min(a, b) = a + b$, both $h(u)$ and $h(-u)$ satisfy @eq:vltn-valuation, and so does their sum, the width.
:::

::: solution exr:vltn-buffon-test
Replace the call in the test by `Needle(1000000, 0.5, 1, 12)`. Our run gives the share $0.318462$. By @cor:vltn-buffon the probability is $p = 2\ell/(\pi d) = 1/\pi \approx 0.318310$. The standard error is $\sqrt{p(1 - p)/N} \approx 0.000466$, and the difference $0.000152$ is $0.33$ standard errors. The estimate of $\pi$ is $1/0.318462 \approx 3.14009$.

For the estimate $1/\hat p$ a change $\delta$ of $\hat p$ gives the change $\delta/p^2 = \pi^2 \delta$ to first order. So the standard error of the estimate of $\pi$ is about $\pi^2 \sqrt{p(1 - p)/N} \approx 4.60/\sqrt{N}$. Three standard errors are below $10^{-4}$ if $\sqrt{N} > 1.38 \cdot 10^5$, that is, $N > 1.9 \cdot 10^{10}$ throws.
:::

::: solution exr:vltn-inclusion-exclusion
(a) We use induction on $m$; the case $m = 1$ is clear. Put $A = A_1 \cup \dots \cup A_{m-1}$. Then @eq:vltn-valuation gives $\mu(A \cup A_m) = \mu(A) + \mu(A_m) - \mu(A \cap A_m)$, and $A \cap A_m$ is the union of the sets $A_i \cap A_m$, $i < m$, all in $\mathcal{U}^n$. By the case $m - 1$,
$$ \mu(A) = \sum_{\emptyset \ne I \subseteq \{1, \dots, m-1\}} (-1)^{|I| - 1} \mu(A_I), \qquad \mu(A \cap A_m) = \sum_{\emptyset \ne I \subseteq \{1, \dots, m-1\}} (-1)^{|I| - 1} \mu(A_{I \cup \{m\}}) . $$
In $-\mu(A \cap A_m)$ the set $J = I \cup \{m\}$ has the sign $(-1)^{|J| - 1}$. With $\mu(A_m)$ for $J = \{m\}$, each nonempty $J \subseteq \{1, \dots, m\}$ occurs once with the sign $(-1)^{|J| - 1}$.

(b) Let $m \ge 3$. Each subfamily with at least three members satisfies the hypothesis of @thm:cvxh-helly in the plane, so it has a common point. A pair lies in a triple. So $K_I \ne \emptyset$ for each nonempty $I$, and @eq:vltn-nerve gives $\chi = \sum_{k=1}^m \binom{m}{k} (-1)^{k-1} = 1 - (1 - 1)^m = 1$.

(c) The three sides of a triangle meet two by two, and $\chi$ of their union is $0$ by @exr:vltn-six-figures.
:::

::: solution exr:vltn-hill
(a) $\varphi(x) = \rho x + e_1$, where $\rho(x_1, x_2, x_3) = (x_3, x_1, x_2)$ permutes the coordinates. So $\rho$ is orthogonal. It is a cyclic permutation of three coordinates, the product of two exchanges, so $\det \rho = 1$.

(b) Let $s = x_1 + x_2 + x_3$. The corners $0$, $e_1$, $e_1 + e_2$, $e_1 + e_2 + e_3$ of $O$ have $s = 0, 1, 2, 3$. Since $s$ is linear, each piece is the convex hull of the corners of $O$ in it and the points where the planes cross the edges of $O$:
$$ \tau_0 = \operatorname{conv}\{0, \, e_1, \, (\tfrac12, \tfrac12, 0), \, (\tfrac13, \tfrac13, \tfrac13)\}, \qquad \tau_2 = \operatorname{conv}\{(1, 1, 0), \, (1, 1, 1), \, (1, \tfrac12, \tfrac12), \, (\tfrac23, \tfrac23, \tfrac23)\}, $$
and $\tau_1$ has the six corners $e_1$, $(\frac12, \frac12, 0)$, $(\frac13, \frac13, \frac13)$, $(1, 1, 0)$, $(1, \frac12, \frac12)$, $(\frac23, \frac23, \frac23)$.

(c) We have $\varphi^{-1}(y) = (y_2, y_3, y_1 - 1)$ and $\varphi^{-2}(y) = (y_3, y_1 - 1, y_2 - 1)$. So
$$ \varphi^{-1} \tau_1 = \operatorname{conv}\{0, \, (\tfrac12, 0, -\tfrac12), \, (\tfrac13, \tfrac13, -\tfrac23), \, e_1, \, (\tfrac12, \tfrac12, 0), \, (\tfrac23, \tfrac23, -\tfrac13)\} , $$
and
$$ \varphi^{-2} \tau_2 = \operatorname{conv}\{0, \, e_1, \, (\tfrac12, 0, -\tfrac12), \, (\tfrac23, -\tfrac13, -\tfrac13)\} . $$
Let $W$ be the prism. Each of the corners above satisfies $x_1 \ge x_2 \ge x_3 \ge x_1 - 1$ and $0 \le s \le 1$, so the three pieces lie in $W$. Each corner of $\tau_0$ has $x_3 \ge 0$. Each corner of $\varphi^{-1}\tau_1$ has $x_3 \le 0$ and $x_2 \ge 0$. Each corner of $\varphi^{-2}\tau_2$ has $x_2 \le 0$ and $x_3 \le 0$. So the planes $x_3 = 0$ and $x_2 = 0$ separate the pieces, and no two have a common interior point.

In the plane $s = 0$ the three inequalities of $W$ give the triangle with the corners $0$, $(\frac23, -\frac13, -\frac13)$ and $(\frac13, \frac13, -\frac23)$, equilateral with the side $\sqrt{2/3}$ and the area $\sqrt{3}/6$. The planes $s = 0$ and $s = 1$ have the distance $1/\sqrt{3}$, and the walls of $W$ contain the direction $(1, 1, 1)$. So $W$ is a right prism of volume $1/6 = \operatorname{vol}(O)$. The union $U$ of the pieces is closed, and $W \setminus U$ is open in $W$ with volume $0$. If $x \in W \setminus U$, then by @lem:cvxh-segment the points near $x$ on a segment to an interior point of $W$ are interior points of $W$ outside $U$, and a small ball around one of them misses $U$. This ball has positive volume, a contradiction. So the pieces cut $W$.

(d) First, two boxes of the same volume are scissors congruent. Let $B = [0, a] \times [0, b] \times [0, c]$. The rectangles $[0, a] \times [0, b]$ and $[0, 1] \times [0, ab]$ have the same area. By @thm:vltn-bolyai-gerwien they have cuts $Q_i$ and $Q'_i$ with proper rigid motions $g_i$ of the plane, $g_i Q_i = Q'_i$. The maps $(y, x_3) \mapsto (g_i y, x_3)$ are proper rigid motions of space, and they map the cut $Q_i \times [0, c]$ of $B$ onto the cut $Q'_i \times [0, c]$ of $[0, 1] \times [0, ab] \times [0, c]$. In the same way, in the coordinates $x_2, x_3$, we get $[0, 1] \times [0, ab] \times [0, c] \sim [0, 1]^2 \times [0, abc]$. By @lem:vltn-transitive, two boxes of the same volume are scissors congruent.

Now, by @thm:vltn-bolyai-gerwien, the base triangle of $W$ is scissors congruent to a square of the same area, with cuts and motions in the plane $s = 0$. Extend each motion to space so that it keeps the direction $(1, 1, 1)$; the extension is proper. The prisms over the pieces cut $W$, and their images cut a box. By the first step the box is scissors congruent to a cube, and @lem:vltn-transitive gives $O \sim$ cube. In @ex:vltn-hilbert-pair we found $D_f(O) = 0$, as this result requires.
:::

::: solution exr:vltn-lean-interval
On paper: the union is $[\min(a, c), \max(b, d)] = [a, d]$, the intersection is $[\max(a, c), \min(b, d)] = [c, b]$, and both sides of the third equation are $2c_0 + c_1(d - a + b - c)$.

```lean
import Mathlib

theorem g26_vltn_interval (c0 c1 a b c d : ℝ) (hac : a ≤ c) (hcb : c ≤ b) (hbd : b ≤ d) :
    Set.Icc a b ∪ Set.Icc c d = Set.Icc a d ∧
    Set.Icc a b ∩ Set.Icc c d = Set.Icc c b ∧
    (c0 + c1 * (d - a)) + (c0 + c1 * (b - c))
      = (c0 + c1 * (b - a)) + (c0 + c1 * (d - c)) := by
  refine ⟨?_, ?_, by ring⟩
  · rw [Set.Icc_union_Icc' hcb (hac.trans (hcb.trans hbd)), min_eq_left hac, max_eq_right hbd]
  · rw [Set.Icc_inter_Icc, max_eq_right hac, min_eq_left hbd]
```

`Set.Icc_union_Icc'` needs $c \le b$ and $a \le d$, and it gives the interval from $\min(a, c)$ to $\max(b, d)$. `Set.Icc_inter_Icc` gives the interval from $\max(a, c)$ to $\min(b, d)$. The rules `min_eq_left` and `max_eq_right` remove the minimum and the maximum, and `ring` checks the equation of numbers. Lean and Mathlib accepted this proof on our test machine.
:::

::: solution exr:vltn-lattice
(a) $K$ lies in a ball of radius $R$, which contains at most $(2R + 1)^n$ points of $\mathbb{Z}^n$. At each point $x$ we have $\mathbf{1}_{K \cup L}(x) + \mathbf{1}_{K \cap L}(x) = \mathbf{1}_K(x) + \mathbf{1}_L(x)$. Summing over $x \in \mathbb{Z}^n$ gives @eq:vltn-valuation. A translation by $z \in \mathbb{Z}^n$ maps $\mathbb{Z}^n$ onto itself, so $N(K + z) = N(K)$.

(b) The points $\{e_1/k\}$ tend to $\{0\}$, but $N(\{e_1/k\}) = 0$ for $k \ge 2$ and $N(\{0\}) = 1$. The same points show that $N$ changes under the translation by $e_1/2$.

(c) Yes. $N(A) = \#(A \cap \mathbb{Z}^n)$ is defined for every bounded set, and the identity of indicators gives @eq:vltn-valuation on $\mathcal{U}^n$. So continuity is sufficient for an extension, but not necessary.
:::

::: solution exr:vltn-random-line
A line that meets $K$ meets $D$. By @thm:vltn-crofton with $n = 2$, $j = 0$ and $q = 1$, the lines that meet a body $C$ have the measure $c_{2,0,1} V_1(C) = (2/\pi) V_1(C)$. Since $V_1(D) = \pi R$, the probability is
$$ \frac{(2/\pi) V_1(K)}{(2/\pi) \pi R} = \frac{V_1(K)}{\pi R} . $$
A segment of length $\ell$ has $V_1 = \ell$, so the probability is $\ell/(\pi R)$. A disc of radius $R/2$ has $V_1 = \pi R/2$, so the probability is $1/2$.
:::

::: solution exr:vltn-regular-solids
With edges of length $1$, @eq:vltn-dehn gives $D_f = 6 f(\theta)$ for the tetrahedron, $0$ for the cube, $12 f(\pi - \theta) = -12 f(\theta)$ for the octahedron, $30 f(\alpha_D)$ for the dodecahedron and $30 f(\alpha_I)$ for the icosahedron, where $\theta = \arccos(1/3)$, $\alpha_D = \arccos(-1/\sqrt{5})$ and $\alpha_I = \arccos(-\sqrt{5}/3)$.

We show that $\alpha_D/\pi$ and $\alpha_I/\pi$ are irrational. Let $\beta = 2\alpha_D$, so $\cos\beta = 2 \cdot \frac15 - 1 = -\frac35$. Put $a_k = 5^k \cos(k\beta)$. Then $a_0 = 1$, $a_1 = -3$ and $a_{k+1} = -6a_k - 25a_{k-1}$, so $a_{k+1} \equiv -a_k \pmod 5$ and $5 \nmid a_k$ for $k \ge 1$. If $\beta = p\pi/q$ with $q \ge 1$, then $a_q = \pm 5^q$, a contradiction. For $\gamma = 2\alpha_I$ we get $\cos\gamma = 2 \cdot \frac59 - 1 = \frac19$. Put $b_k = 9^k \cos(k\gamma)$. Then $b_0 = b_1 = 1$ and $b_{k+1} = 2b_k - 81 b_{k-1}$, so $b_k \equiv 2^{k-1} \pmod 3$ for $k \ge 1$, and the same argument works. Now $\theta/\pi$ is irrational by @lem:vltn-arccos.

So each solid other than the cube has an angle $\alpha$ such that $\pi$ and $\alpha$ are linearly independent over $\mathbb{Q}$. As in the proof of @thm:vltn-dehn, there is an $f$ with $f(\pi) = 0$, $f(\alpha) = 1$, defined on a space $V$ that contains all angles of the pieces of a supposed cut. Then $D_f$ of the solid is not $0$, and $D_f$ of the cube is $0$. So only the cube is scissors congruent to a cube.
:::

::: solution exr:vltn-chord
The law is the motion invariant measure $\mu_1$ on lines, restricted to the lines that meet $K$. A chord $K \cap E$ is a segment or a point, and $V_1$ of it is its length. By @eq:vltn-crofton with $n = 2$ and $q = 1$, the integral of the length is $c_{2,1,2} V_2(K) = A$, and the measure of the lines that meet $K$ is $c_{2,0,1} V_1(K) = (2/\pi)(L/2) = L/\pi$. So the mean is $\pi A/L$. For a disc of radius $R$ it is $\pi \cdot \pi R^2 / (2\pi R) = \pi R/2 \approx 1.571 R$.

For two uniform points on the circle, rotate the first point to a fixed place. The angle $\Theta$ between the points is uniform in $[0, 2\pi]$, and the chord has the length $2R \sin(\Theta/2)$. Its mean is $\frac{1}{2\pi} \int_0^{2\pi} 2R \sin(t/2) \, dt = 4R/\pi \approx 1.273 R$. So "a random chord" has a meaning only with a stated law.
:::

::: solution exr:vltn-width
By @exr:vltn-diameter, $w$ is a valuation. Since $h_{K + t}(u) = h_K(u) + \langle t, u \rangle$, the terms with $t$ cancel in $w$. By @eq:cbod-metric, $|w(K) - w(K')| \le 2 d_H(K, K')$, so $w$ is continuous. Since $h_{sK} = s h_K$ for $s > 0$, $w$ is homogeneous of degree $1$.

Suppose that $w = \sum_j c_j V_j$. For $s > 0$, $\sum_j c_j V_j(K)(s^j - s) = 0$, so $c_j V_j(K) = 0$ for $j \ne 1$ and all $K$. With $K = B$ this gives $c_0 = c_2 = 0$, and $w = c_1 V_1$. But $w([0, e_1]) = 0$ and $w([0, e_2]) = 1$, while both segments have $V_1 = 1$. This is a contradiction. The assumption that fails is invariance under rotations: $w$ is invariant under translations only.
:::

::: solution exr:vltn-constants
Use $\kappa_0 = 1$, $\kappa_1 = 2$, $\kappa_2 = \pi$ and $\kappa_3 = 4\pi/3$ in @eq:vltn-kinematic. Then $c_{3jj} = c_{3j3} = 1$ for all $j$, and
$$ c_{301} = \frac{\kappa_1 \kappa_2}{3 \kappa_3} = \frac12, \qquad c_{302} = \frac{\kappa_2 \kappa_1}{3 \kappa_3} = \frac12, \qquad c_{312} = \frac{2 \kappa_2^2}{3 \kappa_3 \kappa_1} = \frac{\pi}{4} . $$
For $j = 0$: $rB$ meets $\rho sB + t$ if and only if $|t| \le r + s$, so the left side is $\frac{4\pi}{3}(r + s)^3$. By @eq:vltn-balls, $V_1(rB) = 4r$, $V_2(rB) = 2\pi r^2$ and $V_3(rB) = \frac{4\pi}{3} r^3$. The right side is
$$ \tfrac{4\pi}{3} s^3 + \tfrac12 \cdot 4r \cdot 2\pi s^2 + \tfrac12 \cdot 2\pi r^2 \cdot 4s + \tfrac{4\pi}{3} r^3 = \tfrac{4\pi}{3} (r + s)^3 . $$
For $j = 3$: for each $\rho$, @thm:fub-tonelli gives
$$ \int \operatorname{vol}(K \cap (\rho L + t)) \, dt = \int_K \int \mathbf{1}_{\rho L}(x - t) \, dt \, dx = \operatorname{vol}(K) \operatorname{vol}(L) , $$
and $\nu_+$ has mass $1$. The right side is $c_{333} V_3(K) V_3(L) = \operatorname{vol}(K) \operatorname{vol}(L)$.
:::

::: solution exr:vltn-translations
(a) Let $D^\pm = \{y : |y| \le 1, \ \pm\langle y, u \rangle \ge 0\}$, and for a polygon $P$ put
$$ \beta_P(x) = \frac{2}{\pi r^2} \big( \operatorname{area}(P \cap (x + rD^-)) - \operatorname{area}(P \cap (x + rD^+)) \big) $$
for small $r > 0$. As in @sec:vltn-dehn, near $x \in P$ the set $P$ agrees with $x + T$ for a cone $T$, and for $x \notin P$ the value is $0$. So $\beta_P(x)$ does not depend on small $r$. If $P_1, \dots, P_m$ cut $P$, the areas add up, so $\beta_P = \sum_i \beta_{P_i}$.

Fix a line $M$ orthogonal to $u$, and mark on $M$ the endpoints of $M \cap F$ for the faces $F$ of $P$. Let $s$ be an open segment between two neighbouring marks. If $s$ lies in $\partial P$, it lies in one edge $F$, and then $F \subseteq M$, so $F$ has the outer normal $u$ or $-u$. Near a point of $s$ the set $P$ is the half-plane $\{y : \langle y - x, u \rangle \le 0\}$ in the first case, so $\beta_P = 1$ on $s$, and $\beta_P = -1$ in the second case. If $s$ lies in $\operatorname{int} P$, then $\beta_P = 1 - 1 = 0$, and if $s$ misses $P$, then $\beta_P = 0$. So $\int_M \beta_P$ is the length of the edge of $P$ on $M$ with normal $u$ minus the length of the edge on $M$ with normal $-u$. Sum over the finitely many lines $M$ orthogonal to $u$ that carry an edge of $P$ or of some $P_i$:
$$ H_u(P) = \sum_M \int_M \beta_P = \sum_i \sum_M \int_M \beta_{P_i} = \sum_i H_u(P_i) . $$
(b) $H_u(P + t) = H_u(P)$, so as for $D_f$, $H_u$ is defined on polygonal sets and is equal for two sets that are scissors congruent with translations. The triangle $\operatorname{conv}\{(0, 0), (1, 0), (0, 1)\}$ has an edge of length $1$ with the normal $-e_2$, and its face for $e_2$ is a point, so $H_{-e_2} = 1$. For a square, $F(P, -u)$ is the opposite face of $F(P, u)$ and has the same length, so $H_u = 0$ for all $u$.

(c) If $P = 2c - P$, then the face for $-u$ is $2c$ minus the face for $u$, so $H_u(P) = 0$ for all $u$.
:::

::: solution exr:vltn-hadwiger-low
*Case $n = 1$.* The proper rigid motions of $\mathbb{R}$ are the translations, and the bodies are points and segments. All points have the value $c_0 = \mu(\{0\})$. Let $f(a) = \mu([0, a]) - c_0$ for $a \ge 0$. The segments $[0, a]$ and $[a, a + b]$ have the union $[0, a + b]$ and the intersection $\{a\}$, so $f(a + b) = f(a) + f(b)$. The map $a \mapsto [0, a]$ is continuous for $d_H$, so $f$ is continuous. Additivity gives $f(q) = q f(1)$ for rational $q \ge 0$, and continuity gives $f(a) = c_1 a$ with $c_1 = f(1)$. So $\mu = c_0 V_0 + c_1 V_1$.

*Case $n = 2$.* By the case $n = 1$ on the line $\mathbb{R} e_1$, there are $c_0, c_1$ such that $\psi = \mu - c_0 V_0 - c_1 V_1$ vanishes on points and segments in this line. As in the proof of @thm:vltn-hadwiger, $\psi$ is a continuous, simple valuation, invariant under proper rigid motions. For the rectangle $R(a, b) = [0, a] \times [0, b]$, the sets $R(a, b)$ and $R(a', b) + a e_1$ meet in a segment and form $R(a + a', b)$. By @prop:vltn-simple-additive, $a \mapsto \psi(R(a, b))$ is additive and continuous, so it is $a \, \psi(R(1, b))$. The same holds in $b$, so $\psi(R(a, b)) = cab$ with $c = \psi([0, 1]^2)$, and also for rotated rectangles.

A right triangle with the legs $a$ and $b$ and its image under the rotation by $\pi$ about the midpoint of the hypotenuse form a rectangle with the sides $a$ and $b$. They meet in the hypotenuse, so the triangle has $\psi = cab/2 = c \operatorname{area}$. In each triangle, the two angles that are not the largest are acute. So the altitude from the corner with the largest angle has its foot inside the opposite side, and it cuts the triangle into two right triangles. So $\psi = c \operatorname{area}$ on triangles. By @lem:vltn-triangulation and @prop:vltn-simple-additive this holds for polygons with interior points, and for the others both sides are $0$. By @thm:cbod-polytopes and continuity, $\psi = c V_2$, and $\mu = c_0 V_0 + c_1 V_1 + c V_2$.
:::

::: solution exr:vltn-sydler
(a) This is the first step in the solution of part (d) of @exr:vltn-hill.

(b) A rotation and a translation move $E$ to the plane $x_3 = 0$ and $v$ to $h e_3$ with $h = |v|$. Then the argument of (a), with the cut of $Q$ into a rectangle in place of the cut of $[0, a] \times [0, b]$, gives $Q + [0, h e_3] \sim [0, 1] \times [0, \operatorname{area} Q] \times [0, h]$.

(c) Since $v$ is not parallel to $E$, each point of $Z$ is $x + sv$ with unique $x \in Q$ and $s \in \mathbb{R}$, and $P + kv$ is the part with $k \le s \le k + 1$. Let $H = \{z : \langle z, v \rangle = a\}$ and $\tau(z) = (\langle z, v \rangle - a)/|v|^2$. Then $\tau(z + kv) = \tau(z) + k$, and $R + kv$ is the part of $Z$ with $k \le \tau \le k + 1$. So the sets $R + kv$ cover $Z$, and two of them meet only where $\tau$ is an integer. Since $\tau$ is bounded on $P$, only finitely many $P \cap (R + kv)$ are nonempty. Each is a polytope, and the union $U$ of those with interior points is closed. The others lie in finitely many planes, so $P \setminus U$ is open in $P$ with volume $0$, and as in the solution of @exr:vltn-hill, $U = P$. So these pieces cut $P$. The same argument, with the roles of $P$ and $R$ exchanged, shows that the pieces $(P - kv) \cap R = (P \cap (R + kv)) - kv$ cut $R$. So $P \sim R$. Each $z \in R$ is $y + \tau(z) v$ with $y \in Z \cap H$, so $R = (Z \cap H) + [0, v]$. Here $Z \cap H$ is the image of $Q$ under the projection along $v$ onto $H$, a convex polygon. So $R$ is a prism with $v \perp H$.

By (c), (b) and (a), each prism of volume $w$ is scissors congruent to $[0, 1]^2 \times [0, w]$, and @lem:vltn-transitive gives the claim.

(d) Jessen states this result for prisms in Section 3 [@jessen1968, page 242]. His figures show the same three steps as (a) to (c) [@jessen1968, page 243]. His Theorem 1 in Section 4 states: two elements of his group of polyhedra are equivalent if and only if they have the same volume and are equivalent modulo prisms [@jessen1968, page 243]. Here two polyhedra are equivalent if their difference lies in the subgroup generated by the differences $P - P_1 - \dots - P_k$ from cuts and $P - gP$ from motions [@jessen1968, Section 2]. Scissors congruent polyhedra are equivalent. The converse is also true, but it is a theorem of its own, which we do not prove here. Prisms have $D_f = 0$, by the remark after @prop:vltn-dehn-invariant and by (c). So Sydler's theorem reduces to the statement that polyhedra with the same Dehn invariants are equivalent modulo prisms. Volume plays no part in that statement.
:::

::: answer chk:vltn-opening

1. Let the triangle have the corners $a = (0, 0)$, $b = (4, 0)$ and $c = (1, 1)$. Step 2 cuts along the segment between the midpoints $M = (\frac12, \frac12)$ and $N = (\frac52, \frac12)$ and turns the top triangle by $\pi$ about $N$. The result is the parallelogram with the corners $(0, 0)$, $(4, 0)$, $(\frac92, \frac12)$, $(\frac12, \frac12)$. A vertical cut at $x = \frac12$ and a move of the left triangle by $(4, 0)$ give the rectangle $[\frac12, \frac92] \times [0, \frac12]$ with the sides $4$ and $\frac12$.
2. No. Cut $[0, 1]^2$ along $x_2 = \frac12$ and put the upper half to the right of the lower half. The square with the perimeter $4$ becomes $[0, 2] \times [0, \frac12]$ with the perimeter $5$.
3. $T = \operatorname{conv}\{(0, 0), (1, 1), (0, 1)\}$, $Q = \operatorname{conv}\{(0, 0), (1, 0), (1, 1)\}$ and $T + (1, 0) = \operatorname{conv}\{(1, 0), (2, 1), (1, 1)\}$. Then $Q \cup (T + (1, 0))$ is the parallelogram $P(1)$ with the corners $(0, 0)$, $(1, 0)$, $(2, 1)$, $(1, 1)$.
:::

::: answer chk:vltn-valuations

1. Each edge meets its two neighbours, and the two pairs of opposite edges are disjoint. Each triple contains an opposite pair. So $\chi = 4 - 4 = 0$.
2. No. With $K = [0, 1]^2$ and $L = [1, 2] \times [0, 1]$, the left side of @eq:vltn-valuation is $2^2 + 0 = 4$ and the right side is $1 + 1 = 2$.
3. The body $K_1$ lies in the interior of each half-space $\langle x, w_i \rangle \le h_{K_1}(w_i) + 1/k$, so Step 1 applies each time. Step 1 keeps a counterexample with $m$ members and the sum $1$. If a member became empty, there would be a counterexample with fewer than $m$ nonempty members, against the choice of $m$.
:::

::: answer chk:vltn-dehn

1. All $12$ edges have the angle $\pi/2$, and $f(\pi/2) = f(\pi)/2 = 0$. So $D_f = 0$.
2. The plane through two opposite edges cuts the cube into two prisms. The diagonals of two faces become edges of both prisms, of length $\sqrt{2}$, with the angles $\pi/2$ and $\pi/2$. They are not edges of the cube. So @prop:vltn-dehn-invariant needs $2\sqrt{2} f(\pi/2) + 2\sqrt{2} f(\pi/2) = 2\sqrt{2} f(\pi) = 0$.
3. $\cos(\pi - \theta) = -\cos\theta = -\frac13$ and $\pi - \theta \in [0, \pi]$. Adjacent faces of the octahedron with the corners $\pm e_i$ have the normals $(1, 1, 1)/\sqrt{3}$ and $(1, 1, -1)/\sqrt{3}$, with the inner product $\frac13$, so the angle is $\pi - \theta$. With edges of length $2$, $D_f = 12 \cdot 2 \cdot f(\pi - \theta) = -24 f(\theta)$.
:::

::: answer chk:vltn-klain

1. $\varphi(v_1, v_2) = |\det(v_1, v_2)| \, \mu([0, 1]^2) = 6 \mu([0, 1]^2)$, which is $0$ under the hypothesis of @thm:vltn-klain.
2. The upper edges have $\langle u_F, v \rangle > 0$: the right edge, with $u_F = e_1$, and the top edge, with $u_F = e_2$. The shadow $\pi(P)$ on the line $v^\perp$ is the segment from $(\frac12, -\frac12)$ to $(-\frac12, \frac12)$, of length $\sqrt{2}$.
3. Step 3 gives $\mu(P + [0, v]) = \mu(P)$ only when $\psi_v(\pi(P)) = 0$, and Step 2 gives this only for symmetric shadows. The example after the proof has $\psi_{e_3} = \frac34$ on a triangle. Also, $K + [0, v]$ must again be symmetric for the induction over the segments of a zonotope.
:::

::: answer chk:vltn-volume

1. The sides opposite to $(0, 0)$, $(4, 0)$ and $(0, 3)$ have the lengths $5$, $3$ and $4$. So $z = (5 \cdot (0, 0) + 3 \cdot (4, 0) + 4 \cdot (0, 3))/12 = (1, 1)$ and $\rho = 2 \cdot 6/12 = 1$. The feet are $(1, 0)$, $(0, 1)$ and $(1, 1) + \frac15 (3, 4) = (\frac85, \frac95)$.
2. $M$ is the cube without the two corner tetrahedra at $0$ and at $(1, 1, 1)$. It has the six corners $e_i$ and $e_i + e_j$, and eight triangular faces: two in the cutting planes and one in each face of the cube. It is an octahedron, symmetric under $\lambda \mapsto (1, 1, 1) - \lambda$, with the volume $1 - 2 \cdot \frac16 = \frac23$.
3. The map $x \mapsto v - x$ has the linear part $-I$ with $\det(-I) = (-1)^n$. For $n = 2$ it is a rotation, so $v - \Delta$ is a proper image of $\Delta$. For $n = 3$ it reverses the orientation, and a simplex need not have a mirror symmetry. So Step 1 cuts $\Delta$ into pieces that come in mirror pairs.
:::

::: answer chk:vltn-hadwiger

1. The constant $1$ is $1 \cdot V_0 + 0 \cdot V_1$, and the length is $0 \cdot V_0 + 1 \cdot V_1$.
2. By @thm:mixv-steiner with $s = 1$, $\operatorname{area}(K + B) = \kappa_2 V_0 + \kappa_1 V_1 + V_2 = \pi V_0 + 2V_1 + V_2$.
3. No. It is continuous, motion invariant and homogeneous of degree $2$. If it were a valuation, @cor:vltn-homogeneous would give $V_1^2 = c V_2$. A segment of length $1$ has $V_1^2 = 1$ and $V_2 = 0$.
:::

::: answer chk:vltn-kinematic

1. $2\pi(\pi + \pi) + 2\pi \cdot 2\pi = 8\pi^2$. Directly: the discs meet if and only if $|t| \le 2$, a disc of area $4\pi$, for each of the rotations of total measure $2\pi$.
2. By @eq:vltn-crofton with $n = 3$, $q = 1$ and $j = 0$, the measure is $c_{302} V_2([0, 1]^3) = \frac12 \cdot 3 = \frac32$.
3. The mean is $2\ell/(\pi d) = 4/\pi \approx 1.27$. It exceeds $1$, so it is not a probability: a needle of length $2d$ can meet two or three lines.
:::

::: answer chk:vltn-beyond

1. $K + [0, e_1]$ is the union of $K$ and the area that $K$ sweeps out when it moves by $e_1$, so $\operatorname{vol}(K + [0, e_1]) = \operatorname{vol}(K) + h_K(e_2) + h_K(-e_2)$. So $\mu_0 = 0$, $\mu_1(K) = h_K(e_2) + h_K(-e_2)$, the width in the direction $e_2$, and $\mu_2$ is the area.
2. From $\operatorname{vol}(K + t[0, e_1]) = \operatorname{vol}(K) + 2t V(K, [0, e_1])$ we get $V(K, [0, e_1]) = \frac12 \mu_1(K)$. It is $0$ for $[0, e_1]$ and $\frac12$ for $[0, e_2]$, so it is not rotation invariant. It is even, since $h_{-K}(u) = h_K(-u)$.
3. @thm:vltn-alesker gives only limits of combinations of mixed volumes, and these combinations need not be invariant under rotations. To get @thm:vltn-hadwiger one would still have to show that the invariant limits are combinations of the $V_j$, which is the content of that theorem.
:::
