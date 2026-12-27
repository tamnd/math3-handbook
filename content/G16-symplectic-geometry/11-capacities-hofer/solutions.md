---
title: Solutions
---

## Check yourself

::: answer chk:hofr-opening
1. The derivative of $z \mapsto \lambda z$ is $\lambda$ times the identity of $\mathbb{R}^{2n}$, and its determinant is $\lambda^{2n}$. The disc in the plane of $z_1$ goes to a disc with the radius multiplied by $\lambda$, so its area is multiplied by $\lambda^2$.
2. The map $z \mapsto (\sqrt{a_1/\pi}\,z_1, \sqrt{a_2/\pi}\,z_2)$ takes $B^4(1)$ onto $E(a_1, a_2)$, with the determinant $a_1a_2/\pi^2$. So $\operatorname{vol} E(a_1, a_2) = \frac12 a_1a_2$. Both ellipsoids give $\frac12 \cdot 24\pi^2 = 12\pi^2$.
3. The shear is $\varphi_k(q, p) = (q + \frac1k\sin kp, p)$, with the derivative @eq:hofr-shear-derivative. The distance is $\frac1k|\sin kp| \le \frac1k$, with equality where $\sin kp = \pm1$. The derivative is the identity where $\cos kp = 0$, which are the same points.
:::

::: answer chk:hofr-capacities
1. By @prop:hofr-ellipsoid every capacity gives $\min(3, 5, 2) = 2$. So $w_G = c_Z = 2$.
2. The point $0$ lies in $B^{2n}(r)$ for each $r > 0$, so $c(\{0\}) \le \pi r^2$ for each $r$.
3. The set is $\{ \pi|z_1|^2/3 + \pi|z_2|^2/12 < 1 \} = E(3, 12)$. So its capacity is $3$.
:::

::: answer chk:hofr-hofer-zehnder
1. Near the circle $X_H = g'(\pi|z|^2)X_{\pi|z|^2} = -\frac12X_{\pi|z|^2}$. The flow of $\pi|z|^2$ is $e^{-2\pi it}z$, so the flow of $H$ is $e^{\pi it}z$. The least period is $2$.
2. By @thm:hofr-hz, $c_{HZ}(B^2(1)) = \pi$ and $c_{HZ}(B^2(2)) = 4\pi$. Since $B^2(1) \subseteq B^2(2)$, monotonicity gives $\pi \le 4\pi$, and the opposite inequality fails.
3. Condition 3 fails. The value $0$ is not taken, so $H$ is not $0$ on any open set. Conditions 1, 2 and 4 hold, because $X_H = 0$.
:::

::: answer chk:hofr-orbits
1. $X_F = X_{\pi|z|^2}$, and the flow is $e^{-2\pi it}z$. Each level $t > -1$ is the sphere $\pi|z|^2 = 1 + t$. All of its orbits are closed, with the least period $1$. The level $t = -1$ is the point $0$, a critical point.
2. In the step that every level is nonempty. The image $F(U)$ is open and closed in $(-e, e)$, and $0 \in F(U)$ shows that it is not empty. So $F(U) = (-e, e)$, and $H = m$ on a nonempty open set.
3. $i_Z\omega_0 = \frac12\sum_j (q_j\,dp_j - p_j\,dq_j)$, so $L_Z\omega_0 = d\,i_Z\omega_0 = \omega_0$. The tangent plane $z + T_zS$ misses $0$, so $-z \notin T_zS$. Hence $Z(z) = \frac12z$ is transversal to $S$.
:::

::: answer chk:hofr-rigidity
1. $A^*\omega_0 = 2 \cdot \frac12\,dq_1 \wedge dp_1 + dq_2 \wedge dp_2 = \omega_0$. So $A$ is symplectic, and $w_L(A(B^4(1))) = w_L(B^4(1)) = \pi$.
2. At a point $(x, y)$ with $x, y \in M_-$ the form $\omega \oplus \omega$ pulls back to $-\omega_x - \omega_y$, which is minus the form. So there is no contradiction.
3. No. Uniform convergence of linear maps on the unit ball is convergence of the matrices. The condition $A_k^TJA_k = J$ passes to the limit $A$, so $(\det A)^2 = 1$.
:::

::: answer chk:hofr-norm
1. $dH_t = dF$ on $M$, so $X_{H_t} = X_F$, and the flows agree. Also $\operatorname{osc} H_t = \operatorname{osc} F$ for each $t$.
2. For $k \ge 1$ use the product rule $k - 1$ times. For $k < 0$ use $\varphi^k = (\varphi^{-1})^{|k|}$ and $\lVert \varphi^{-1} \rVert = \lVert \varphi \rVert$. For $k = 0$ use $\lVert \mathrm{id} \rVert = 0$.
3. $\widehat F = -1$ outside a compact set, so it does not vanish outside a compact set. But @sec:hflw-time requires this of a Hamiltonian.
:::

::: answer chk:hofr-energy
1. Let $\delta_\lambda(z) = \lambda z$. Then $\delta_\lambda^*\omega_0 = \lambda^2\omega_0$, and the argument of @eq:hflw-transport gives that $\delta_\lambda\varphi_H^t\delta_\lambda^{-1}$ is the flow of $\lambda^2H_t \circ \delta_\lambda^{-1}$. If $\varphi_H$ displaces $A$, then this map displaces $\lambda A$. So $e(\lambda A) \le \lambda^2e(A)$, and $\lambda^{-1}$ gives the opposite inequality. Hence $e(\lambda A) = \lambda^2e(A)$.
2. The points with $p_1 = 0$. They move by $f'(0) = 2r_1 = 2 + 2\eta$.
3. Then $t' - t$ lies in $(-2\ell, 2\ell)$. A multiple of $\ell$ in this interval is $-\ell$, $0$ or $\ell$.
:::

::: answer chk:hofr-staircase
1. $N(1, 4) = (0, 1, 2, 3, 4, 4, 5, \dots)$. For $4 \le a \le 5$ the list $N(1, a)$ starts with $0, 1, 2, 3, 4, a$. So $N_5(1, a)/N_5(1, 1) = a/2$.
2. $\tau^2 = \tau + 1$, so $\tau^4 = 3\tau + 2$ and $\frac13(\tau^4 + 1) = \tau + 1 = \tau^2$. The quotient $g_{n+1}/g_n$ tends to the larger root $\tau^2$ of $x^2 - 3x + 1$. So $a_\infty = \tau^4$.
3. Yes, both sides give $2$. No: the slope is $1$ on the left and $0$ on the right.
:::

::: answer chk:hofr-viterbo
1. $w_G(\overline{B^{2n}(r)}) \ge \pi r^2$, and the volume bound gives $\le$. So $w_G^n = (\pi r^2)^n = n!\operatorname{vol}$.
2. $c_{EHZ}(\overline{P(1, 1)}) = 1$ by @prop:hofr-ellipsoid, and the volume is $1 \cdot 1$. The quotient is $\frac12$, so it obeys the conjecture.
3. $h_T(1, 0) = \max_k \cos(-\frac{\pi}{2} + \frac{2\pi k}{5}) = \cos\frac{\pi}{10} = 0.95106$, at the vertex $w_1$.
:::

## Exercises

::: solution exr:hofr-square
A rotation of the plane is symplectic, so we may assume that the sides of $Q$ are parallel to the axes. Then $Q$ is the region between two constant functions on an interval. By @lem:hofr-graph-region there is a symplectomorphism $\beta$ of $Q$ onto the disc $D$ of area $3$. Then $\beta \times \mathrm{id}$ maps $Q \times \mathbb{R}^{2n-2}$ onto $Z(R)$ with $\pi R^2 = 3$, and its inverse maps back. So $c(Q \times \mathbb{R}^{2n-2}) = c(Z(R)) = 3$ for each capacity.
:::

::: solution exr:hofr-bounded
If $A \subseteq B^{2n}(R)$, then $c(A) \le c(B^{2n}(R)) = \pi R^2$. The cylinder $Z(1)$ is unbounded and open, and $c(Z(1)) = \pi$.
:::

::: solution exr:hofr-volume-root
Let $f(A) = (n!\operatorname{vol}(A))^{1/n}$. A symplectic embedding $\varphi$ has $\det d\varphi = 1$ and is injective, so $\operatorname{vol}\varphi(A) = \operatorname{vol}(A)$. Hence $A \subseteq \varphi^{-1}(B)$ gives $f(A) \le f(B)$. Since $\operatorname{vol}(\lambda A) = \lambda^{2n}\operatorname{vol}(A)$, we have $f(\lambda A) = \lambda^2f(A)$. The ball gives $f(B^{2n}(1)) = (n!\,\pi^n/n!)^{1/n} = \pi$. But $Z(1)$ has an infinite volume for $n \ge 2$, so $f(Z(1)) = \infty \ne \pi$.
:::

::: solution exr:hofr-ech-five
$N(1, 5) = (0, 1, 2, 3, 4, 5, 5, \dots)$, so $N_5(1, 5) = 5$, while $N_5(1, 1) = 2$. By @eq:hofr-ech, $s(5) \ge \frac52 > 2.3$. An embedding into $E(2.3, 2.3)$ would give $s(5) \le 2.3$.
:::

::: solution exr:hofr-symp-invariance
A map $\varphi$ displaces $\psi(A)$ exactly if $\psi^{-1}\varphi\psi$ displaces $A$. By @thm:hflw-ham-group the map $\psi^{-1}\varphi\psi$ lies in $\operatorname{Ham}(\mathbb{R}^{2n})$, and by @prop:hofr-norm-rules it has the norm $\lVert \varphi \rVert$. So the two infima in @eq:hofr-energy run over the same numbers.
:::

::: solution exr:hofr-twist
*Approximation.* Choose smooth functions $\theta_k$ on $[0, \infty)$ with $\theta_k(\rho) = \log\rho$ for $\rho \ge \frac1k$ and $\theta_k$ constant near $0$. Let $\varphi_k(z) = z\,e^{i\theta_k(|z|)}$. It is smooth, because $\theta_k(|z|)$ is constant near $0$. With $u = \frac12|z|^2$ and the angle $\theta$, the form is $du \wedge d\theta$, and $\varphi_k$ is $(u, \theta) \mapsto (u, \theta + \theta_k(\sqrt{2u}))$. This keeps $du \wedge d\theta$, and near $0$ it is a rotation. So $\varphi_k$ is a symplectic diffeomorphism, with the inverse $z\,e^{-i\theta_k(|z|)}$. Also $\varphi_k = \varphi$ for $|z| \ge \frac1k$, and $|\varphi_k(z) - \varphi(z)| \le 2|z| < \frac2k$ for $|z| < \frac1k$.

*Homeomorphism.* $\varphi$ is continuous away from $0$, and $|\varphi(z)| = |z|$ gives continuity at $0$. The inverse $z\,e^{-i\log|z|}$ is continuous for the same reason.

*Not differentiable.* If $d\varphi_0 = A$, then $\varphi(\rho)/\rho \to A(1)$ for real $\rho \to 0^+$. But $\varphi(\rho)/\rho = e^{i\log\rho}$ turns around the circle infinitely often and has no limit.
:::

::: solution exr:hofr-slab
Let $L > 0$. The rectangle $R_L = (-1, 1) \times (-L, L)$ in the plane of $(q_1, p_1)$ has the area $4L$. By @lem:hofr-graph-region there is a symplectomorphism $\beta$ of the disc $D(r)$ with $\pi r^2 = 4L$ onto $R_L$. The map $\beta \times \mathrm{id}$ is defined on $D(r) \times \mathbb{R}^{2n-2} \supseteq B^{2n}(r)$, and it maps into the slab. So $w_G \ge 4L$ for each $L$.
:::

::: solution exr:hofr-commutator
Write $\varphi\psi\varphi^{-1}\psi^{-1} = \varphi \cdot (\psi\varphi^{-1}\psi^{-1})$. By @prop:hofr-norm-rules the second factor has the norm $\lVert \varphi^{-1} \rVert = \lVert \varphi \rVert$. So the product rule gives $2\lVert \varphi \rVert$. In the same way $(\varphi\psi\varphi^{-1}) \cdot \psi^{-1}$ gives $2\lVert \psi \rVert$.
:::

::: solution exr:hofr-polydisc-energy
By @eq:hofr-ellipsoid-chain, $B^{2n}(r) \subseteq P(a)$ with $\pi r^2 = \min_j a_j$. So $w_G(P(a)) \ge \min_j a_j$, and @thm:hofr-energy-capacity gives the lower bound. For the upper bound let $a_1$ be the smallest, after a permutation of the pairs and @exr:hofr-symp-invariance. Let $\pi r^2 = a_1$, and let $|z'| < R'$ on $P(a)$. Repeat the proof of @prop:hofr-displace-ball with $\chi_4 = 1$ for $|z'| \le R'$. The orbit of a point with $|q_1| < \sqrt{r^2 - p_1^2}$ is the same shear, and it leaves $P(a)$. So $e(P(a)) \le \pi(r + \eta)^2$ for each $\eta > 0$.
:::

::: solution exr:hofr-thirteen
The terms of $N(1, \frac{13}{2})$ below $13$ are the integers $0, \dots, 12$ and the numbers $6.5, 7.5, \dots, 12.5$. These are $13 + 7 = 20$ terms, $N_0$ to $N_{19}$. The next term is $13$, so $N_{20}(1, \frac{13}{2}) = 13$. In $N(1, 1)$ the values $d \le 4$ fill $N_0$ to $N_{14}$, and $d = 5$ fills $N_{15}$ to $N_{20}$. So $N_{20}(1, 1) = 5$, and @eq:hofr-ech gives $s(\frac{13}{2}) \ge \frac{13}{5}$. Since $\frac{13}{2} = b_2$, @thm:hofr-staircase gives equality.
:::

::: solution exr:hofr-hz-surface-levels
$X_F = (8p, -2q)$, so $q'' = 8p' = -16q$. Every orbit with $F = t > 0$ is an ellipse with the period $\frac{2\pi}{4} = \frac{\pi}{2}$. This agrees with the derivative of the enclosed area $\frac{\pi t}{2}$ in $t$. For $F - 1$ and $e = \frac12$, the set $\{ \frac12 \le F \le \frac32 \}$ is a compact annulus without critical points, and the level $F = 1$ is not empty. The open annulus is bounded, so its capacity is finite by @prop:hofr-hz-monotone and @thm:hofr-hz. The theorem gives a dense set of levels with closed orbits, and here all levels have them.
:::

::: solution exr:hofr-volume-limit
Let $x \in \mathbb{R}^m$, and let $B$ be a ball with the center $x$ and the radius $\rho$. The change of variables gives $\operatorname{vol}\varphi_k(B) = \operatorname{vol} B$.

*$\operatorname{vol} B \le \operatorname{vol}\varphi(B)$.* Let $\varepsilon > 0$, and let $N_\varepsilon$ be the closed $\varepsilon$-neighborhood of the compact set $\varphi(\overline B)$. For large $k$ we have $\varphi_k(B) \subseteq N_\varepsilon$, so $\operatorname{vol} B \le \operatorname{vol} N_\varepsilon$. As $\varepsilon \to 0$ the sets $N_\varepsilon$ decrease to $\varphi(\overline B)$. The image of the sphere $\partial B$ has the volume $0$, so $\operatorname{vol}\varphi(\overline B) = \operatorname{vol}\varphi(B)$.

*$\operatorname{vol}\varphi(B) \le \operatorname{vol} B$.* Let $0 < \delta < 1$, and let $C = \varphi((1 - \delta)\overline B)$, with the center of the scaling at $x$. Let $\eta > 0$ be less than the distance from $C$ to the complement of $\varphi(B)$ and less than the distance from $\varphi(x)$ to the complement of $C$. Take $k$ with $|\varphi_k - \varphi| < \eta$ on $\overline B$, and let $V = \varphi_k(B)$. As in the proof of @lem:hofr-cover, the closure of $V$ lies in $V \cup \varphi_k(\partial B)$. For $y \in \partial B$ the point $\varphi(y)$ is not in $\varphi(B)$, so $\varphi_k(y) \notin C$. So $C \cap V$ is open and closed in the connected set $C$, and it contains $\varphi_k(x)$. Hence $C \subseteq V$, and $\operatorname{vol}\varphi((1 - \delta)B) \le \operatorname{vol} B$. Let $\delta \to 0$.

*The determinant.* So $\int_B |\det d\varphi| = \operatorname{vol}\varphi(B) = \operatorname{vol} B$ for each ball $B$ with the center $x$. Divide by $\operatorname{vol} B$, and let $\rho \to 0$. The continuity of $\det d\varphi$ gives $|\det d\varphi(x)| = 1$. The determinant is continuous and never $0$, so its sign is constant on $\mathbb{R}^m$.
:::

::: solution exr:hofr-compute
The function `LowerBound` of @sec:hofr-staircase does the work, and the test `TestGrid` checks the results. On the grid the lower bound equals $\sqrt a$ at $a = 1$, $4$, $6.25$, $6.76$ and $9$. It is below $\sqrt a$ at $151$ points, the first at $7.12$ and the last at $8.99$. On $[1, 7]$ it agrees with parts 1 and 2 of @thm:hofr-staircase at each grid point. On $[7, 8]$ it gives values above $\sqrt a$, such as $\frac{11}{4}$ at $7.5$ with $k = 44$ and $\frac{17}{6}$ at $8$ with $k = 27$. Above $\frac{289}{36}$ the theorem says $s(a) = \sqrt a$, and $K = 4000$ is too small to see it except at $a = 9$.
:::

::: solution exr:hofr-lean
The first statement is two applications of the monotone property. The second compares the two suprema term by term.

```lean
example {X : Type*} (c : Set X → ENNReal) (hc : Monotone c) {B E Z : Set X}
    (hBE : B ⊆ E) (hEZ : E ⊆ Z) (hB : c B = ENNReal.ofReal Real.pi)
    (hZ : c Z = ENNReal.ofReal Real.pi) :
    c E = ENNReal.ofReal Real.pi :=
  le_antisymm ((hc hEZ).trans_eq hZ) (hB.symm.trans_le (hc hBE))

example {X : Type*} (S : Set (Set X)) (m : Set X → ENNReal) :
    Monotone (fun A : Set X => ⨆ B ∈ S, ⨆ (_ : B ⊆ A), m B) := by
  intro A A' h
  exact iSup₂_mono fun B _ => iSup_mono' fun hB => ⟨hB.trans h, le_rfl⟩
```
:::
