---
title: Solutions
---

## Check yourself

::: answer chk:hors-horseshoe
1. $(\frac14, \frac12) \in V_0$, so $f(\frac14, \frac12) = (\frac34, \frac16)$. $(\frac56, \frac13) \in V_1$, so $f(\frac56, \frac13) = (3 - \frac52, 1 - \frac19) = (\frac12, \frac89)$. The point $(\frac14, \frac12)$ has no preimage in $S$, since $\frac12$ lies in neither $[0, \frac13]$ nor $[\frac23, 1]$.
2. $T(\frac14) = \frac34$ and $T(\frac34) = \frac34$, so the orbit of $\frac14$ stays in $[0, \frac13] \cup [\frac23, 1]$ and $\frac14 \in C$. So $(\frac14, \frac14) \in \Lambda$, while $(\frac14, \frac12)$ and $(\frac12, \frac14)$ are not in $\Lambda$, because $\frac12 \notin C$.
3. The conditions are $x \in C_2$ and $y \in C_1$, so the area is $\frac49 \cdot \frac23 = \frac{8}{27}$.
:::

::: answer chk:hors-coding
1. The fixed point $(\frac34, \frac34)$ lies in $V_1$ at all times, so its code is $\ldots 111 \ldots$. The point $(\frac{3}{10}, \frac{9}{10})$ lies in $V_0$ and its image $(\frac{9}{10}, \frac{3}{10})$ in $V_1$, so its code is $\ldots 0101 \ldots$ with $s_0 = 0$ and $s_1 = 1$.
2. The code repeats $001$, so $s_0 s_1 = 00$, and $s_{-2} s_{-1} = s_1 s_2 = 01$. The square is in the left column and the top row, and indeed $\frac{3}{28} < \frac19$ and $\frac{27}{28} > \frac89$.
3. $\Lambda$ is homeomorphic to $\Sigma_2^{\mathbb{Z}}$, which is uncountable, while the periodic points are countable: there are $2^n$ of period $n$ for each $n$.
:::

::: answer chk:hors-hyperbolic-sets
1. At $(0, 0)$ the derivative is the diagonal matrix with the entries $3$ and $\frac13$. Take $E^s$ the $y$-axis and $E^u$ the $x$-axis, $C = 1$ and $\lambda = \frac13$.
2. No. The derivative is the diagonal matrix with the entries $2$ and $1$ at every point. The vector $e_2 = (0, 1)$ is fixed by every $Df^n$, so conditions 2 and 3 fail for it. Part 1 of @thm:hors-hyperbolic would put $e_2$ in both $E^s_p$ and $E^u_p$, so no splitting exists.
3. $A(2, 1) = (5, 3)$ and $A(1, 1) = (3, 2)$. A linear map sends the cone spanned by two vectors onto the cone spanned by their images.
:::

::: answer chk:hors-properties
1. $[p, q] = (x_p, y_q) = (0, \frac{2}{27})$ and $[q, p] = (\frac{1}{27}, 0)$. The numbers $\frac{1}{27} = 0.001$ and $\frac{2}{27} = 0.002$ in base $3$ use only the digits $0$ and $2$, so they lie in $C$, and both points lie in $C \times C = \Lambda$. Also $\lVert p - q \rVert = \frac{2}{27} < \frac13$.
2. The symbols $s_0, \ldots, s_5$ fix $x$ to an interval of $C_6$, of length $3^{-6}$, and $s_{-1}, \ldots, s_{-5}$ fix $y$ to an interval of $C_5$, of length $3^{-5}$. So $\lVert p - q \rVert \le 3^{-5}$. The points $f^6(p)$ and $f^6(q)$ lie in different strips $V_0$ and $V_1$, whose first coordinates differ by at least $\frac13$.
3. Any $c < 1$, since $d(s, t) \le c < 1$ already gives $d(h(s), h(t)) < 1$ with $h$ the identity.
:::

::: answer chk:hors-henon
1. $H(1, 1) = (1 - 2 + 1, \frac12) = (0, \frac12)$, and $L(0, \frac12) = (0, 2)$. Also $L(1, 1) = (2, 4)$ and $F(2, 4) = (2 - 4 + 2, 2) = (0, 2)$.
2. $\beta = 1.3$, and the threshold is $\frac14 (5 + 2\sqrt5)\, 1.69 = 4.00198$. At $a = 6$, $R = (1.3 + \sqrt{25.69})/2 = 3.18427$ and $m = \sqrt{6 - 1.3 \cdot 3.18427} = 1.36399$.
3. At $a = 4$, $R = 2.75297$ and $m = 0.64895 < 0.65 = \beta/2$. So $\theta = \beta/(2m) > 1$, and $T_s$ need not be a contraction.
:::

::: answer chk:hors-smale-birkhoff
1. $D_0 = \{ \lvert x \rvert \le 0.2/27 \}$, about $\lvert x \rvert \le 0.0074$, and $D_1 = \{ x \in [0.0889, 0.1333] \}$, both with $y \in [-0.2, 1.2]$. Then $F(D_0) = [-0.2, 0.2] \times [-0.0074, 0.0444]$ and $F(D_1) = [-0.2, 0.2] \times [0.9778, 1.1333]$.
2. $27x = x$ and $y/27 = y$ give $(0, 0)$, the saddle $p$ itself.
3. $2^{-n} \cdot 1.2 \le 0.2$ means $2^n \ge 6$, so $n = 3$.
:::

::: answer chk:hors-flows
1. $2^7 - 2 = 126$ points of prime period $7$, in $18$ closed orbits; $2^8 - 2^4 = 240$ points of prime period $8$, in $30$ closed orbits.
2. The orbits with the codes $001$ and $011$, through $(\frac{3}{28}, \frac{27}{28})$ and $(\frac{3}{13}, \frac{9}{13})$.
3. For $1$ and $-2 \pm i$, $\rho = 2 > \lambda = 1$, so the proposition does not apply. For $2$ and $-1 \pm i$, $\rho = 1 < 2 = \lambda$, and it applies.
:::

## Exercises

::: solution exr:hors-itinerary
1. $p \in V_0$, so $f(p) = (0.3, 0.26667)$; this is again in $V_0$, so $f^2(p) = (0.9, 0.08889)$; this is in $V_1$, so $f^3(p) = (0.3, 0.97037)$. The point $p$ lies in $H_1$, so $f^{-1}(p) = (1 - \frac{0.1}{3}, 3 - 2.4) = (0.96667, 0.6)$. Its second coordinate $0.6$ lies in the middle third, so it is not in $H_0 \cup H_1$ and has no preimage in $S$.
2. $x = 0.1 \in V_0$ and $y = 0.8 \in H_1$, so $p$ is in the box labelled $10$. The symbols are $s_{-1} = 1$, $s_0 = 0$, $s_1 = 0$, $s_2 = 1$ and $s_3 = 0$.
3. The first coordinates are $0.1, 0.3, 0.9, 0.3, 0.9, \ldots$, all in $[0, \frac13] \cup [\frac23, 1]$. From $k = 1$ on, $f^k(p)$ and the point $f^{k-1}(\frac{3}{10}, \frac{9}{10})$ have the same first coordinate and lie in the same strips, so the distance of their second coordinates shrinks by the factor $3$ at each step.
:::

::: solution exr:hors-henon-inverse
1. $H(H^{-1}(x, y)) = (1 - a y^2/b^2 + x - 1 + a y^2/b^2, \ b \cdot y/b) = (x, y)$, and $H^{-1}(H(x, y)) = (bx/b, \ 1 - a x^2 + y - 1 + a b^2 x^2/b^2) = (x, y)$.
2. Both $L(H(x, y))$ and $F(L(x, y))$ equal $(a - a^2 x^2 + a y, \ a x)$. Applying $L \circ H = F \circ L$ to $H^{-1}(z)$ gives $L(z) = F(L(H^{-1}(z)))$, so $L \circ H^{-1} = F^{-1} \circ L$.
3. $H(0, 0) = (1, 0)$, $H^2(0, 0) = (1 - 1.4, 0.3) = (-0.4, 0.3)$ and $H^{-1}(0, 0) = (0, -1)$.
:::

::: solution exr:hors-henon-fixed
1. $y = bx$ and $x = 1 - a x^2 + bx$ give $a x^2 + (1 - b) x - 1 = 0$. For $a \ne 0$ it has real roots exactly when $(1 - b)^2 + 4a \ge 0$; for $a = 0$ there is the root $1/(1 - b)$ when $b \ne 1$.
2. $x = (-0.7 \pm \sqrt{6.09})/2.8$, so $x = 0.63135$ or $x = -1.13135$, and the fixed points are $(0.6314, 0.1894)$, the point $p_+$ of @ex:hgr-henon, and $(-1.1314, -0.3394)$.
3. $u = w$ and $u = a - u^2 + bu$ give $u^2 + (1 - b) u - a = 0$. For $a = 5$ and $b = 0.3$ the roots are $u = (-0.7 \pm \sqrt{20.49})/2$, that is $1.91329$ and $-2.61329$.
:::

::: solution exr:hors-period-two
1. The bar marks the block that repeats from the place $0$ on. The points with $f^2(p) = p$ are the fixed points $(0, 0)$ and $(\frac34, \frac34)$, with the codes $\overline{0}$ and $\overline{1}$. The other two are $(\frac{3}{10}, \frac{9}{10})$ and $(\frac{9}{10}, \frac{3}{10})$, with the codes $\overline{01}$ and $\overline{10}$.
2. $2^4 = 16$ points. Those of period $1$ or $2$ are the $4$ points of part 1, so $12$ have the prime period $4$, in $3$ orbits, with the blocks $0001$, $0011$ and $0111$.
3. $x$ solves $T_1(T_0(T_0(T_0(x)))) = 3 - 81x = x$, so $x = \frac{3}{82}$, and $y$ solves $T_0(T_0(T_0(T_1(y)))) = 81 - 81y = y$, so $y = \frac{81}{82}$. The orbit is $(\frac{3}{82}, \frac{81}{82}) \mapsto (\frac{9}{82}, \frac{27}{82}) \mapsto (\frac{27}{82}, \frac{9}{82}) \mapsto (\frac{81}{82}, \frac{3}{82}) \mapsto (\frac{3}{82}, \frac{81}{82})$.
:::

::: solution exr:hors-linear-dimension
1. The first coordinate follows $x \mapsto 4x$ on $[0, \frac14]$ and $x \mapsto 4 - 4x$ on $[\frac34, 1]$, and under $f^{-1}$ the second coordinate follows $y \mapsto 5y$ on $[0, \frac15]$ and $y \mapsto 5 - 5y$ on $[\frac45, 1]$. The proof of @prop:hors-product-cantor carries over, with $C'$ and $C''$ in place of $C$.
2. $\log 2 / \log 4 = 0.5$ and $\log 2 / \log 5 = 0.43068$, with the sum $0.93068$.
3. The proofs of @lem:hors-tent-itinerary and @thm:hors-horseshoe-conjugacy use only that each branch is an affine map of its strip onto $[0, 1]$ with slope of modulus greater than $1$, as in @exr:hors-two-branches.
:::

::: solution exr:hors-cat-cones
1. $A = \begin{pmatrix} F_3 & F_2 \\ F_2 & F_1 \end{pmatrix}$, and $A^{n+1} = A^n A$ has the first row $(2F_{2n+1} + F_{2n}, F_{2n+1} + F_{2n}) = (F_{2n+3}, F_{2n+2})$ and the second row $(F_{2n+2}, F_{2n+1})$ in the same way. The edges of $A^n C$ are the columns, with the slopes $F_{2n}/F_{2n+1}$ and $F_{2n-1}/F_{2n}$, and $F_{k-1}/F_k \to S$.
2. For $v_1, v_2 \ge 0$, $\lVert A v \rVert = 3 v_1 + 2 v_2 \ge 2 (v_1 + v_2)$. For $v_1 \ge 0 \ge v_2$, $A^{-1} v = (v_1 - v_2, \ 2 v_2 - v_1)$ has the signs $\ge 0$ and $\le 0$, and $\lVert A^{-1} v \rVert = 2 v_1 + 3 \lvert v_2 \rvert \ge 2 \lVert v \rVert$.
3. The quadrants play the parts of $C^u$ and $C^s$, and $\mu = 2$. The proof of @prop:hors-cones, with these cones and the norm of part 2, gives the splitting with $\lambda = \frac12$ in this norm.
:::

::: solution exr:hors-jacobian
1. $DH = \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix}$ has the determinant $-b$, and $DF = \begin{pmatrix} -2u & b \\ 1 & 0 \end{pmatrix}$ too.
2. The shoelace formula gives the area $1.48139$. Since $H$ multiplies areas by $0.3$, the area of $H^5(Q)$ is $1.48139 \cdot 0.3^5 = 0.0036$.
3. For $b > 0$ the determinant is negative. The derivative maps a positively ordered pair of edges of a small square to a negatively ordered one, so the image of the square is traversed the other way round.
:::

::: solution exr:hors-henon-period-two
1. With $u_{-1} = u_1$ the recurrence reads $u_1 = a - u_0^2 + b u_1$ and $u_0 = a - u_1^2 + b u_0$. Subtracting gives $(u_1 - u_0)(1 - b) = (u_1 - u_0)(u_1 + u_0)$, so $u_0 + u_1 = 1 - b$ when $u_0 \ne u_1$. Adding gives $(1 - b)^2 = 2a - (u_0^2 + u_1^2) = 2a - (1 - b)^2 + 2 u_0 u_1$, so $u_0 u_1 = (1 - b)^2 - a$. Two different real roots exist exactly when $(1 - b)^2 - 4((1 - b)^2 - a) > 0$, that is $4a > 3(1 - b)^2$. Conversely, such a pair satisfies both equations.
2. $u^2 - 0.7u - 4.51 = 0$ gives $2.50232$ and $-1.80232$. With $u_0 = -1.80232$ and $u_1 = 2.50232$ this is the orbit of the code $01$ in Section 9.5.
3. $u^2 - 0.7u - 0.91 = 0$ gives $1.36612$ and $-0.66612$, and $x = u/a$ gives $0.97580$ and $-0.47580$. The points are $(0.97580, -0.14274)$ and $(-0.47580, 0.29274)$, and $H$ maps each to the other.
:::

::: solution exr:hors-henon-expansive
1. Let $z \ne z'$ in $\Lambda_F$. By @thm:hors-henon their codes differ, at some place $k$. Then the first coordinates $u_k$ and $u'_k$ of $F^k(z)$ and $F^k(z')$ have opposite signs and moduli at least $m$, so $\lVert F^k(z) - F^k(z') \rVert \ge 2m > c$.
2. $2m = 2.12394$ for $a = 5$ and $2m = 4.45336$ for $a = 10$.
3. All points of $\Lambda_F$ lie in $Q$, whose points are at most $2R$ apart in the max norm, so no two images are more than $2R$ apart.
:::

::: solution exr:hors-model
1. $2^{-n} \cdot 1.2 \le 0.2$ gives $n = 3$ and $M = 4$. Then $D_0 = \{ \lvert x \rvert \le 0.0125 \}$ and $D_1 = \{ 0.1 \le x \le 0.15 \}$ inside $D = [-0.2, 0.2] \times [-0.2, 1.2]$, and $F(D_0) = [-0.2, 0.2] \times [-0.0125, 0.075]$, $F(D_1) = [-0.2, 0.2] \times [0.975, 1.15]$.
2. $8x - 1 = x$ and $\frac18 y + 1 = y$ give $(\frac17, \frac87)$. Its orbit under $f$ is $(\frac17, \frac87) \mapsto (\frac27, \frac47) \mapsto (\frac47, \frac27) \mapsto (\frac87, \frac17) \mapsto (\frac17, \frac87)$, of period $4$.
3. With $z_0 \in D_0$ and $z_1 = F(z_0) \in D_1$: $8 \cdot 16 x_0 - 1 = x_0$ gives $x_0 = \frac{1}{127}$, and $y_0 = \frac18 \cdot \frac{y_0}{16} + 1$ gives $y_0 = \frac{128}{127}$. So $z_0 = (\frac{1}{127}, \frac{128}{127})$ and $z_1 = (\frac{16}{127}, \frac{8}{127})$.
:::

::: solution exr:hors-compute
1. `Orbit` returns
$$ \begin{gathered} (-2.74903, -1.70164, 1.27972, 2.85183) \quad \text{for } 0011 , \\ (-2.04250, 1.65198, 1.65822, 2.74590) \quad \text{for } 0111 , \\ (-2.85366, -2.32300, -1.25241, 2.73458) \quad \text{for } 0001 , \end{gathered} $$
with residuals below $10^{-15}$.
2. `Periodic` returns $2^n$ for every $n \le 12$, up to $4096$, and $2^n$ for $b = -0.3$ and $n \le 4$.
3. $74847$ boxes with $4$ codes for $n = 1$, $6433$ boxes with $16$ codes for $n = 2$, and $1755$ boxes with $64$ codes for $n = 3$, none undecided. For $a = 4$, below the threshold $4.0020$, `Orbit` returns the error `ErrSmall`.
:::

::: solution exr:hors-lean
```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-- Hénon's map `H(x, y) = (1 - a x² + y, b x)`. -/
noncomputable def henon (a b : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (1 - a * p.1 ^ 2 + p.2, b * p.1)

/-- The candidate inverse `(x, y) ↦ (y / b, x - 1 + a y² / b²)`. -/
noncomputable def henonInv (a b : ℝ) (p : ℝ × ℝ) : ℝ × ℝ :=
  (p.2 / b, p.1 - 1 + a * p.2 ^ 2 / b ^ 2)

theorem henon_henonInv (a b : ℝ) (hb : b ≠ 0) (p : ℝ × ℝ) :
    henon a b (henonInv a b p) = p := by
  obtain ⟨x, y⟩ := p
  simp only [henon, henonInv, Prod.mk.injEq]
  constructor
  · field_simp
    ring
  · field_simp

theorem henonInv_henon (a b : ℝ) (hb : b ≠ 0) (p : ℝ × ℝ) :
    henonInv a b (henon a b p) = p := by
  obtain ⟨x, y⟩ := p
  simp only [henon, henonInv, Prod.mk.injEq]
  constructor
  · field_simp
  · field_simp
    ring
```

The pair is split into its two coordinates by `Prod.mk.injEq`. In each coordinate `field_simp` clears the denominators $b$ and $b^2$, using `hb`, and `ring` closes what is left. The file was checked against Mathlib.
:::

::: solution exr:hors-two-branches
1. $K = \bigcap_n K_n$, where $K_n$ is the set of the points whose first $n$ iterates stay in $I_0 \cup I_1$. Each $K_n$ is closed, so $K$ is compact. By induction $K_n$ is a union of $2^n$ intervals of length at most $\kappa^{-n} \lvert I \rvert$, so $K$ contains no interval.
2. The proof of @lem:hors-tent-itinerary works word for word, with the branch $g_{w_0}$ in place of the branch of $T$, and the intervals of $K_n$ in place of those of $C_n$.
3. In the model the maps $X$ and $Y$ are of this kind, so the points whose $F$-orbits stay in $D_0 \cup D_1$ form $C_X \times C_Y$, and the code is a conjugacy as in @thm:hors-horseshoe-conjugacy.
:::

::: solution exr:hors-cones
Let $L_n(p) = Df^{-n}(f^n(p))\, C^s$. Condition (S) at $f^{n+1}(p)$ gives $L_{n+1}(p) \subset L_n(p)$. Each $L_n(p)$ is a closed union of lines in $C^s$, each of which meets $\{ v_2 = 1 \}$ in one point, so $E^s_p = \bigcap_n L_n(p)$ contains a line. For $v \in E^s_p$, $Df^n(p) v \in C^s$, and (S) applied $n$ times gives $\lvert v_2 \rvert \ge \mu^n \lvert (Df^n(p) v)_2 \rvert$, so $\lVert Df^n(p) v \rVert \le \mu^{-n} \lVert v \rVert$. If $E^s_p$ held two independent vectors, linearity would give $Df^n(p) w \to 0$ for every $w$, in particular for $e_1 = (1, 0) \in C^u$, while (U) gives $\lVert Df^n(p) e_1 \rVert \ge \mu^n$. Finally $Df(p) L_n(p) = L_{n-1}(f(p))$, so $Df(p) E^s_p = E^s_{f(p)}$.
:::

::: solution exr:hors-henon-bound
1. Both orbits lie in $Q$, so $e_k \le 2R$. For $\lvert k \rvert \le n$ the signs $\epsilon_k$ agree, and as in the proof of @thm:hors-henon, $e_k \le (e_{k+1} + \lvert b \rvert e_{k-1})/(2m) \le \theta \max(e_{k-1}, e_{k+1})$.
2. Let $\Phi$ map a sequence $x$ to $\Phi(x)_k = \theta \max(x_{k-1}, x_{k+1})$ for $\lvert k \rvert \le n$ and $\Phi(x)_k = 2R$ otherwise. It keeps order, $e \le \Phi(e)$, and $e \le x^0$ for the constant sequence $x^0 = 2R$. So $e \le \Phi^j(x^0)$ for all $j$. By induction on $j$, $\Phi^j(x^0)_k = 2R\theta^{\min(j, n + 1 - \lvert k \rvert)}$, so $e_k \le 2R \theta^{n + 1 - \lvert k \rvert}$. In particular $e_0 \le 2R\theta^{n+1}$ and $e_{-1} \le 2R\theta^n$.
3. Let $z_j \in \Lambda_F$ with $h(z_j) \to h(z)$. For each $n$ the codes of $z_j$ and $z$ agree at the places $\lvert k \rvert \le n$ for large $j$, and then $\lVert z_j - z \rVert \le 2R\theta^n$. So $z_j \to z$, and $h^{-1}$ is continuous. Codes with given symbols $s_{-n}, \ldots, s_{n-1}$ agree at the places $\lvert k \rvert \le n - 1$, so the set has the diameter at most $2R\theta^{n-1}$. For $a = 5$ and $b = 0.3$ this is $5.957 \cdot 0.612^{n-1}$, since $2R = 5.957$ and $\theta = 0.612$.
:::

::: solution exr:hors-hyperbolic-limit
Let $v, w \in K_n(p)$ have the first coordinate $1$. Their difference $d = (0, d_2)$ lies in $C^s$, so (S) gives $\lVert Df^{-n}(p) d \rVert \ge \mu^n \lvert d_2 \rvert$. On the other hand $Df^{-n}(p) v$ and $Df^{-n}(p) w$ lie in $C^u$, and (U) gives $\lVert Df^{-n}(p) v \rVert \le \mu^{-n}$, as in @eq:hors-cone-bound, and the same for $w$. So $\lvert d_2 \rvert \le 2\mu^{-2n}$.

For $v \in C^u$ with $v \ne 0$, the vector $Df^n(f^{-n}(p)) v$ lies in $K_n(p)$, and so does $E^u_p$. So the slopes of the line through $Df^n(f^{-n}(p)) v$ and of $E^u_p$ differ by at most $2\mu^{-2n}$, a geometric rate. Take $v = e_1$. For fixed $n$, the slope $\sigma_n(p)$ of $Df^n(f^{-n}(p)) e_1$ is continuous in $p$, since $f^{-n}$ and $Df^n$ are continuous. The slopes $\sigma_n$ converge to the slope of $E^u_p$ uniformly in $p$, and a uniform limit of continuous functions is continuous.
:::

::: solution exr:hors-smale-source
Smale follows a square forward and backward, as in @fig:hors-opening and @fig:hors-nested. The points that stay for all time lie in nested intersections of strips, and each is named by the sequence of strips it visits, which turns the map into a shift. A transverse homoclinic point gives, near its orbit, an iterate that maps a thin rectangle across itself in this way, as in Section 9.6. So the iterate has an invariant Cantor set on which it is a shift, and the diffeomorphism has infinitely many periodic points, near the homoclinic orbit [@smale1965].
:::

::: solution exr:hors-henon-source
Hénon's map $(x, y) \mapsto (1 + y - a x^2, b x)$ is @eq:hors-henon, and his values $a = 1.4$ and $b = 0.3$ are those of @fig:hors-henon-attractor. A program that maps the four edges of the quadrilateral checks that their images lie inside it, as the figure program does with a margin of $0.0007$. Hénon magnified a small box about the fixed point several times. At each scale he saw a few parallel curves that split into further groups of curves, the structure of a Cantor set of curves [@henon1976].
:::
