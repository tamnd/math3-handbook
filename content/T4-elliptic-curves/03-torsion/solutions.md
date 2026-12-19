---
title: Solutions
---

## Check yourself

::: answer chk:tors-points
1. Its $y$ is 0, so it has order 2 by @prop:tors-order-two. 2. The cubic $x^3 - 2$ has one real root, $\sqrt[3]{2}$, which is irrational. So there are no points of order 2 over $\mathbb{Q}$ and one over $\mathbb{R}$. 3. With $a = -1$ and $b = 0$, @eq:tors-psi3 gives $\psi_3 = 3x^4 - 6x^2 - 1$.
:::

::: answer chk:tors-division
1. By part 1 of @prop:tors-division-recursion, $(5^2 - 1)/2 = 12$. 2. In characteristic not 2, $2y = 0$ means $y = 0$, and a point $P \neq O$ with $y = 0$ has order 2 by @prop:tors-order-two. 3. $E[5]$ has 25 points. One is $O$. None has $y = 0$, since such a point has order 2, and 2 does not divide 5. So 24 points have $y \neq 0$, two above each of the 12 roots of $\psi_5$.
:::

::: answer chk:tors-nagell-lutz
1. Here $D = 27 \cdot 4 = 108 = 2^2 \cdot 3^3$. The $y \geq 0$ with $y = 0$ or $y^2 \mid 108$ are 0, 1, 2, 3 and 6. 2. Without integer coefficients the conclusion fails. On $y^2 = x^3 + 1/64$ the point $(1/2, 3/8)$ has order 6, and its coordinates are not integers. 3. The tangent at $(1, 3)$ has slope $3/6 = 1/2$, so $x(2P) = 1/4 - 2 = -7/4$. This is not an integer, so $2P$ has infinite order by @thm:tors-nagell-lutz, and so has $P$.
:::

::: answer chk:tors-proof
1. Since $3/40 = 3/(2^3 \cdot 5)$, $v_2 = -3$ and $v_5 = -1$. 2. Its $x = 129/100$ has $v_2(x) = v_5(x) = -2$ and $v_p(x) \geq 0$ for all other $p$. So $2P$ lies in $E(2)$ and $E(5)$, at level 1, and in no other $E(p)$. 3. Since $pQ = O$, $t(pQ) = 0$. Part 2 gives $0 \equiv p\,t(Q) \pmod{p^{5k'}}$, so $v(p\,t(Q)) = 1 + k'$ is at least $5k'$.
:::

::: answer chk:tors-reduction
1. $\Delta = -16 \cdot 1728 = -2^{10} \cdot 3^3$, so the equation has good reduction at every $p \geq 5$. 2. At 2, $v_2(\Delta) = 16$, and the change $x = 4x'$, $y = 8y'$ gives $y'^2 = x'^3 + 1$ with $v_2(\Delta') = 4$. So it is not minimal at 2. At 3, $v_3(\Delta) = 3 < 12$, so it is minimal. 3. Here $4a^3 + 27b^2 = 432 = 2^4 \cdot 3^3$, so 5 and 7 are allowed. The torsion order divides $\gcd(6, 3) = 3$. The points $(0, \pm 2)$ have order 3, so $E(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/3\mathbb{Z}$.
:::

::: answer chk:tors-mazur
1. No point of order 11 exists, by @thm:tors-mazur. Order 12 occurs, as the row $\mathbb{Z}/12\mathbb{Z}$ of the table shows. 2. With $c = 0$, $2P = (b, bc) = (b, 0)$, and $-2P = (b, 0)$ by @prop:tors-tate-normal-form. So $2P = -2P$ and $4P = O$. 3. The theorem says that torsion points are integral, not the converse. Here $y^2 = 25$ does not divide $D = 7803$, so the theorem shows that $(2, 5)$ has infinite order.
:::

## Exercises

::: solution exr:tors-order-two-x3-4x
Since $x^3 - 4x = x(x - 2)(x + 2)$, the points of order 2 are $(0, 0)$, $(2, 0)$ and $(-2, 0)$, by @prop:tors-order-two. All three roots are rational, so $E(\mathbb{Q})[2] = E[2] \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.
:::

::: solution exr:tors-two-three-finite
The tangent at $P = (2, 3)$ has slope $\lambda = 12/6 = 2$. So $x(2P) = 4 - 4 = 0$ and $y(2P) = 2(2 - 0) - 3 = 1$, and $2P = (0, 1)$. The chord through $(2, 3)$ and $(0, 1)$ has slope 1, so $x(3P) = 1 - 2 - 0 = -1$ and $y(3P) = 1 \cdot (2 + 1) - 3 = 0$. So $3P = (-1, 0)$ has order 2, and $6P = O$. Since $2P \neq O$ and $3P \neq O$, $P$ has order 6. In line with @thm:tors-nagell-lutz, $y^2 = 9$ divides 27.
:::

::: solution exr:tors-delta-x3-8
$\Delta = -16 \cdot 27 \cdot 64 = -27648 = -2^{10} \cdot 3^3$. The equation has bad reduction at 2 and 3. Both valuations are below 12, so the equation is minimal at 2 and at 3. Every equation for the curve with $p$-integral coefficients then has $v_p(\Delta) \geq 10$ at $p = 2$ and $v_p(\Delta) \geq 3$ at $p = 3$. So no equation has $p \nmid \Delta$, and the curve has bad reduction at 2 and at 3.
:::

::: solution exr:tors-lean-bound
Each statement is a closed computation with small numbers, and `decide` evaluates it. Over $\mathbb{Z}$, divisibility is decidable as well. The list is built by `List.range 28`, which runs over $0, \dots, 27$.

```lean
import Mathlib.Data.Int.GCD

/-- The bound of Nagell-Lutz on y^2 = x^3 + 1, with a = 0 and b = 1. -/
example : 3 ^ 2 ∣ 4 * 0 ^ 3 + 27 * 1 ^ 2 := by decide

example : (3 : ℤ) ^ 2 ∣ 4 * 0 ^ 3 + 27 * 1 ^ 2 := by decide

/-- The candidates y > 0 with y^2 dividing 27 are 1 and 3. -/
example : (List.range 28).filter (fun y => 0 < y ∧ 27 % (y * y) = 0) = [1, 3] := by decide
```
:::

::: solution exr:tors-x3-minus-2
Here $D = 108 = 2^2 \cdot 3^3$. For $y = 0$, $x^3 = 2$ has no integer root. The $y > 0$ with $y^2 \mid 108$ are 1, 2, 3 and 6, which need $x^3 = 3$, 6, 11 or 38. None is a cube. So no affine point passes the test, and $E(\mathbb{Q})_{\mathrm{tors}} = \{O\}$. In particular $(3, 5)$ has infinite order. It also fails the test directly, as 25 does not divide 108. The primes 5 and 7 do not divide $2D$, and the counts are 6 and 7, with gcd 1, which confirms the result.
:::

::: solution exr:tors-x3-plus-4
Here $D = 432 = 2^4 \cdot 3^3$, so 5 and 7 are allowed. The counts are $\#\tilde{E}(\mathbb{F}_5) = 6$ and $\#\tilde{E}(\mathbb{F}_7) = 3$, so the torsion order divides 3. The points $(0, \pm 2)$ have order 3, since $\psi_3 = 3x(x^3 + 16)$ vanishes at $x = 0$ (@prop:tors-order-three-flex). So $E(\mathbb{Q})_{\mathrm{tors}} \cong \mathbb{Z}/3\mathbb{Z}$.

The prime 3 divides $D$. Mod 3 the curve is $y^2 = x^3 + 1 = (x + 1)^3$, which is singular at $(-1, 0)$. It has 4 points with $\tilde{O}$, and $\gcd(6, 3, 4) = 1$ would wrongly suggest trivial torsion.
:::

::: solution exr:tors-psi3-general
(a) $\psi_3' = 12x^3 + 12ax + 12b = 12f$.

(b) A repeated root $x_0$ has $\psi_3(x_0) = \psi_3'(x_0) = 0$, so $f(x_0) = 0$, since $12 \neq 0$. Then $\psi_3(x_0) = 2f(x_0)f''(x_0) - f'(x_0)^2 = -f'(x_0)^2$, so $f'(x_0) = 0$ as well. So $x_0$ is a double root of $f$, which @prop:cubc-weierstrass-smooth excludes. Since $\psi_3$ has degree 4 and leading coefficient $3 \neq 0$, it has four distinct roots.

(c) At each root $x_0$, $f(x_0) \neq 0$ by (b). So there are two distinct $y$ with $y^2 = f(x_0)$, since $2 \neq 0$. By @prop:tors-order-three-flex the eight points $(x_0, y)$ are exactly the points of order 3.
:::

::: solution exr:tors-37a
(a) For $Y^2 = X^3 - 16X + 16$, $4a^3 + 27b^2 = -16384 + 6912 = -9472 = -2^8 \cdot 37$. The primes 3, 5 and 7 are allowed, with counts 7, 8 and 9. Their gcd is 1, so the short form has trivial torsion. The change $X = 4x$, $Y = 8y + 4$ is admissible, so it gives an isomorphism of groups (@def:glaw-change and the paragraph after it), and 37a has trivial torsion too.

(b) Every short form has $\Delta = -16(4a^3 + 27b^2)$, which is even, and @thm:tors-reduction-injective needs $p$ odd. The long equation has $\Delta = 37$, odd.

(c) The counts for $y^2 + y = x^3 - x$ are 5 at $p = 2$ and 7 at $p = 3$. The torsion of odd order injects into a group of order 5, and the torsion of order prime to 3 into a group of order 7. A prime $\ell$ dividing the torsion order would divide 5 if $\ell \neq 2$, and 7 if $\ell \neq 3$. No prime does both, so the torsion is trivial.
:::

::: solution exr:tors-x3-plus-4x
Here $D = 4 \cdot 64 = 256 = 2^8$. For $y = 0$, $x(x^2 + 4) = 0$ gives $x = 0$. For $y \in \{1, 2, 4, 8, 16\}$ we need $x^3 + 4x = y^2$, which forces $x \geq 0$. The values of $x^3 + 4x$ for $x = 0, \dots, 7$ are 0, 5, 16, 39, 80, 145, 240, 371. Only $y = 4$, $x = 2$ fits. So the candidates are $(0, 0)$ and $(2, \pm 4)$.

The tangent at $(2, 4)$ has slope $16/8 = 2$, so $x(2P) = 4 - 4 = 0$ and $y(2P) = 2 \cdot 2 - 4 = 0$. So $2(2, 4) = (0, 0)$, of order 2, and $(2, 4)$ has order 4. The torsion is $\{O, (2, 4), (0, 0), (2, -4)\} \cong \mathbb{Z}/4\mathbb{Z}$.
:::

::: solution exr:tors-order-five
The coefficients are $[0, -1, -1, 0, 0]$, so $b_2 = -4$, $b_4 = 0$, $b_6 = 1$, $b_8 = -1$, and $\Delta = -16 \cdot (-1) - 27 = -11$. With $b = c = 1$, @prop:tors-tate-normal-form gives $2P = (1, 1)$, $3P = (1, 0)$ and $-P = (0, 1)$. Since $3P = (1, 0) = -2P$, $5P = O$. Directly, by chords and tangents: the negative of $(x, y)$ is $(x, 1 - y)$. The tangent at $P = (0, 0)$ is $y = 0$, which meets the curve where $x^2(x - 1) = 0$, so $P * P = (1, 0)$ and $2P = (1, 1)$. The chord through $P$ and $2P$ is $y = x$, which meets the curve where $x(x - 1)^2 = 0$. So $P * 2P = (1, 1)$ and $3P = (1, 0)$. The tangent at $2P$ is also $y = x$, with third point $P$, so $2P * 2P = P$ and $4P = -P = (0, 1)$. Hence $5P = O$, and $P$ has order 5.
:::

::: solution exr:tors-mordell-table
The test `TestMordellTable` of `examples/T4/torsion` runs @alg:tors-nagell-lutz on all 200 values. It finds $\mathbb{Z}/6\mathbb{Z}$ for $k = 1, 64$, and $\mathbb{Z}/3\mathbb{Z}$ for $k = 4, 9, 16, 25, 36, 49, 81, 100$. It finds $\mathbb{Z}/2\mathbb{Z}$ for $k = -64, -27, -8, -1, 8, 27$, and trivial torsion for the other 184.

A point of order 3 exists exactly when $k$ is a square. Here $\psi_3 = 3x^4 + 12kx = 3x(x^3 + 4k)$. The root $x = 0$ gives $y^2 = k$, rational exactly for square $k$. The other roots need $x^3 = -4k$, so $k = -2e^3$ with $x = 2e$, and then $y^2 = -3k = 6e^3$. For $|k| \leq 100$, $e \in \{\pm 1, \pm 2, \pm 3\}$, and $6e^3$ is never a square. Larger $k$ can use this family: $k = -432$ has $(12, \pm 36)$ of order 3. Points of order 2 come from cubes $k = m^3$, with $(-m, 0)$. The values $k = 1$ and $k = 64$ are squares and cubes, which gives order 6.
:::

::: solution exr:tors-levels
(a) Let $Q \in E(p)$ have level $j \geq 1$. By parts 1 and 2 and induction, $t(mQ) \equiv m\,t(Q) \pmod{p^{5j}}$. If $p \nmid m$, then $v(m\,t(Q)) = j < 5j$, so $v(t(mQ)) = j$. Hence $t(mQ) \neq 0$, so $mQ \neq O$, and $mQ$ has level $j$. For $m = p$, $v(p\,t(Q)) = j + 1 < 5j$, so $pQ \neq O$ has level $j + 1$. Write $n = p^em$ with $p \nmid m$. Then $p^eP$ has level $k + e$ by induction on $e$, and $nP = m(p^eP)$ has level $k + e$.

(b) If $P \in E(p)$, $P \neq O$, had finite order $n$, then $nP = O$, against (a).

(c) For $P = (3, 5)$ on $y^2 = x^3 - 2$, $2P$ has level 1 at $p = 2$ and $p = 5$. At $p = 2$, (a) gives level $1 + v_2(n/2) = v_2(n)$ for $nP = (n/2)(2P)$ with $n$ even. That is 1, 2, 1, 3, 1, 2 for $n = 2, 4, \dots, 12$, as in the figure. At $p = 5$ it gives $1 + v_5(n/2)$, which is 2 at $n = 10$ and 1 at the other even $n$. Odd multiples lie outside $E(p)$: if $nP \in E(p)$ with $n$ odd, then $P = nP - \frac{n - 1}{2}(2P) \in E(p)$, which is false.
:::

::: solution exr:tors-filtration-proof
(a) Differentiate $s = t^3 + ats^2 + bs^3$: $s' = 3t^2 + as^2 + 2atss' + 3bs^2s'$. So the slope is $s' = (3t^2 + as^2)/(1 - 2ats - 3bs^2)$. With $t_1 = t_2 = t$ and $s_1 = s_2 = s$, $V = 3t^2 + as^2$ and $U = 1 - 2ats - 3bs^2$.

(b) For $P \in E(p^k)$, $v(t(P)) \geq k$, so $t(P) \in p^k\mathbb{Z}_{(p)}$. By part 2 the map $P \mapsto t(P) + p^{5k}\mathbb{Z}_{(p)}$ is a homomorphism. Its kernel is the set of $P$ with $v(t(P)) \geq 5k$, which is $E(p^{5k})$. So it induces an injective homomorphism on $E(p^k)/E(p^{5k})$.

(c) Since $k + 1 \leq 5k$, follow the map of (b) by the projection to $p^k\mathbb{Z}_{(p)}/p^{k+1}\mathbb{Z}_{(p)}$. The kernel is $E(p^{k+1})$. The target is isomorphic to $\mathbb{Z}/p\mathbb{Z}$ by $r \mapsto r/p^k \bmod p$, since $\mathbb{Z}_{(p)}/p\mathbb{Z}_{(p)} \cong \mathbb{Z}/p\mathbb{Z}$.
:::

::: solution exr:tors-reduction-proof
(a) Two triples of gcd 1 for $P$ differ by a rational factor $u/w$ in lowest terms. Then $w$ divides $u$ times each entry of the first triple, so $w = \pm 1$, and likewise $u = \pm 1$. So the triples differ by sign, and their reductions give the same point. The residues are not all 0, since the gcd is 1. The projective equation $F(X, Y, Z) = 0$ has integer coefficients, so $\tilde{F}(\tilde{X}, \tilde{Y}, \tilde{Z}) = 0$.

(b) A rational point of order 2 is $(e, 0)$ with $f(e) = 0$. The rational root $e$ of the monic integer cubic $f$ is an integer, so $(e, 0)$ reduces to $(\tilde{e}, 0)$. This point lies on $\tilde{E}$, is not $\tilde{O}$, and has $y = 0$. Since $\tilde{E}$ is nonsingular and $p \neq 2$, it has order 2 by @prop:tors-order-two. For two roots, $(e_1 - e_2)^2$ divides the discriminant $\prod_{i < j}(e_i - e_j)^2 = -(4a^3 + 27b^2)$ of $f$, which $p$ does not divide. So $e_1 \not\equiv e_2 \pmod p$, and the reductions are distinct.
:::

::: solution exr:tors-order-nonzero-y
(a) If $y = 0$, then $-P = (x, -y) = P$, so $2P = O$ and the order is at most 2.

(b) By @fig:tors-tate-normal the multiples of $P = (0, 0)$ on $E(4, 2)$ are $(4, 8)$, $(2, 2)$, $(2, 4)$, $(4, 0)$, $(0, 4)$, $O$. So $(4, 0) = 5P$, of order $7/\gcd(5, 7) = 7$, and it has $y = 0$. On a long form $-(x, y) = (x, -y - a_1x - a_3)$, so order 2 means $2y + a_1x + a_3 = 0$. For $(4, 0)$ this is $0 - 4 - 4 = -8 \neq 0$.

(c) By @thm:tors-nagell-lutz, $y = 0$ or $y^2 \mid D$. A squarefree $D$ has no square divisor other than 1, so $y \in \{0, \pm 1\}$. For $y^2 = x^3 + x + 1$, $D = 31$. With $y = 0$, $x^3 + x + 1$ has no integer root, as $\pm 1$ give 3 and $-1$. With $y = \pm 1$, $x^3 + x = 0$ gives $x = 0$. The tangent at $(0, 1)$ has slope $1/2$, so $x(2P) = 1/4$, not an integer. So $2P$, and with it $P = (0, 1)$, has infinite order, and so has $(0, -1)$. The torsion is trivial.
:::

::: solution exr:tors-psi-degree
Let $d_n = (n^2 - 1)/2$ for odd $n$ and $d_n = (n^2 - 4)/2$ for even $n$. We show that $q_n$ has degree $d_n$ and leading coefficient $n$. For $n \leq 4$ this holds by the definition: $q_1 = 1$, $q_2 = 2$, $q_3 = 3x^4 + \cdots$, $q_4 = 4x^6 + \cdots$.

Odd $m = 2k + 1 \geq 5$. If $k$ is even, the two products are $f^2q_{k+2}q_k^3$ and $q_{k-1}q_{k+1}^3$, of degrees $6 + d_{k+2} + 3d_k = 2k^2 + 2k$ and $d_{k-1} + 3d_{k+1} = 2k^2 + 2k$. If $k$ is odd, they are $q_{k+2}q_k^3$ and $f^2q_{k-1}q_{k+1}^3$, again both of degree $2k^2 + 2k = d_m$. In both cases the leading coefficients are $(k + 2)k^3$ and $(k - 1)(k + 1)^3$, whose difference is $2k + 1 = m$.

Even $m = 2k \geq 6$. The bracket has the products $q_{k+2}q_{k-1}^2$ and $q_{k-2}q_{k+1}^2$. For either parity of $k$, each has degree $d_{k+2} + 2d_{k-1} = d_{k-2} + 2d_{k+1}$, and adding $d_k$ gives $2k^2 - 2 = d_m$. The leading coefficients are $(k + 2)(k - 1)^2 = k^3 - 3k + 2$ and $(k - 2)(k + 1)^2 = k^3 - 3k - 2$, with difference 4. So $q_m$ has leading coefficient $k \cdot 4/2 = 2k = m$. In every step the leading coefficient is $m \neq 0$ in $\mathbb{Z}$, so the degree is exactly $d_m$.
:::

::: solution exr:tors-lutz
(a) @lem:tors-denominators uses $v(x^3) = 3v(x)$, $v(a), v(b) \geq 0$, the rule for $v$ of a sum, and $v(y) \in \mathbb{Z}$. All hold in $\mathbb{Q}_p$ for $a, b \in \mathbb{Z}_p$. In @thm:tors-filtration, Step 1 uses these rules and that a quotient by a unit $U$ keeps valuations. Step 2 uses the sum of the roots of a cubic over a field and @exr:glaw-collinear-sum, which holds over any field. Step 3 uses the same rules. Step 4 uses $v_p(n)$ for integers $n$, which is the same in $\mathbb{Q}_p$. So each step holds for points of $E(\mathbb{Q}_p)$.

(b) A point of finite order with $v_p(x) < 0$ lies in $E(p)$ by the lemma, against part 3. So $v_p(x) \geq 0$, and then $v_p(y) \geq 0$.

(c) A point of $E(\mathbb{Q})$ of finite order is a point of $E(\mathbb{Q}_p)$ of finite order for each $p$. So $v_p(x) \geq 0$ and $v_p(y) \geq 0$ for every $p$, which makes $x$ and $y$ integers. Each prime is handled in its own field $\mathbb{Q}_p$, and no global argument is needed.
:::

::: solution exr:tors-mazur-list
(a) If $P$ has order 4 and $Q$ order 3, then $P + Q$ has order 12. Among the fifteen groups only $\mathbb{Z}/12\mathbb{Z}$ has an element of order 12. The group $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ has exponent 6.

(b) The torsion contains $E[2] \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, so it is not cyclic, and its order is divisible by 4 and by 3. The only such group in the list is $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$.

(c) The orders in the list are 1 to 10 and 12 for the cyclic groups, and 4, 8, 12, 16 for the others. So the order is at most 16. An order fixes the group unless it occurs twice, which happens for 4 ($\mathbb{Z}/4\mathbb{Z}$ or $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$), 8 ($\mathbb{Z}/8\mathbb{Z}$ or $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$) and 12 ($\mathbb{Z}/12\mathbb{Z}$ or $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$).
:::
