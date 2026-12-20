---
title: Solutions
---

## Check yourself

::: answer chk:mord-statement
1. In $E(\mathbb{Q}) \cong \mathbb{Z}^r \times E(\mathbb{Q})_{\mathrm{tors}}$ the point $P$ has a nonzero component in $\mathbb{Z}^r$, since otherwise it would have finite order. So $\mathbb{Z}^r \neq 0$ and $r \geq 1$. 2. $E(\mathbb{Q})/2E(\mathbb{Q}) \cong (\mathbb{Z}/2\mathbb{Z})^2 \times \mathbb{Z}/2\mathbb{Z}$, with 8 elements. 3. The third: $h(2x) \leq h(x) + \log 2$, so $h(2x) \geq 4h(x) - \kappa$ fails for large $h(x)$.
:::

::: answer chk:mord-heights
1. Both are 5, since $-\tfrac{10}{4} = -\tfrac52$ in lowest terms. 2. $-1$, $0$ and $1$. 3. $P$, $2P$ and $3P$, with $x = 0$, $1$, $-1$. The first property allows finitely many points of height 0, and these are finitely many.
:::

::: answer chk:mord-descent
1. Here $\kappa = 0$ and $\kappa' = 2$, so $B = 2$. Then $13 = 1 + 2 \cdot 6$, $6 = 0 + 2 \cdot 3$, $3 = 1 + 2 \cdot 1$, and $h(1) = 1 \leq 2$ stops. So $13 = 1 + 2 \cdot 0 + 4 \cdot 1 + 8 \cdot 1$. 2. $(n + Q)^2 \leq 2n^2 + 2Q^2$, since $2n^2 + 2Q^2 - (n + Q)^2 = (n - Q)^2 \geq 0$. And $h(2n) = 4n^2 = 4h(n)$. 3. The step from $\tfrac12 h(P_j) + \tfrac14 B$ to $\tfrac34 h(P_j)$ uses $\tfrac14 B < \tfrac14 h(P_j)$.
:::

::: answer chk:mord-height-lemmas
1. Here $a = b = 0$, $c = -2$ and $(x_0, y_0) = (3, 5)$, so $x(P + Q) = (-10y + 3x^2 + 9x - 4)/(x - 3)^2$. 2. $\Psi$ has the factor $Z$, and $\Phi(1, 0) = 1$ shows that $Z$ does not divide $\Phi$. 3. For a point $T$ of order 2, $h(2T) = h(O) = 0$, so $h(2T) \geq 4h(T) - \kappa$ needs $\kappa \geq 4h(T)$.
:::

::: answer chk:mord-weak
1. With $b = -2$: $\phi(-1, 1) = (1/1, 1 \cdot (1 + 2)/1) = (1, 3)$, and $1 + 8 = 9 = 3^2$ on $\bar{E} : y^2 = x^3 + 8x$. 2. $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$. 3. The line $y = -x$ meets the curve at $T$, $(-1, 1)$ and $(2, -2)$, so $(2, 2) = (-1, 1) + T$. Since $\alpha$ is a homomorphism and classes have order at most 2, $\alpha(2, 2)\,\alpha(-1, 1) = \alpha(T)\,\alpha(-1, 1)^2 = \alpha(T)$. Indeed $2 \cdot (-1) = -2 = b$.
:::

::: answer chk:mord-general
1. 6. The roots are $\sqrt[3]{2}\,\zeta$ with $\zeta^3 = 1$, and $K = \mathbb{Q}(\sqrt[3]{2}, \zeta_3)$ has degree $3 \cdot 2$. 2. $K/\mathbb{Q}$ is Galois, so $\sigma(K) = K$, and $\sigma$ keeps the curve equation since its coefficients are rational. 3. $(iy)^2 = -y^2 = -x^3 + 2x = (-x)^3 - 2(-x)$.
:::

::: answer chk:mord-canonical
1. $\hat{h}(2P) = 4\hat{h}(P) = 0.2044$ and $\hat{h}(3P) = 9\hat{h}(P) = 0.4600$. 2. The sequence for $O$ is all 0, so $\hat{h}(O) = 0$. Then $4\hat{h}(T) = \hat{h}(2T) = \hat{h}(O) = 0$. 3. Every value is halved, so the limit becomes $0.0256$.
:::

## Exercises

::: solution exr:mord-two-heights
$H(-\tfrac32) = 3$ and $h = \log 3 = 1.0986$. The fraction $\tfrac{129}{100}$ is in lowest terms, since $129 = 3 \cdot 43$. So $H = 129$ and $h = \log 129 = 4.8598$.
:::

::: solution exr:mord-count-three
They are $0$, $\pm 1$, $\pm 2$, $\pm 3$, $\pm \tfrac12$, $\pm \tfrac13$, $\pm \tfrac32$, $\pm \tfrac23$, so 15 in all. The bound $(2M + 1)M$ with $M = 3$ is 21. It also counts pairs such as $(2, 2)$ that are not in lowest terms.
:::

::: solution exr:mord-rank-x3-plus-1
$E(\mathbb{Q}) \cong \mathbb{Z}/6\mathbb{Z}$ is finite, so $r = 0$ and the torsion subgroup is all of $E(\mathbb{Q})$. Let $P = (2, 3)$ be the generator. Then $2E(\mathbb{Q}) = \{O, 2P, 4P\}$, so the index is $6/3 = 2$. The only point of order 2 is $3P = (-1, 0)$, so $|E(\mathbb{Q})[2]| = 2 = 2^0 \cdot 2$.
:::

::: solution exr:mord-model-heights
For $5P$: $H(\tfrac14) = 4$ and $X = 1$, $H = 1$. For $7P$: $H(-\tfrac59) = 9$ and $X = -\tfrac{20}{9}$, $H = 20$. Both satisfy the bounds: $1 \leq 1 \leq 16$ and $\tfrac94 \leq 20 \leq 36$.

In general let $x = p/q$ in lowest terms and $g = \gcd(4, q) \in \{1, 2, 4\}$. Then $4x = (4p/g)/(q/g)$ in lowest terms, so $H(4x) = \max(4|p|, q)/g$. This is at most $4\max(|p|, q)$, and at least $\max(|p|, q)/4$.
:::

::: solution exr:mord-torsion-height-zero
$x(P) = 2$, $x(2P) = 0$, $x(4P) = 0$ and $8P = 2P$, so $x(8P) = 0$. The values are $\log 2 = 0.6931$, then 0, 0, 0. The limit is 0, as part (c) of @prop:mord-canonical-quadratic requires for $P$ of order 6.
:::

::: solution exr:mord-lean-doubling
Each identity is a computation in $\mathbb{Q}$, and `norm_num` evaluates both sides.

```lean
import Mathlib.Tactic.NormNum

/-- The tangent slope at (3, 5) on y^2 = x^3 - 2 is 3x^2/(2y) = 27/10. -/
example : ((3 : ℚ) * 3 ^ 2) / (2 * 5) = 27 / 10 := by norm_num

/-- Then x(2P) = slope^2 - 2x = 129/100. -/
example : ((27 : ℚ) / 10) ^ 2 - 2 * 3 = 129 / 100 := by norm_num

/-- The point (129/100, -383/1000) lies on y^2 = x^3 - 2. -/
example : ((-383 : ℚ) / 1000) ^ 2 = ((129 : ℚ) / 100) ^ 3 - 2 := by norm_num
```
:::

::: solution exr:mord-alpha-x3-minus-x
Here $a = 0$ and $b = -1$, so the candidates are $1$ and $-1$. Both occur: $\alpha(O) = \alpha(1, 0) = 1$ and $\alpha(T) = \alpha(-1, 0) = -1$. So $\alpha(\Gamma) = \{1, -1\}$, every candidate.
:::

::: solution exr:mord-double-three-five
$h(P) = \log 3$ and $h(2P) = \log 129$, so $h(2P) - 4h(P) = \log(129/81) = 0.4654$. Next, $\Phi(129, 100) = 129^4 + 16 \cdot 129 \cdot 100^3 = 2340922881$ and $\Psi(129, 100) = 4 \cdot 129^3 \cdot 100 - 8 \cdot 100^4 = 58675600$, with gcd 1. So $h(4P) = \log 2340922881 = 21.5738$, and $h(4P) - 4h(2P) = 21.5738 - 19.4392 = 2.1346$. Both differences ($0.4654$ and $2.1346$) are below $\log 17 \approx 2.8332$, as part (c) requires.
:::

::: solution exr:mord-x3-plus-1-mod-2
(a) Put $x \mapsto x - 1$: $y^2 = (x - 1)^3 + 1 = x^3 - 3x^2 + 3x$, so $a = -3$, $b = 3$. The points are $T = (0, 0)$, $(1, \pm 1)$ and $(3, \pm 3)$. The partner is $\bar{E} : y^2 = x^3 + 6x^2 - 3x$.

(b) The candidates are $\pm 1$, $\pm 3$. For $x < 0$, $x^2 - 3x + 3 > 0$, so $x(x^2 - 3x + 3) < 0$ is not a square, and the negative classes are missed. $\alpha(O) = 1$ and $\alpha(T) = 3$. So $\alpha(\Gamma) = \{1, 3\}$.

(c) $\bar{\alpha}(\bar{T}) = \bar{b} = -3$. For $d = -1$, @eq:mord-quartic reads $N^2 = -M^4 + 6M^2e^2 + 3e^4$, with $\gcd(M, e) = 1$ since $\gcd(m, e) = 1$. Modulo 3 this is $N^2 \equiv -M^4$. If $3 \nmid M$, then $-M^4 \equiv 2$, not a square modulo 3. If $3 \mid M$, then $3 \mid N$, and $3e^4 = N^2 + M^4 - 6M^2e^2$ is divisible by 9, so $3 \mid e$, a contradiction. So $-1$ is missed. The image is a group that contains $-3$ but not $-1$, so it misses $3 = (-1)(-3)$ too. Hence $\bar{\alpha}(\bar{\Gamma}) = \{1, -3\}$.

(d) $a^2 - 4b = -3$ is not a square, so $\varepsilon = 2$ and $[\Gamma : 2\Gamma] = 2 \cdot 2/2 = 2$. Also $2^r = 4/4 = 1$, so $r = 0$, in line with Euler's theorem.
:::

::: solution exr:mord-x3-minus-x-rank
By @exr:mord-alpha-x3-minus-x, $|\alpha(\Gamma)| = 2$. The partner is $\bar{E} : y^2 = x^3 + 4x$, with candidates $\pm 1$, $\pm 2$. For $\bar{x} < 0$, $\bar{x}(\bar{x}^2 + 4) < 0$, so the negative classes are missed. $\bar{\alpha}(\bar{T}) = 4 = 1$, and $(2, 4)$ lies on $\bar{E}$ since $8 + 8 = 16$, so 2 is hit. Thus $|\bar{\alpha}(\bar{\Gamma})| = 2$ and $2^r = 2 \cdot 2/4 = 1$, so $r = 0$. Here $a^2 - 4b = 4$ is a square, so $\varepsilon = 1$ and $[\Gamma : 2\Gamma] = 4$.
:::

::: solution exr:mord-x3-plus-x-rank
Here $a = 0$, $b = 1$, and the candidates are $\pm 1$. For $x < 0$, $x(x^2 + 1) < 0$, so $\alpha(\Gamma) = \{1\}$, with $\alpha(T) = 1$. The partner is $\bar{E} : y^2 = x^3 - 4x$, with candidates $\pm 1$, $\pm 2$. $\bar{\alpha}(\bar{T}) = -4 = -1$, and $(2, 0)$ lies on $\bar{E}$ with $\bar{\alpha} = 2$. The image is a group, so it is all of $\{\pm 1, \pm 2\}$. Then $2^r = 1 \cdot 4/4 = 1$, and $r = 0$.
:::

::: solution exr:mord-canonical-37a
The values for $n = 0, \dots, 12$ are $0$, $0$, $0.0433217$, $0.0502949$, $0.0511006$, $0.0511008$, $0.0511014$, $0.0511034$, $0.0511106$, and then $0.0511114$ for $n = 9$ to 12. So $\hat{h}(P) = 0.05111$ to four digits. The first four digits read 5111 from $n = 8$ on. The numerator of $x(2^{12}P)$ has about 372 000 digits.
:::

::: solution exr:mord-descent-m
Let $Q_1, \dots, Q_k$ represent the cosets of $m\Gamma$, put $\kappa' = \max_i \kappa_{-Q_i}$ and $B = \kappa + \kappa'$. Write $P_j = Q_{i_j} + mP_{j+1}$. Then
$$ m^2h(P_{j+1}) \leq h(mP_{j+1}) + \kappa = h(P_j - Q_{i_j}) + \kappa \leq 2h(P_j) + B . $$
If $h(P_j) > B$, this gives $h(P_{j+1}) < 3h(P_j)/m^2 \leq \tfrac34 h(P_j)$. So the heights strictly decrease, and the $P_j$ are distinct points of the set $\{R : h(R) \leq h(P)\}$, which is finite by (a). So the process stops at some $P_n$ with $h(P_n) \leq B$. Then $P = Q_{i_0} + mQ_{i_1} + \dots + m^{n-1}Q_{i_{n-1}} + m^nP_n$. So the $Q_i$ and the finite set of points of height at most $B$ generate $\Gamma$.
:::

::: solution exr:mord-second-lemma
(a) The coefficient of $X^7$ is 0, since $f_1$ has no $X^3$ term and $Z$ divides $\Psi$. The coefficient of $X^6Z$ is $-12 + 3 \cdot 4 = 0$. The coefficients of $X^5Z^2$ down to $XZ^6$ also cancel on expansion. The coefficient of $Z^7$ is
$$ (4a^2 - 16b)(b^2 - 4ac) + 4c(2ab - 27c) = 4(a^2b^2 - 4a^3c - 4b^3 + 18abc - 27c^2) = 4D . $$

(b) Let $g$ be the gcd. By (a), $g$ divides $4De^{14}$. If a prime $p$ divides $g$ and $e$, then $\Phi(m, e^2) \equiv m^4$ modulo $p$, so $p \mid m$, against $\gcd(m, e) = 1$. So $g$ is prime to $e$ and divides $4D$.

(c) Put $A = 2(1 + 2|b| + 8|c| + |b^2 - 4ac|)$ and $S = s(f_1) + s(g_1)$. Let $P = (m/e^2, n/e^3)$ with $2P \neq O$, and $H = H(P)$. Then $H(2P) = \max(|\Phi|, |\Psi|)/g$, with $\Phi$ and $\Psi$ at $(m, e^2)$.

If $|m| \geq Ae^2$, then $H = |m|$. Each of $2|b|m^2e^4$, $8|c||m|e^6$, $|b^2 - 4ac|e^8$ is at most its coefficient times $m^4/A^2$. Their sum is at most $m^4/2$, so $|\Phi| \geq m^4/2$ and $H(2P) \geq H^4/(8|D|)$.

If $|m| < Ae^2$, then $H \leq Ae^2$, and (a) gives $4|D|e^{14} \leq SH^3\max(|\Phi|, |\Psi|)$. With $e^{14} \geq H^7/A^7$ and $g \leq 4|D|$ this gives $H(2P) \geq H^4/(A^7S)$.

So $h(2P) \geq 4h(P) - \log C$ with $C = \max(8|D|, A^7S)$.
:::

::: solution exr:mord-alpha-hom
$\bar{E}$ has the shape @eq:mord-two-torsion with $\bar{a}$ and $\bar{b}$, so @prop:mord-alpha-hom applies to it. Its partner is $y^2 = x^3 + 4ax^2 + 16bx$, and its map $\psi$ composed with $(x, y) \mapsto (4x, 8y)$ from $E$ is $\phi$:
$$ \frac{(8y)^2}{4(4x)^2} = \frac{y^2}{x^2} , \qquad \frac{8y\,(16x^2 - 16b)}{8 \cdot 16x^2} = \frac{y(x^2 - b)}{x^2} . $$
So $\bar{\alpha}$ is a homomorphism with kernel $\phi(\Gamma)$.

Now the preimage. Put $u = w^2 - a$ and $s = \bar{y}/w$. The equation of $\bar{E}$ at $\bar{x} = w^2$ gives $s^2 = u^2 - 4b$. With $x = (u + s)/2$ this says $b/x = (u - s)/2$. So $x + a + b/x = u + a = w^2$, which is $y^2 = x^3 + ax^2 + bx$ for $y = wx$. Also $\phi(x, y) = (w^2, w(x - b/x)) = (w^2, ws) = (\bar{x}, \bar{y})$. Finally $x \neq 0$, since $u + s = 0$ would give $4b = u^2 - s^2 = 0$.
:::

::: solution exr:mord-index-formula
(a) Let $P_1, \dots, P_r \in \Gamma$ be independent. If $\sum n_i\phi(P_i) = \bar{O}$, then $\sum n_iP_i \in \ker \phi$, so $2\sum n_iP_i = O$ and all $n_i = 0$. So the rank of $\bar{\Gamma}$ is at least $r$. By symmetry with $\psi$ the ranks are equal.

(b) The change $(x, y) \mapsto (4x, 8y)$ maps $E$ onto $y^2 = x^3 + 4ax^2 + 16bx$. The class of $4x$ is the class of $x$, and $16b$ is in the class of $b$, so the two maps $\alpha$ have the same image. The formula for $\bar{E}$ gives $2^{\bar{r}} = |\bar{\alpha}(\bar{\Gamma})|\,|\alpha(\Gamma)|/4$, the same value.

(c) For $\bar{E}$ the role of $a^2 - 4b$ is played by $\bar{a}^2 - 4\bar{b} = 16b$, a square exactly when $b$ is. So both $\varepsilon[\Gamma : 2\Gamma]$ and $\bar{\varepsilon}[\bar{\Gamma} : 2\bar{\Gamma}]$ equal $|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|$.
:::

::: solution exr:mord-mordell1922
(a) If $2Q = P$, then $y(Q) \neq 0$, and $x(2Q) = \Phi(X, 1)/\Psi(X, 1)$ at $X = x(Q)$ by @eq:mord-phi-psi. So $X$ is a root of $\Phi(X, 1) - x_1\Psi(X, 1)$, a quartic with leading coefficient 1.

(b) The quartic has a complex root $X_0$. Then $f(X_0) \neq 0$: at a root $e_i$ of $f$, $\Psi(e_i, 1) = 0$ and $\Phi(e_i, 1) = f'(e_i)^2 \neq 0$. A point $Q$ with $x(Q) = X_0$ has $x(2Q) = x_1$, so $2Q = \pm P$, and replacing $Q$ by $-Q$ gives $2Q = P$. The solutions are $Q + T$ for the four $T \in E[2]$. If $x(Q + T) = x(Q + T')$ with $T \neq T'$, then $Q + T = -(Q + T')$, so $P = 2Q \in E[2]$, which is excluded.

(c) Here $\Phi = X^4 + 16X$ and $\Psi = 4X^3 - 8$. Times 100 the quartic is
$$ 100X^4 - 516X^3 + 1600X + 1032 = (X - 3)(100X^3 - 216X^2 - 648X - 344) . $$
The cubic factor is $4(25X^3 - 54X^2 - 162X - 86)$, and none of the candidates $\pm 1, \pm 2, \pm 43, \pm 86$ divided by 1, 5 or 25 is a root. So $X = 3$ is the only rational root, with the points $(3, \pm 5)$. Since $2(3, -5) = -P$, the only rational half is $Q = (3, 5)$.
:::

::: solution exr:mord-weil1929
(a) $[i]$ is the change $x = u^2x'$, $y = u^3y'$ with $u = i$. It keeps $a_4 = -2$, since $u^4 = 1$. So it maps $E$ to itself and is an automorphism of the group by @def:glaw-change. Then $[i]^2(x, y) = [i](-x, iy) = (x, -y) = -(x, y)$.

(b) At $P$ the slope is $(3 - 2)/2 = \tfrac12$, so $x(2P) = \tfrac14 + 2 = \tfrac94$. In the notation of @thm:tors-nagell-lutz the curve is $y^2 = x^3 + ax + b$ with $a = -2$, $b = 0$, and $D = 4a^3 + 27b^2 = -32 \neq 0$. The point $2P$ has a coordinate that is not an integer. By @thm:tors-nagell-lutz, $2P$ has infinite order, so $P$ does too.

(c) Suppose $mP + n[i]P = O$. Applying $[i]$ gives $m[i]P - nP = O$. Then $m(mP + n[i]P) - n(m[i]P - nP) = (m^2 + n^2)P = O$, so $m = n = 0$. So $P$ and $[i]P$ are independent, and $E(K)$, finitely generated by @thm:mord-weil, has rank at least 2.
:::
