---
title: Solutions
---

::: solution exr:brmk-discs
Let $a \in B(x, r)$ and $b \in B(y, s)$. Then $|a + b - x - y| \le |a - x| + |b - y| \le r + s$. Conversely, let $|z - x - y| \le r + s$ with $r + s > 0$, and put $w = z - x - y$. Then $a = x + \frac{r}{r + s} w$ and $b = y + \frac{s}{r + s} w$ lie in the two balls, and $a + b = z$. For $r = s = 0$ both sides are $\{x + y\}$. So $\operatorname{vol}(B(x, r) + B(y, s))^{1/n} = \kappa_n^{1/n} (r + s)$, which is the sum of the $n$-th roots of the two volumes.

Let $Q = [0, a]^2$. A point $z$ lies in $Q + rB$ if and only if its distance to $Q$ is at most $r$. If $z = q + rb$, the distance is at most $|rb| \le r$. Conversely, if the distance is at most $r$, then $z - q$ has norm at most $r$ for the nearest point $q \in Q$. Let $d(\tau)$ be the distance of $\tau \in \mathbb{R}$ to $[0, a]$. The distance of $z$ to $Q$ is $(d(z_1)^2 + d(z_2)^2)^{1/2}$. So $Q + rB$ is the union of $Q$, of four rectangles $a \times r$ where one of $d(z_1)$, $d(z_2)$ is $0$, and of four quarter discs of radius $r$ at the corners. These pieces meet in null sets, so
$$ \operatorname{vol}(Q + rB) = a^2 + 4ar + \pi r^2 > a^2 + 2 \sqrt{\pi} \, a r + \pi r^2 = (a + \sqrt{\pi} \, r)^2 $$
for $a, r > 0$, since $2 \sqrt{\pi} < 3.55 < 4$. The inequality is strict, and the square and the disc are not homothetic.
:::

::: solution exr:brmk-multiplicative
Let $A, B$ be nonempty and compact, with $\alpha = \operatorname{vol}(A)^{1/n}$ and $\beta = \operatorname{vol}(B)^{1/n}$. The sum $A + B$ is compact by @thm:brmk-compact, so it is measurable.

If $\alpha = 0$, take $a \in A$. Then $A + B \supseteq a + B$, so $\operatorname{vol}(A + B) \ge \operatorname{vol}(B) = (\alpha + \beta)^n$ by @prop:omeas-dilation. The case $\beta = 0$ is the same.

Let $\alpha, \beta > 0$. Put $A' = \alpha^{-1} A$ and $B' = \beta^{-1} B$. By @prop:omeas-dilation both have volume $1$, and both are compact. Let $t = \beta/(\alpha + \beta)$. Then
$$ (1 - t) A' + t B' = \frac{\alpha}{\alpha + \beta} \cdot \frac{A}{\alpha} + \frac{\beta}{\alpha + \beta} \cdot \frac{B}{\beta} = \frac{1}{\alpha + \beta} (A + B) . $$
Form 3 gives $\operatorname{vol}((1 - t) A' + t B') \ge 1^{1 - t} 1^t = 1$. By @prop:omeas-dilation, $\operatorname{vol}(A + B) = (\alpha + \beta)^n \operatorname{vol}((1 - t) A' + t B') \ge (\alpha + \beta)^n$. Take $n$-th roots.
:::

::: solution exr:brmk-square-segment
Let $u^\perp = (-\sin \theta, \cos \theta)$, and use the coordinates $(\xi, \eta)$ with $x = \xi u^\perp + \eta u$. This is a rotation, so it keeps the area (@thm:cvar-linear). A point $q + \lambda u$ with $q \in Q$ and $0 \le \lambda \le \ell$ has the same coordinate $\xi$ as $q$. So the line $\{ \xi = \xi_0 \}$ meets $Q + S$ in the set $(Q \cap \{ \xi = \xi_0 \}) + [0, \ell] u$. If $Q$ meets this line in a segment of length $L(\xi_0)$, then $Q + S$ meets it in a segment of length $L(\xi_0) + \ell$, and otherwise in the empty set. The values $\xi_0$ for which the line meets $Q$ form an interval of length $w_Q(u^\perp)$, the width of $Q$ in the direction $u^\perp$. By @thm:fub-fubini,
$$ \operatorname{vol}(Q + S) = \int L(\xi) \, d\xi + \ell \, w_Q(u^\perp) = 1 + \ell \, w_Q(u^\perp) . $$
The support function of $Q$ is $h_Q(x) = \max(x_1, 0) + \max(x_2, 0)$, so $w_Q(x) = h_Q(x) + h_Q(-x) = |x_1| + |x_2|$. This gives $1 + \ell (|\sin \theta| + |\cos \theta|)$.

Now $(|\sin \theta| + |\cos \theta|)^2 = 1 + |\sin 2\theta|$, so the area is least, $1 + \ell$, when $S$ is parallel to a side. The inequality gives only $\operatorname{vol}(Q + S)^{1/2} \ge 1 + 0$, since $\operatorname{vol}(S) = 0$. It does not see the length of $S$.
:::

::: solution exr:brmk-difference-examples
For $Q = [0, 1]^2$ the difference body is $[0, 1]^2 + [-1, 0]^2 = [-1, 1]^2$, of area $4 = 2^2 \operatorname{vol}(Q)$. This is the lower bound, and $Q$ is symmetric about $(\frac12, \frac12)$.

For the half-disc $H$ and a unit vector $u$, the point $u$ lies in $H$ if $u_2 \ge 0$, so then $h_H(u) = 1$. If $u_2 < 0$, the largest value of $\langle x, u \rangle$ on $H$ is $|u_1|$, at $(\pm 1, 0)$: for $x \in H$ we have $\langle x, u \rangle \le x_1 u_1 \le |u_1|$. Since $h_{-H}(u) = h_H(-u)$, in both cases
$$ h_{H - H}(u) = h_H(u) + h_H(-u) = 1 + |u_1| = h_B(u) + h_{[-e_1, e_1]}(u) $$
by @prop:cbod-support-rules. By @thm:cbod-support, $H - H = B + [-e_1, e_1]$, the disc with a segment of length $2$. By @exr:brmk-square-segment, with $B$ in the place of $Q$ and the width $2$ of $B$, its area is $\pi + 2 \cdot 2 = \pi + 4$. With $\operatorname{vol}(H) = \pi/2$,
$$ \frac{\operatorname{vol}(H - H)}{\operatorname{vol}(H)} = 2 + \frac{8}{\pi} \approx 4.546 , $$
which lies between $4$ and $6$. The argument of @exr:brmk-square-segment applies to each convex body in the place of $Q$.
:::

::: solution exr:brmk-ellipsoids
Let $x \in E_{a + b}$, and put $y_i = \frac{a_i}{a_i + b_i} x_i$ and $z_i = \frac{b_i}{a_i + b_i} x_i$. Then $x = y + z$, and $\sum_i y_i^2 / a_i^2 = \sum_i x_i^2 / (a_i + b_i)^2 \le 1$, so $y \in E_a$. In the same way $z \in E_b$. So $E_{a + b} \subseteq E_a + E_b$.

The set $E_a$ is the image of $B$ under the diagonal map with the entries $a_i$, so $\operatorname{vol}(E_a) = \kappa_n \prod_i a_i$ by @thm:cvar-linear. With @lem:brmk-boxes for the sides $a_i$ and $b_i$,
$$ \operatorname{vol}(E_a + E_b)^{1/n} \ge \operatorname{vol}(E_{a + b})^{1/n} = \kappa_n^{1/n} \Big( \prod_i (a_i + b_i) \Big)^{1/n} \ge \operatorname{vol}(E_a)^{1/n} + \operatorname{vol}(E_b)^{1/n} . $$

The support function of $E_a$ is $h(u) = (\sum_i a_i^2 u_i^2)^{1/2}$: the image of $B$ under a symmetric map $M$ has $h(u) = \max_{|y| \le 1} \langle y, M u \rangle = |M u|$. For $a = (2, 1)$ and $b = (1, 2)$ the sum $S = E_a + E_b$ has $h_S(e_1) = h_S(e_2) = 3$ and $h_S((1, \pm 1)/\sqrt{2}) = 2 \sqrt{5/2} = \sqrt{10}$. An ellipse is $c + M(B)$ with $M$ invertible, and $h(u) = \langle c, u \rangle + |M^T u|$. Here $S = -S$, so $c = 0$, and then $h^2$ is a quadratic form $s_{11} u_1^2 + 2 s_{12} u_1 u_2 + s_{22} u_2^2$. The four values give $s_{11} = s_{22} = 9$, then $9 + s_{12} = 10$ and $9 - s_{12} = 10$. This is impossible, so $S$ is not an ellipse.
:::

::: solution exr:brmk-cube-diagonal
For $0 \le \sigma \le 1$ the section is $\{ x \ge 0 : \sum_i x_i = \sigma \}$, the triangle with the corners $\sigma e_i$ and the side $\sigma \sqrt{2}$. Its area is $\frac{\sqrt{3}}{4} \cdot 2 \sigma^2 = \frac{\sqrt{3}}{2} \sigma^2$. For $1 \le \sigma \le 2$ we take this triangle and remove the three parts with $x_i > 1$. Each part is a translate of the triangle for $\sigma - 1$, and two of them cannot meet, since $x_i, x_j > 1$ needs $\sigma > 2$. For $2 \le \sigma \le 3$ the map $x \mapsto (1, 1, 1) - x$ gives $A(\sigma) = A(3 - \sigma)$. So
$$ A(\sigma) = \frac{\sqrt{3}}{2} \begin{cases} \sigma^2 & 0 \le \sigma \le 1 , \\ \sigma^2 - 3(\sigma - 1)^2 & 1 \le \sigma \le 2 , \\ (3 - \sigma)^2 & 2 \le \sigma \le 3 . \end{cases} $$
The largest section is the hexagon at $\sigma = \frac32$, with area $\frac{3\sqrt{3}}{4} \approx 1.299$. The plane $\sum_i x_i = \sigma$ has the height $s = \sigma/\sqrt{3}$ in the direction $u = (1, 1, 1)/\sqrt{3}$, so $\int_0^3 A \, d\sigma = \sqrt{3} \int v \, ds = \sqrt{3} \operatorname{vol}([0, 1]^3) = \sqrt{3}$. By hand: $\frac{\sqrt{3}}{2} (\frac13 + \frac43 + \frac13) = \sqrt{3}$.

The root $\sqrt{A}$ is linear on $[0, 1]$ and on $[2, 3]$. On $[1, 2]$ it is the root of the positive concave function $\frac{\sqrt{3}}{2}(-2\sigma^2 + 6\sigma - 3)$, so it is concave. At $\sigma = 1$ both pieces have the slope $(\sqrt{3}/2)^{1/2}$, and at $\sigma = 2$ the same holds by symmetry. A function that is concave on each piece and has a continuous derivative is concave, since its derivative decreases.

The program uses `SectionArea(C, u, sigma/math.Sqrt(3))` for the eight corners `C` of the cube, at $\sigma = 0, 0.1, \dots, 3$. On our test machine it printed:

```text
max error 6.66e-16
A(1.5) = 1.299038
trapezoid integral 1.732051, sqrt(3) = 1.732051
least second difference of sqrt(A) -6.66e-16
```

The second differences $2\sqrt{A(\sigma)} - \sqrt{A(\sigma - 0.1)} - \sqrt{A(\sigma + 0.1)}$ are $\ge 0$ up to rounding, as concavity needs; they are $0$ where $\sqrt{A}$ is linear. The trapezoid rule is exact here, since $A''$ has integral $0$ over $[0, 3]$ and $A$ is quadratic on each piece.
:::

::: solution exr:brmk-sum-twice
By @exr:cbod-dilates, $2K = K + K$. By @prop:cbod-support-rules, $h_K + h_L = h_{K + L} = h_{2K} = 2 h_K$, so $h_L = h_K$, and $L = K$ by @thm:cbod-support.

For $B = \{0, 1\}$ we get $[0, 1] + B = [0, 1] \cup [1, 2] = [0, 2] = 2[0, 1]$. So the result needs $L$ to be convex.
:::

::: solution exr:brmk-determinant
By the spectral theorem $P = U \Lambda U^T$ with $U$ orthogonal and $\Lambda$ diagonal with positive entries. Put $P^{1/2} = U \Lambda^{1/2} U^T$, a symmetric positive definite matrix with square $P$. The matrix $C = P^{-1/2} R P^{-1/2}$ is symmetric and positive definite, so $C = V \operatorname{diag}(d_1, \dots, d_n) V^T$ with $V$ orthogonal and all $d_i > 0$. Now $P + R = P^{1/2} (I + C) P^{1/2}$ and $R = P^{1/2} C P^{1/2}$, so
$$ \det(P + R) = \det(P) \prod_i (1 + d_i) , \qquad \det(R) = \det(P) \prod_i d_i . $$
By @lem:brmk-boxes for the sides $1, \dots, 1$ and $d_1, \dots, d_n$,
$$ \Big( \prod_i (1 + d_i) \Big)^{1/n} \ge 1 + \Big( \prod_i d_i \Big)^{1/n} . $$
Multiply by $\det(P)^{1/n}$. Equality holds if and only if $(1, \dots, 1) = \lambda d$, so if all $d_i$ are equal to some $\mu > 0$. Then $C = \mu I$ and $R = \mu P$.

The ellipsoid $E_P = \{ \langle P^{-1} x, x \rangle \le 1 \}$ is $P^{1/2} B$, with $h_{E_P}(u) = |P^{1/2} u| = \langle P u, u \rangle^{1/2}$ and the volume $\kappa_n \det(P)^{1/2}$. Since $(\alpha + \beta)^{1/2} \le \alpha^{1/2} + \beta^{1/2}$, we get $h_{E_{P + R}} \le h_{E_P} + h_{E_R}$, so $E_{P + R} \subseteq E_P + E_R$ (@prop:cbod-support-rules). The inequality bounds the volume of the larger set $E_P + E_R$ from below. It says nothing about the smaller set $E_{P + R}$, so it gives no bound for $\det(P + R)$.
:::

::: solution exr:brmk-lean-boxes
On paper. For intervals, $[a + c, b + d] \subseteq [a, b] + [c, d]$: for $z$ in the left side, $x = \min(b, z - c)$ lies in $[a, b]$ and $z - x = \max(z - b, c)$ lies in $[c, d]$. So the volume of the sum is at least $(b + d) - (a + c) = (b - a) + (d - c)$. For boxes, the proof of @lem:brmk-boxes applies the inequality of the means to the numbers $a_i/(a_i + b_i)$ and to the numbers $b_i/(a_i + b_i)$, with the weights $1/n$, and adds the two bounds.

```lean
import Mathlib
open MeasureTheory Pointwise

theorem g26_brmk_intervals {a b c d : ℝ} (hab : a ≤ b) (hcd : c ≤ d) :
    volume (Set.Icc a b) + volume (Set.Icc c d) ≤ volume (Set.Icc a b + Set.Icc c d) := by
  have hsub : Set.Icc (a + c) (b + d) ⊆ Set.Icc a b + Set.Icc c d := by
    rintro z ⟨hz1, hz2⟩
    refine ⟨min b (z - c), ⟨le_min hab (by linarith), min_le_left _ _⟩,
      z - min b (z - c), ⟨?_, ?_⟩, by ring⟩
    · have := min_le_right b (z - c); linarith
    · rcases min_choice b (z - c) with h | h <;> rw [h] <;> linarith
  calc volume (Set.Icc a b) + volume (Set.Icc c d)
      = volume (Set.Icc (a + c) (b + d)) := by
        rw [Real.volume_Icc, Real.volume_Icc, Real.volume_Icc,
          ← ENNReal.ofReal_add (by linarith) (by linarith)]
        congr 1; ring
    _ ≤ _ := measure_mono hsub

theorem g26_brmk_boxes {n : ℕ} (hn : 0 < n) (a b : Fin n → ℝ)
    (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i) :
    (∏ i, a i) ^ (1 / n : ℝ) + (∏ i, b i) ^ (1 / n : ℝ)
      ≤ (∏ i, (a i + b i)) ^ (1 / n : ℝ) := by
  have hab : ∀ i, 0 < a i + b i := fun i => add_pos (ha i) (hb i)
  have hw : ∑ _i : Fin n, (1 / n : ℝ) = 1 := by
    simp [Finset.sum_const, Finset.card_univ]
    field_simp
  have amgm : ∀ z : Fin n → ℝ, (∀ i, 0 ≤ z i) →
      (∏ i, z i) ^ (1 / n : ℝ) ≤ ∑ i, (1 / n : ℝ) * z i := by
    intro z hz
    rw [← Real.finsetProd_rpow _ _ (fun i _ => hz i)]
    exact Real.geom_mean_le_arith_mean_weighted Finset.univ (fun _ => 1 / n) z
      (fun _ _ => by positivity) hw (fun i _ => hz i)
  have hP : 0 < (∏ i, (a i + b i)) ^ (1 / n : ℝ) :=
    Real.rpow_pos_of_pos (Finset.prod_pos fun i _ => hab i) _
  have key : ∀ c : Fin n → ℝ, (∀ i, 0 < c i) →
      (∏ i, c i) ^ (1 / n : ℝ) / (∏ i, (a i + b i)) ^ (1 / n : ℝ)
        ≤ ∑ i, (1 / n : ℝ) * (c i / (a i + b i)) := by
    intro c hc
    rw [← Real.div_rpow (Finset.prod_nonneg fun i _ => (hc i).le)
      (Finset.prod_nonneg fun i _ => (hab i).le), ← Finset.prod_div_distrib]
    exact amgm _ fun i => div_nonneg (hc i).le (hab i).le
  have hsum : ∑ i, (1 / n : ℝ) * (a i / (a i + b i))
      + ∑ i, (1 / n : ℝ) * (b i / (a i + b i)) = 1 := by
    rw [← Finset.sum_add_distrib]
    calc ∑ i, ((1 / n : ℝ) * (a i / (a i + b i)) + (1 / n : ℝ) * (b i / (a i + b i)))
        = ∑ _i : Fin n, (1 / n : ℝ) := Finset.sum_congr rfl fun i _ => by
          rw [← mul_add, ← add_div, div_self (hab i).ne', mul_one]
      _ = 1 := hw
  have h1 := key a ha
  have h2 := key b hb
  rw [div_le_iff₀ hP] at h1 h2
  nlinarith
```

In the first theorem, `hsub` is the inclusion of intervals, and `measure_mono` turns it into the bound. The `calc` step computes the three lengths with `Real.volume_Icc`. In the second theorem, `amgm` is the inequality of the means with the weights $1/n$, `key` applies it to the quotients $c_i/(a_i + b_i)$, and `hsum` adds the two weighted sums to $1$.
:::

::: solution exr:brmk-square-overlap
The overlap is $Q \cap (Q + x) = \prod_{i = 1}^2 [\max(0, x_i), \min(1, 1 + x_i)]$, and each factor has the length $1 - |x_i|$ for $|x_i| \le 1$. So $f(x) = (1 - |x_1|)(1 - |x_2|)$ on $[-1, 1]^2 = Q - Q$. By @thm:fub-fubini, $\int f = \big( \int_{-1}^1 (1 - |\tau|) \, d\tau \big)^2 = 1 = \operatorname{vol}(Q)^2$.

For numbers $\alpha, \beta, \alpha', \beta' \ge 0$ we have $\sqrt{(\alpha + \alpha')(\beta + \beta')} \ge \sqrt{\alpha \beta} + \sqrt{\alpha' \beta'}$: after squaring, this is $\alpha \beta' + \alpha' \beta \ge 2 \sqrt{\alpha \beta' \alpha' \beta}$, the inequality of the means. The functions $1 - |x_1|$ and $1 - |x_2|$ are concave and $\ge 0$ on $Q - Q$. For $x, y \in Q - Q$ and $0 \le t \le 1$ take $\alpha = (1 - t)(1 - |x_1|)$, $\beta = (1 - t)(1 - |x_2|)$, $\alpha' = t(1 - |y_1|)$ and $\beta' = t(1 - |y_2|)$. Concavity and this inequality give
$$ \sqrt{f((1 - t)x + ty)} \ge \sqrt{(\alpha + \alpha')(\beta + \beta')} \ge (1 - t) \sqrt{f(x)} + t \sqrt{f(y)} . $$
So $\sqrt{f}$ is concave.

Step 2 of the proof of @thm:brmk-rogers-shephard gives $f \ge (1 - s)^2$ on $s(Q - Q) = [-s, s]^2$. With $s = \max(|x_1|, |x_2|)$ this is $(1 - |x_1|)(1 - |x_2|) \ge (1 - s)^2$, with equality only where $|x_1| = |x_2|$. The lower bound has the integral $\operatorname{vol}(Q - Q)/\binom{4}{2} = \frac46$, less than $\int f = 1$. So $\operatorname{vol}(Q - Q) = 4 < 6$.
:::

::: solution exr:brmk-symmetric-section
Write $K_s$ for the section at the height $s$, as a set in $u^\perp$. Since $K = -K$, we have $K_{-s} = -K_s$, so $v(-s) = v(s)$ and $[a, b] = [-b, b]$. Let $r = v^{1/(n-1)}$. By @thm:brmk-sections, $r(0) \ge \frac12 (r(s) + r(-s)) = r(s)$. Let $r(s_0) = r(0)$ with $0 < s_0 \le b$. On $[0, s_0]$ the concave function $r$ lies above its chord, which is the constant $r(0)$, and $r \le r(0)$. So $r = r(0)$ on $[0, s_0]$, and on $[-s_0, s_0]$ by symmetry.

Let $c = v(0) > 0$, and let $-s_0 \le s < s' \le s_0$ and $s'' = \frac12 (s + s')$. The sets $K_s$ and $K_{s'}$ are compact and convex in $u^\perp$, and they have interior points there, since their volume $c$ is positive. Since $K$ is convex, $\frac12 (K_s + K_{s'}) \subseteq K_{s''}$. Form 2 of @cor:brmk-measurable in $u^\perp$ gives
$$ c^{1/(n-1)} = \operatorname{vol}_{n-1}(K_{s''})^{1/(n-1)} \ge \operatorname{vol}_{n-1}\big( \tfrac12 (K_s + K_{s'}) \big)^{1/(n-1)} \ge c^{1/(n-1)} . $$
So equality holds, and @thm:brmk-equality in $u^\perp$ gives $K_{s'} = \lambda K_s + x$ with $\lambda > 0$. Equal volumes give $\lambda = 1$.

Let $K = \{ x \in \mathbb{R}^3 : |x_1| \le 1, \ |x_2| \le 1, \ |x_1| + |x_3| \le 2, \ |x_2| + |x_3| \le 2 \}$, a cube with a pyramid on its top and on its bottom face. It is an intersection of closed half-spaces and bounded, so it is a convex body, and $K = -K$. For $u = e_3$ the section at the height $s$ is the square $|x_1|, |x_2| \le \min(1, 2 - |s|)$, for $|s| \le 2$. So $v = 4$ on $[-1, 1]$, and $v(s) = 4(2 - |s|)^2 < 4$ for $1 < |s| \le 2$, and $K$ is not a cylinder.
:::

::: solution exr:brmk-difference-lower
By @exr:cbod-dilates and @prop:omeas-dilation, $\operatorname{vol}(\frac12 (K - K)) = 2^{-n} \operatorname{vol}(K - K)$, and $\operatorname{vol}(-K) = \operatorname{vol}(K)$. Form 2 of @cor:brmk-measurable with $t = \frac12$ gives
$$ \operatorname{vol}\big( \tfrac12 K + \tfrac12 (-K) \big)^{1/n} \ge \tfrac12 \operatorname{vol}(K)^{1/n} + \tfrac12 \operatorname{vol}(-K)^{1/n} = \operatorname{vol}(K)^{1/n} , $$
which is $\operatorname{vol}(K - K) \ge 2^n \operatorname{vol}(K)$. Equality holds exactly when equality holds here. The bodies $K$ and $-K$ have interior points, so by @thm:brmk-equality this happens if and only if $-K = \lambda K + x$ with $\lambda > 0$. Then equal volumes give $\lambda = 1$, so $-K = K + x$, and $K = 2c - K$ with $c = -x/2$. Conversely, if $K = 2c - K$, then $K - K = K + K - 2c = 2K - 2c$ by @exr:cbod-dilates, with the volume $2^n \operatorname{vol}(K)$.
:::

::: solution exr:brmk-difference-set
If $A$ is compact and nonempty, so is $-A$, and $A - A = A + (-A)$ is compact by @thm:brmk-compact, so it is measurable. The same theorem with $n = 1$ and @prop:omeas-dilation give $\operatorname{vol}(A - A) \ge \operatorname{vol}(A) + \operatorname{vol}(-A) = 2m$. For $A$ empty, both sides are $0$.

Let $A$ be open. Then $A - A = \bigcup_{a \in A} (A - a)$ is a union of open sets, so it is open and measurable. Let $\varepsilon > 0$. By inner regularity (@thm:omeas-regularity) there is a compact $C \subseteq A$ with $\operatorname{vol}(C) > m - \varepsilon$. Then $C - C \subseteq A - A$, and the compact case gives $\operatorname{vol}(A - A) \ge 2(m - \varepsilon)$. Let $\varepsilon \to 0$.

For $A = [0, \frac12] \cup [2, \frac52]$ we get $A - A = [-\frac52, -\frac32] \cup [-\frac12, \frac12] \cup [\frac32, \frac52]$, of measure $3$.
:::

::: solution exr:brmk-grunbaum-cones
For $n \ge 2$ we use the notation of the proof of @thm:brmk-grunbaum, with $c = 0$.

*Only the half-space through $c$.* Let $H = \{ \langle x, u \rangle \ge \beta \}$ with $\beta < 0$. If $\beta \le a$, then $K \cap H = K$. Otherwise $\operatorname{vol}(K \cap H) = V_+ + \int_\beta^0 v > V_+$, since $v > 0$ on $(a, b)$. In both cases the part is larger than $V_+ \ge (n/(n + 1))^n V$, so equality needs $\beta = 0$.

*Equality forces a cone.* Let $\beta = 0$ and $V_+ = (n/(n + 1))^n V$. The end of the proof gives $V_+ = \int_0^\gamma w \ge \int_m^\gamma w$, where $w > 0$ on $(a', \gamma)$ and $m \ge 0$. Equality needs $m = 0$. Then $0 = \int_a^b s \, v \le m V = 0$, so both inequalities with the factors $s - s^*$ and $s - a'$ are equalities. Their integrands are $\le 0$, so they vanish almost everywhere. So $R^{n-1} = G^{n-1}$ almost everywhere on $[0, \infty)$ and $R^{n-1} = G_-^{n-1}$ almost everywhere on $(-\infty, 0]$. If $b < \gamma$, then $R = 0 < G$ on $(b, \gamma)$, which is impossible. So $b = \gamma$, and in the same way $a = a'$. Both $r$ and $g$ are continuous on $[a, b]$, so $r = g$ there. So $r$ is linear with $r(b) = 0$, that is, $v(s) = v(a) \big( (b - s)/(b - a) \big)^{n-1}$, with $v(a) > 0$.

Let $F = K_a$, the section at the height $a$, and let $p \in K$ with $\langle p, u \rangle = b$. The cone $C = \operatorname{conv}(F \cup \{p\})$ lies in $K$. Its section at the height $s$ is $\frac{b - s}{b - a} F + \frac{s - a}{b - a} p$, of volume $v(a) ((b - s)/(b - a))^{n-1} = v(s)$. So $\operatorname{vol}(C) = \operatorname{vol}(K)$ by @eq:brmk-cavalieri. If $y \in K \setminus C$, then a ball $B(y, \delta)$ misses the compact set $C$. The hull of $y$ and a ball in the interior of $K$ lies in $K$, and it meets $B(y, \delta)$ in a set of positive volume, so $\operatorname{vol}(K \setminus C) > 0$. This is impossible, so $K = C$.

*Cones give equality.* Let $K = \operatorname{conv}(F \cup \{p\})$ as in the exercise, with $a = -h_K(-u)$ and $b = h_K(u)$. As above, $v(s) = v(a) ((b - s)/(b - a))^{n-1}$, and $v(a) > 0$ since $K$ has interior points. With $\tau = b - s$, the centroid has the height $b - \frac{n}{n + 1} (b - a)$, by the computation at the end of the proof. The part above it is $(n/(n + 1))^n$ of the volume.
:::

::: solution exr:brmk-triangle-centroid
An affine bijection $x \mapsto Mx + z$ maps the centroid to the centroid. By @thm:cvar-linear it multiplies all areas by $|\det M|$, so it keeps the ratios of areas. Each triangle is an affine image of $T = \operatorname{conv}\{0, e_1, e_2\}$, with any corner sent to any corner. The centroid of $T$ is $g = (\frac13, \frac13)$.

A line through the interior point $g$ meets the boundary of $T$ in two points. They lie on two sides, which share a corner. After an affine map this corner is $0$, and the points are $(p, 0)$ and $(0, q)$ with $0 < p, q \le 1$. The line $x_1/p + x_2/q = 1$ passes through $g$ if and only if $1/p + 1/q = 3$. Then $1/p = 3 - 1/q \le 2$, so $p \in [\frac12, 1]$ and $q = p/(3p - 1)$. The corner piece $\operatorname{conv}\{0, (p, 0), (0, q)\}$ has the part $pq$ of the area $\frac12$, and
$$ \phi(p) = pq = \frac{p^2}{3p - 1} , \qquad \phi'(p) = \frac{p (3p - 2)}{(3p - 1)^2} . $$
So $\phi$ decreases on $[\frac12, \frac23]$ and increases on $[\frac23, 1]$, with $\phi(\frac12) = \phi(1) = \frac12$ and $\phi(\frac23) = \frac49$. The corner piece has a part in $[\frac49, \frac12]$, and the other piece a part in $[\frac12, \frac59]$. So the smaller part has between $\frac49$ and $\frac12$ of the area.

The value $\frac49$ needs $p = q = \frac23$, the line parallel to the third side. The value $\frac12$ needs $p = 1$ or $q = 1$, a line through a corner: a median.
:::

::: solution exr:brmk-concavity-exponent
Let $\phi(t) = \operatorname{vol}((1 - t) K + t L)^{1/n}$. For $t, t' \in [0, 1]$ and $0 \le \theta \le 1$ put $t'' = (1 - \theta) t + \theta t'$. By @exr:cbod-dilates, since $K$ and $L$ are convex,
$$ (1 - \theta) \big( (1 - t) K + t L \big) + \theta \big( (1 - t') K + t' L \big) = (1 - t'') K + t'' L . $$
Form 2 of @cor:brmk-measurable gives $\phi(t'') \ge (1 - \theta) \phi(t) + \theta \phi(t')$, so $\phi$ is concave and $\ge 0$. For $0 < p \le 1/n$ the function $y \mapsto y^{pn}$ is concave and increasing on $[0, \infty)$. So
$$ \phi(t'')^{pn} \ge \big( (1 - \theta) \phi(t) + \theta \phi(t') \big)^{pn} \ge (1 - \theta) \phi(t)^{pn} + \theta \phi(t')^{pn} , $$
and $\phi^{pn} = \operatorname{vol}(\cdots)^p$ is concave.

Let $p > 1/n$, $0 \le \varepsilon < 1$, $Q = [0, 1]^n$, $K = \varepsilon Q$ and $L = Q$. By @exr:cbod-dilates, $(1 - t) \varepsilon Q + t Q = (\varepsilon + t (1 - \varepsilon)) Q$, so $\operatorname{vol}(\cdots)^p = (\varepsilon + t(1 - \varepsilon))^{np}$. Since $np > 1$, this is a strictly convex function of $t$, and so it is not concave. At $t = \frac12$ it is less than the mean of its values at $0$ and $1$. For $\varepsilon = 0$ the body $K$ is the point $\{0\}$, and for $\varepsilon > 0$ both bodies have interior points.
:::

::: solution exr:brmk-mean-sections
Let $[a, b]$ be the interval of the heights of $K$, so $b - a = h_K(u) + h_K(-u) = w$. By @eq:brmk-cavalieri, $\operatorname{vol}(K) = \int_a^b v \le M w$. The section at the height $s$, moved by $-su$, lies in $K | u^\perp$, so $M \le \operatorname{vol}_{n-1}(K | u^\perp)$.

By @thm:brmk-sections the function $v$ is continuous on $[a, b]$, so $v(s_0) = M$ for some $s_0 \in [a, b]$. The concave function $r = v^{1/(n-1)}$ satisfies $r \ge 0$. On $[a, s_0]$ it lies above the chord from $(a, r(a))$ to $(s_0, r(s_0))$, and so $r(s) \ge \frac{s - a}{s_0 - a} M^{1/(n-1)}$ there. In the same way $r(s) \ge \frac{b - s}{b - s_0} M^{1/(n-1)}$ on $[s_0, b]$. So
$$ \begin{aligned} \operatorname{vol}(K) &\ge M \int_a^{s_0} \Big( \frac{s - a}{s_0 - a} \Big)^{n-1} ds + M \int_{s_0}^b \Big( \frac{b - s}{b - s_0} \Big)^{n-1} ds \\ &= \frac{M (s_0 - a)}{n} + \frac{M (b - s_0)}{n} = \frac{M w}{n} , \end{aligned} $$
where an integral over an interval of length $0$ is $0$.

A cylinder $F \times [0, w]$ over an $(n - 1)$-dimensional convex body $F$ has $v = \operatorname{vol}_{n-1}(F) = M$ on $[0, w]$, so $\operatorname{vol}(K) = M w$. The cone of @exr:brmk-grunbaum-cones has $v(s) = M ((b - s)/w)^{n-1}$, so $\operatorname{vol}(K) = M w / n$.
:::

::: solution exr:brmk-simplex-difference
Let $V = \operatorname{vol}(K)$ and $f(x) = \operatorname{vol}(K \cap (K + x))$, as in the proof of @thm:brmk-rogers-shephard. Part 2 is proved in full below. That only simplices give equality is not proved here. The statement is in [@kuperberg2008, proof of Corollary 1.8], which attributes it to Rogers and Shephard [@rogersshephard1957], and in [@abardiasaoringomez2017, (3)].

*Part 1.* A point $y$ lies in $T \cap (T + x)$ if and only if $y \ge 0$, $y - x \ge 0$, $\sum_i y_i \le 1$ and $\sum_i (y_i - x_i) \le 1$, with the inequalities between vectors taken in each coordinate. The first two conditions say $y \ge x^+$, where $x^+_i = \max(x_i, 0)$. Put $z = y - x^+ \ge 0$. With $x^-_i = \max(-x_i, 0)$ we have $\sum_i x_i = \sum_i x^+_i - \sum_i x^-_i$, so the other two conditions say
$$ \sum_i z_i \le \min\Big( 1 - \sum_i x^+_i , \ 1 - \sum_i x^-_i \Big) = 1 - p(x) . $$
So $T \cap (T + x) = x^+ + (1 - p(x)) T$ if $p(x) \le 1$, and it is empty if $p(x) > 1$. Thus $T - T = \{ p \le 1 \}$. Since $p(sx) = s \, p(x)$ for $s \ge 0$, we get $s(T - T) = \{ p \le s \}$ and $f(x) = (1 - p(x))^n V$ on $T - T$.

Let $0 \le \tau < V$ and $s(\tau) = 1 - (\tau/V)^{1/n}$. Then $\{ f > \tau \} = \{ p < s(\tau) \}$, the increasing union of the sets $s(T - T)$ with $s < s(\tau)$. By @prop:omeas-dilation and @thm:salg-continuity its volume is $s(\tau)^n \operatorname{vol}(T - T)$. So in step 4 of the proof of @thm:brmk-rogers-shephard the inequality is an equality, and $V^2 = V \operatorname{vol}(T - T) \binom{2n}{n}^{-1}$. Each simplex is $MT + z$ with $M$ invertible, and $(MT + z) - (MT + z) = M(T - T)$. By @thm:cvar-linear both volumes get the factor $|\det M|$, so each simplex gives equality.

*Part 2.* For $x \in \mathbb{R}^n$ let $q(x) = \min\{ s \ge 0 : x \in sD \}$. The body $D = -D$ has interior points, so it contains a ball about $0$, and $q$ is finite. The minimum exists since $D$ is closed. If $x \in sD$ and $y \in s'D$, then $(1 - t)x + ty \in ((1 - t)s + ts')D$ by @exr:cbod-dilates. So $q$ is convex, and it is continuous by @thm:cbod-lipschitz. Put $g = V (1 - q)^n$ on $D = \{ q \le 1 \}$ and $g = 0$ outside $D$.

Step 2 of the proof gives $f \ge g$. The set $\{ g > \tau \}$ is $\{ q < s(\tau) \}$, the increasing union of the sets $sD$ with $s < s(\tau)$. So the computation of part 1 gives $\int g = V \operatorname{vol}(D) \binom{2n}{n}^{-1}$. Under equality this is $V^2 = \int f$ by step 3. So $f - g \ge 0$ has the integral $0$, and $f = g$ almost everywhere. On the interior of $D$ the function $f^{1/n}$ is concave by step 1, so $f$ is continuous there by @thm:cbod-lipschitz, and so is $g$. Two continuous functions that agree almost everywhere on an open set agree everywhere on it, since a point where they differ has a neighbourhood where they differ. So $f = g$ on the interior of $D$.

Let $x$ be an interior point of $D$ and $s = q(x)$. Then $(1 + \delta)x \in D$ for some $\delta > 0$, so $s < 1$, and $K' = K \cap (K + x)$ has the volume $V(1 - s)^n > 0$. So the convex body $K'$ has interior points. For $0 < \theta < 1$, step 1 with the points $0$ and $x$ gives $(1 - \theta) K + \theta K' \subseteq K \cap (K + \theta x)$, and $q(\theta x) = \theta s$. Form 2 of @cor:brmk-measurable gives
$$ \begin{aligned} (1 - \theta s) V^{1/n} &= (1 - \theta) V^{1/n} + \theta (1 - s) V^{1/n} \\ &\le \operatorname{vol}\big( (1 - \theta) K + \theta K' \big)^{1/n} \le f(\theta x)^{1/n} = (1 - \theta s) V^{1/n} . \end{aligned} $$
So equality holds in form 2, and @thm:brmk-equality gives $K' = \lambda K + z$ with $\lambda > 0$. The volumes give $\lambda = 1 - s$.

The step from part 2 to "$K$ is a simplex" is not taken here.
:::

::: answer chk:brmk-opening

1. $A + B = [0, 3] \times [0, 3]$, with area $9$. Its root is $3$, more than $\sqrt{2} + \sqrt{2} \approx 2.83$.
2. $\{0, 1, 2\} + [0, 1] = [0, 3]$, of length $3$, while the parts have the lengths $0$ and $1$.
3. If $A = \emptyset$, then $A + B = \emptyset$, and the inequality would say $0 \ge \operatorname{vol}(B)^{1/n}$, false for each $B$ of positive volume.
:::

::: answer chk:brmk-inequality

1. The volumes are $8$ and $8$, and the sum has the sides $3, 3, 10$ and the volume $90$. Then $90^{1/3} \approx 4.48 \ge 2 + 2 = 4$.
2. $A + B = [0, 2] \times [0, 1]$, with volume $2$. Form 1: $\sqrt{2} \ge 1 + 0$. Form 3: $\frac12 A + \frac12 B = [0, 1] \times [0, \frac12]$ has the volume $\frac12 \ge 1^{1/2} \cdot 0^{1/2} = 0$.
3. Then $0 < \theta < 1$, and each of $A^+$ and $A^-$ has at most $p - 1$ boxes. Without this, one side could keep all boxes of $A$, and the induction would not make progress.
:::

::: answer chk:brmk-sections

1. The section at the height $s \in [-1, 1]$ is a disc of radius $\sqrt{1 - s^2}$, so $v(s) = \pi (1 - s^2)$. Its root $\sqrt{\pi} \sqrt{1 - s^2}$ is a half circle, which is concave.
2. The centroid is $(\frac12, \frac12)$, and the square is symmetric about it. The reflection in the centroid exchanges the two parts, so each line through the centroid cuts off exactly $\frac12$.
3. The cone has the base radius $r(0)$ at the height $0$, and $\gamma = n V_+ / r(0)^{n-1}$ needs $r(0) > 0$. The centroid is an interior point, so $a < 0 < b$ and $r(0) > 0$.
:::

::: answer chk:brmk-equality

1. $\frac12 K + \frac12 L = [0, \frac32]^2$, so the left side is $\frac32$. The right side is $\frac12 \cdot 1 + \frac12 \cdot 2 = \frac32$. Equality holds, and $L = 2K$.
2. $v = 1$ on $[0, 1]$, so $F(\beta) = \beta$, $k(\tau) = \tau$ and $k' = 1 = 1/v(k)$. Then $\int_0^1 k = \frac12$, the last coordinate of the centroid.
3. The scaling to volume $1$ needs positive volume. @lem:brmk-match needs $v > 0$ on $(a, b)$, which @thm:brmk-sections gives for bodies with interior points, so that $k$ has the derivative $1/v(k)$.
:::

::: answer chk:brmk-content

1. $K + sL = [0, 1 + s] \times [0, 1]$, with area $1 + s$. So $D(K, L) = 1$, while @eq:brmk-first gives only $D(K, L) \ge 2 \cdot 1 \cdot 0 = 0$.
2. $A + sB = sB$, so the quotient is $\kappa_n s^{n-1}$. For $n \ge 2$ it tends to $0$, so $\mathcal{M}(A) = 0$. For $n = 1$ it is $\kappa_1 = 2$, the length of $[-1, 1]$.
3. A segment has volume $0$ in the plane, so the bound says only $\mathcal{M} \ge 0$. In fact $\operatorname{vol}(S + sB) = 2 \ell s + \pi s^2$ for a segment of length $\ell$, and $\mathcal{M}(S) = 2\ell$.
:::

::: answer chk:brmk-difference

1. $K \cap (K + x) = [\max(0, x), \min(1, 1 + x)]$, so $f(x) = 1 - |x|$ for $|x| \le 1$ and $0$ otherwise. Then $\int f = 1 = \operatorname{vol}(K)^2$.
2. For $K = [\alpha, \beta]$, $K - K = [-(\beta - \alpha), \beta - \alpha]$ has the length $2(\beta - \alpha) = \binom{2}{1} \operatorname{vol}(K)$. So equality holds for $n = 1$.
3. The recursion gives $J(1, 1) = \frac12 J(2, 0) = \frac12 \cdot \frac13 = \frac16$, and $\int_0^1 \sigma (1 - \sigma) \, d\sigma = \frac12 - \frac13 = \frac16$. Both agree with $\frac{1! \, 1!}{3!}$.
:::

::: answer chk:brmk-stability

1. Here $\lambda = 1$, and $x_0 = 0$ gives an empty symmetric difference, so $A = 0$. Also $\sigma = 1$, and $E + F = (0, 2)^2$ gives $\beta = 2/(1 + 1) - 1 = 0$.
2. Both areas are $m$, so $\lambda = \sigma = 1$. The sum is $(0, 1 + m)^2$, so $\beta = (1 + m)/(2\sqrt{m}) - 1$. A translate of $F$ meets $E$ in at most a unit square, with equality at $x_0 = 0$, so $A = (2m - 2)/m$. For $m \to \infty$ we get $\beta \to \infty$ and $A \to 2$. For $m = 4$ these are $\frac14$ and $\frac32$, as in @ex:brmk-stability-rectangles.
3. Let $f$, $g$, $h$ be the indicator functions of $A$, $B$ and $(1 - t)A + tB$. If $x \in A$ and $y \in B$, then $(1 - t)x + ty \in (1 - t)A + tB$, so $h = 1 = f(x)^{1 - t} g(y)^t$ there. Otherwise $f(x) = 0$ or $g(y) = 0$, and since $0 < t < 1$ the right side is $0 \le h$. The conclusion is $\operatorname{vol}((1 - t)A + tB) \ge \operatorname{vol}(A)^{1 - t} \operatorname{vol}(B)^t$.
:::
