---
title: Solutions
---

## Check yourself

::: answer chk:ecff-counting
1. The cubes of $x = 0, 1, 2, 3, 4$ modulo 5 are $0, 1, 3, 2, 4$, so $x^3 + 2$ takes the values $2, 3, 0, 4, 1$. The squares modulo 5 are 1 and 4, so the symbols are $-1, -1, 0, 1, 1$, with sum 0. Hence $\#E(\mathbb{F}_5) = 6$. 2. The proof divides by 2 when it completes the square, and 2 is 0 in $\mathbb{F}_2$. Also every element of $\mathbb{F}_2$ has exactly one square root, so the count $1 + \left(\frac{f(x)}{p}\right)$ has no meaning. 3. $\#E(\mathbb{F}_5) = 8$, so $a_5 = 6 - 8 = -2$, and $|-2| \le 2\sqrt{5} \approx 4.47$.
:::

::: answer chk:ecff-frobenius
1. For $m \ge 1$, part (b) of @prop:ecff-frobenius-hom and induction give $\varphi(mP) = \varphi((m - 1)P) + \varphi(P) = m\varphi(P)$. Also $\varphi(O) = O$, and $\varphi(-P) = -\varphi(P)$ since $\varphi$ is a homomorphism. So $\varphi[m] = [m]\varphi$ for every integer $m$. 2. No. The point $(2, 1)$ lies on the curve, since $8 + 2 + 1 = 11 \equiv 1$. Its image $(4, 1)$ does not, since $64 + 4 + 1 = 69 \equiv 4 \ne 1$. 3. $a = 7 + 1 - 8 = 0$.
:::

::: answer chk:ecff-hasse
1. $|8 - N| \le 2\sqrt{7} \approx 5.29$, so $N \in \{3, 4, \dots, 13\}$. 2. By @lem:ecff-char-poly with $r = s = 1$, $\deg(1 + \varphi) = 1 + a + q$. This is $\#E(\mathbb{F}_q) + 2a$, so it equals the count only when $a = 0$. 3. Here $a = 0$, so $\varphi^2 + 7 = 0$.
:::

::: answer chk:ecff-structure
1. Over $\mathbb{F}_5$: no, since $n_1 = 3$ would have to divide $5 - 1 = 4$. Over $\mathbb{F}_7$: yes, $y^2 = x^3 + 2$ gives it. 2. $2\sqrt{10007} \approx 200.07$, so $W = 200$ and $2W + 1 = 401$. Since $20^2 = 400 < 401 \le 441 = 21^2$, $m = 21$. 3. With $N = n_1n_2$ and $n_1 \mid n_2$, the square $n_1^2$ divides $N$. A squarefree $N$ forces $n_1 = 1$.
:::

::: answer chk:ecff-supersingular
1. Over $\mathbb{F}_{11}$: yes, since $11 \equiv 2 \pmod 3$, by @prop:ecff-x3-plus-1, with 12 points. Over $\mathbb{F}_{13}$: no, the table gives 12 points, so $a_{13} = 2$ and $13 \nmid 2$. 2. A supersingular curve over $\mathbb{F}_3$ has $3 \mid a$ and $|a| \le 2\sqrt{3} \approx 3.46$, so $a \in \{-3, 0, 3\}$ and the count is 7, 4 or 1. All three occur: $y^2 = x^3 + 2x + 1$, $y^2 = x^3 + x$ and $y^2 = x^3 + 2x + 2$. 3. $17 = 1^2 + 4^2$ with $B = 4$ even and $A + B = 5 \equiv 1 \pmod 4$, so $A = 1$ and $a_{17} = 2$. The table gives 16 points, and $18 - 16 = 2$.
:::

::: answer chk:ecff-zeta
1. $a = 6 - 8 = -2$, so $t_3 = a^3 - 3qa = -8 + 30 = 22$ and $\#E(\mathbb{F}_{125}) = 126 - 22 = 104$. 2. $a = \alpha + \bar{\alpha} = 4$ and $\alpha\bar{\alpha} = 5$, so the curve has $5 + 1 - 4 = 2$ points over $\mathbb{F}_5$. Then $t_2 = 16 - 10 = 6$ and $\#E(\mathbb{F}_{25}) = 26 - 6 = 20$. 3. $a = -3$, so $Z(E/\mathbb{F}_5, T) = (1 + 3T + 5T^2)/((1 - T)(1 - 5T))$.
:::

## Exercises

::: solution exr:ecff-x3-plus-1-f7
The cubes modulo 7 are $0^3 = 0$, $1^3 = 2^3 = 4^3 = 1$ and $3^3 = 5^3 = 6^3 = 6$. So $x^3 + 1$ is 1 at $x = 0$, 2 at $x = 1, 2, 4$, and 0 at $x = 3, 5, 6$. The squares modulo 7 are 1, 2 and 4, with $1 = 1^2 = 6^2$ and $2 = 3^2 = 4^2$. So $x = 0$ gives $(0, 1)$ and $(0, 6)$. Each of $x = 1, 2, 4$ gives $y = 3$ and $y = 4$, six points. Each of $x = 3, 5, 6$ gives $y = 0$, three points. With $O$ there are $2 + 6 + 3 + 1 = 12$ points, and $a_7 = 8 - 12 = -4$.
:::

::: solution exr:ecff-a5
The values of $x^3 + x + 1$ at $x = 0, 1, 2, 3, 4$ are $1, 3, 1, 1, 4$. Since $1 = 1^2 = 4^2$ and $4 = 2^2 = 3^2$, the affine points are $(0, 1)$, $(0, 4)$, $(2, 1)$, $(2, 4)$, $(3, 1)$, $(3, 4)$, $(4, 2)$, $(4, 3)$. The value 3 is not a square, so $x = 1$ gives none. With $O$ there are 9 points, and $a_5 = 6 - 9 = -3$. In @eq:ecff-legendre-count the symbols are $1, -1, 1, 1, 1$, with sum 3, and $6 + 3 = 9$.
:::

::: solution exr:ecff-x3-minus-x-f7
The values of $x^3 - x$ at $x = 0, \dots, 6$ are $0, 0, 6, 3, 4, 1, 0$ modulo 7. The squares modulo 7 are 1, 2 and 4. So $x = 0, 1, 6$ give $(0, 0)$, $(1, 0)$, $(6, 0)$. Next $x = 4$ gives $(4, 2)$ and $(4, 5)$, and $x = 5$ gives $(5, 1)$ and $(5, 6)$. The values 6 and 3 are not squares. With $O$ there are 8 points, so $a_7 = 0$ and $7 \mid a_7$: the curve is supersingular, as @prop:ecff-x3-minus-x predicts for $7 \equiv 3 \pmod 4$.
:::

::: solution exr:ecff-lean-nine
The finite type `ZMod 5 × ZMod 5` has 25 elements, and equality in `ZMod 5` is decidable, so `decide` checks the 25 pairs.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Prod

example : (Finset.univ.filter
    (fun p : ZMod 5 × ZMod 5 => p.2 ^ 2 = p.1 ^ 3 + p.1 + 1)).card = 8 := by
  decide
```

The 8 pairs are the affine points of @exr:ecff-a5.
:::

::: solution exr:ecff-no-twenty
By @thm:ecff-hasse, $|12 - N| \le 2\sqrt{11} \approx 6.63$, so $|12 - N| \le 6$ and $6 \le N \le 18$. The count 20 is outside, so no curve over $\mathbb{F}_{11}$ has 20 points. The allowed counts are $6, 7, \dots, 18$.
:::

::: solution exr:ecff-char-two
At $x = 0$ the equation is $y^2 + y = 0$, with the solutions $y = 0$ and $y = 1$. At $x = 1$ it is $y^2 + y = 1$, but $y^2 + y = 0$ for both $y \in \mathbb{F}_2$. So $E(\mathbb{F}_2) = \{O, (0, 0), (0, 1)\}$ has 3 points, and $a = 2 + 1 - 3 = 0$. Since $2 \mid 0$, the curve is supersingular. Then $t_2 = a^2 - 2q = -4$ and $\#E(\mathbb{F}_4) = 4 + 1 + 4 = 9$.
:::

::: solution exr:ecff-group-x3-plus-2
(a) By @prop:glaw-formulas the tangent at $P = (0, 3)$ has slope $3x^2/(2y) = 0$, so it is the line $y = 3$. It meets the curve where $x^3 + 2 = 9$, that is $x^3 = 0$, a triple root at $x = 0$. So the third point of the tangent is $P$ itself, and $2P = -P = (0, 4)$. Hence $3P = O$.

(b) At $Q = (3, 1)$ the slope is $3 \cdot 9/2 = 27/2 \equiv 6 \cdot 4 = 24 \equiv 3$, so the tangent is $y = 3x - 8 \equiv 3x + 6$. Substituting gives $9x^2 + 36x + 36 = x^3 + 2$, which is $x^3 - 2x^2 + 6x + 1 = 0$ modulo 7. This is $(x - 3)^3$, since $27 \equiv 6$ and $-27 \equiv 1$. So $Q$ is a flex too, and $3Q = O$. The multiples of $P$ are $O$, $(0, 3)$ and $(0, 4)$, which do not include $Q$.

(c) The subgroups $\langle P \rangle$ and $\langle Q \rangle$ have order 3 and meet only in $O$. So the 9 points $iP + jQ$ with $0 \le i, j \le 2$ are distinct, and they are all of $E(\mathbb{F}_7)$, which has 9 points. Hence $(i, j) \mapsto iP + jQ$ is an isomorphism $\mathbb{Z}/3 \times \mathbb{Z}/3 \to E(\mathbb{F}_7)$.
:::

::: solution exr:ecff-extension-2x-plus-1
Here $a = 5 + 1 - 7 = -1$. The roots of $T^2 + T + 5$ are $\alpha, \bar{\alpha} = (-1 \pm i\sqrt{19})/2$, since $1 - 20 = -19$. Then $t_2 = a^2 - 2q = 1 - 10 = -9$, so $\#E(\mathbb{F}_{25}) = 26 + 9 = 35$. And $t_3 = a^3 - 3qa = -1 + 15 = 14$, so $\#E(\mathbb{F}_{125}) = 126 - 14 = 112$. Direct counts over $\mathbb{F}_{25}$ and $\mathbb{F}_{125}$ give the same numbers.
:::

::: solution exr:ecff-order-0-1
Step 1 gives $W = 20$, $L = 82$ and $m = 7$. Step 2 stores $jP$ for $j = 0, \dots, 6$. At $k = 0$ the point $Q = 82P = -2P$ has $-Q = 2P$ in the table, so $M = 82 + 0 + 2 = 84$. Step 7 runs over $84 = 2 \cdot 2 \cdot 3 \cdot 7$. First $42P = 2 \cdot 21P = O$, so $M = 42$. Then $21P = O$, so $M = 21$. Then $7P = (28, 8) \ne O$ and $3P = (72, 5) \ne O$, so $M$ stays 21. The order of $P$ is 21. Since $21 < 4\sqrt{101}$, the value 84 need not be $\#E(\mathbb{F}_{101})$; indeed the count is 105.
:::

::: solution exr:ecff-all-f5
The curve is singular when $4a^3 + 27b^2 \equiv 4a^3 + 2b^2 \equiv 0 \pmod 5$. This happens for the 5 pairs $(0, 0)$, $(2, 2)$, $(2, 3)$, $(3, 1)$, $(3, 4)$. For the other 20 pairs, @eq:ecff-legendre-count gives these counts:

| $a \backslash b$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| 0 | singular | 6 | 6 | 6 | 6 |
| 1 | 4 | 9 | 4 | 4 | 9 |
| 2 | 2 | 7 | singular | singular | 7 |
| 3 | 10 | singular | 5 | 5 | singular |
| 4 | 8 | 8 | 3 | 3 | 8 |

Hasse's bound allows $|6 - N| \le 2\sqrt{5} \approx 4.47$, that is $2 \le N \le 10$. All nine values occur: 2 once, 3 twice, 4 three times, 5 twice, 6 four times, 7 twice, 8 three times, 9 twice and 10 once. This agrees with @thm:ecff-deuring.
:::

::: solution exr:ecff-37a-compute
`TestHasse37a` in `examples/T4/ecfp/ecfp_test.go` runs this computation. There are 9591 primes $p < 10^5$ other than 37, and $|a_p| \le 2\sqrt{p}$ at each. The largest value of $a_p/(2\sqrt{p})$ is about $0.99756$, at $p = 26699$ with $a_p = 326$. The smallest is about $-0.99750$, at $p = 49531$ with $a_p = -444$. Exactly 31 primes have $a_p = 0$, the first being 17, 19, 257 and 311. The counts in the ten bins from $-1$ to $1$ are
$$ 496, \ 862, \ 1092, \ 1110, \ 1231, \ 1245, \ 1193, \ 1006, \ 847, \ 509 . $$
The semicircle predicts about $499, 866, 1054, 1163, 1213, 1213, 1163, 1054, 866, 499$. The two lists agree within about 5 percent in each bin.
:::

::: solution exr:ecff-degree-form
(a) Apply @lem:ecff-char-poly to $-s + r\varphi$: the degree is $(-s)^2 + a(-s)r + qr^2 = qr^2 - ars + s^2$.

(b) By (a), $Q(x, y) = qx^2 - axy + y^2$ is a degree, so $Q(r, s) \ge 0$ for integers $r$ and $s$. For rationals $x = r/d$ and $y = s/d$ we have $Q(x, y) = Q(r, s)/d^2 \ge 0$. The rationals are dense in the reals and $Q$ is continuous, so $Q \ge 0$ on $\mathbb{R}^2$.

(c) For $y = 1$, the polynomial $qx^2 - ax + 1$ has no two distinct real roots, since it never takes negative values. So its discriminant $a^2 - 4q$ is at most 0, which is Hasse's bound.
:::

::: solution exr:ecff-families
(a) The discriminant of $x^3 + Ax$ is $-4A^3 \ne 0$, so the curve is elliptic for odd $p$. Put $f(x) = x^3 + Ax$. Then $f(-x) = -f(x)$, and $\left(\frac{-1}{p}\right) = -1$ for $p \equiv 3 \pmod 4$ by @thm:qres-supplements. As in the proof of @prop:ecff-x3-minus-x, the sum $S$ of $\left(\frac{f(x)}{p}\right)$ satisfies $S = -S$. So $S = 0$ and the count is $p + 1$.

(b) The discriminant of $x^3 + B$ is $-27B^2 \ne 0$ for $p \ge 5$. Since $\gcd(3, p - 1) = 1$, the map $x \mapsto x^3$ is a bijection of $\mathbb{F}_p$, as in the proof of @prop:ecff-x3-plus-1. So $x^3 + B$ runs once over $\mathbb{F}_p$. The sum of the symbols is 0 by @prop:qres-half, and the count is $p + 1$.
:::

::: solution exr:ecff-fp2-torsion
By @prop:ecff-x3-minus-x the trace is 0, so @eq:ecff-char-poly reads $\varphi^2 + p = 0$, that is $\varphi^2 = -p$. By @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_{p^2})$ is the kernel of $\varphi^2 - 1 = -(p + 1)$. A point is killed by $-(p + 1)$ exactly when it is killed by $p + 1$, so $E(\mathbb{F}_{p^2}) = E[p + 1]$. Since $p \nmid p + 1$, @prop:ecff-degree (d) gives $E[p + 1] \cong \mathbb{Z}/(p + 1) \times \mathbb{Z}/(p + 1)$. For $p = 7$ this predicts $64$ points. @thm:ecff-extension-count agrees: $\alpha = i\sqrt{7}$, $t_2 = -14$ and $49 + 1 + 14 = 64$.
:::

::: solution exr:ecff-fp-structure
By @prop:ecff-x3-minus-x, $\#E(\mathbb{F}_p) = p + 1$. Write $E(\mathbb{F}_p) \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2$ as in @thm:ecff-structure, with $n_1 \mid n_2$, $n_1n_2 = p + 1$ and $n_1 \mid p - 1$. The points $O$, $(0, 0)$, $(1, 0)$, $(-1, 0)$ satisfy $2P = O$. A cyclic group has at most two elements with $2P = O$, so $n_1 \ne 1$. Each element of $\mathbb{Z}/n_1 \times \mathbb{Z}/n_2$ killed by 2 has both coordinates killed by 2, and there are 4 of them only if $n_1$ is even. Next, $n_1^2$ divides $n_1n_2 = p + 1$, so $n_1$ divides both $p + 1$ and $p - 1$, hence their difference 2. So $n_1 = 2$ and $n_2 = (p + 1)/2$.
:::

::: solution exr:ecff-supersingular-counts
For $p \ge 5$ a supersingular curve has $a_p = 0$, as shown after @def:ecff-supersingular. So the roots of $T^2 + p$ are $\alpha = i\sqrt{p}$ and $\bar{\alpha} = -i\sqrt{p}$. For odd $n$, $\bar{\alpha}^n = -\alpha^n$, so $t_n = 0$ and $\#E(\mathbb{F}_{p^n}) = p^n + 1$. For even $n = 2k$, $\alpha^n = \bar{\alpha}^n = (-p)^k$, so
$$ \#E(\mathbb{F}_{p^n}) = p^n + 1 - 2(-p)^{n/2} . $$
The trace over $\mathbb{F}_{p^n}$ is $t_n$, and the bound there is $2p^{n/2}$. For odd $n$, $|t_n| = 0 < 2p^{n/2}$. For even $n$, $|t_n| = 2p^{n/2}$, so equality holds.
:::

::: solution exr:ecff-hasse1936
(a) By @thm:ecff-extension-count, $\alpha^n + \beta^n = q^n + 1 - \#E(\mathbb{F}_{q^n})$, so $|\alpha^n + \beta^n| \le Cq^{n/2}$. The proof of @thm:ecff-extension-count uses only $\alpha + \beta = a$ and $\alpha\beta = q$, not Hasse's bound. Hence the terms of the series are bounded by $C(\sqrt{q}\,|T|)^n$, and it converges by comparison with a geometric series for $|T| < q^{-1/2}$.

(b) For $|T| < \min(1/|\alpha|, 1/|\beta|)$, sum the two geometric series: $\sum_n \alpha^n T^n = \alpha T/(1 - \alpha T)$, and the same for $\beta$. So the series of (a), which is holomorphic on the disc $|T| < q^{-1/2}$, agrees with the rational function $R(T) = \alpha T/(1 - \alpha T) + \beta T/(1 - \beta T)$ near 0. By the identity theorem, $R$ extends holomorphically to the whole disc. If $\alpha \ne \beta$, then $R$ has a pole at $1/\alpha$, since the second term is finite there. If $\alpha = \beta$, then $R = 2\alpha T/(1 - \alpha T)$ also has a pole at $1/\alpha$. So $|1/\alpha| \ge q^{-1/2}$, that is $|\alpha| \le \sqrt{q}$, and the same for $\beta$.

(c) $|\alpha||\beta| = q$ and both factors are at most $\sqrt{q}$, so both equal $\sqrt{q}$. Then $|a| = |\alpha + \beta| \le 2\sqrt{q}$, so $a^2 \le 4q$.
:::

::: solution exr:ecff-deuring1941
(a) The term $x = 0$ is 0 for $k \ge 1$. The group $\mathbb{F}_p^\times$ is cyclic of order $p - 1$; let $g$ generate it. If $(p - 1) \mid k$, every $x^k = 1$, and the sum is $p - 1 \equiv -1$. Otherwise $g^k \ne 1$, and the sum $S$ over $\mathbb{F}_p^\times$ satisfies $g^kS = S$, since $x \mapsto gx$ permutes $\mathbb{F}_p^\times$. So $S = 0$.

(b) Put $m = (p - 1)/2$. By Euler's criterion (@thm:qres-euler-criterion), $\left(\frac{f(x)}{p}\right) \equiv f(x)^m \pmod p$, also when $f(x) = 0$. Write $f^m = \sum_k c_kx^k$, of degree $3m < 2(p - 1)$. The term $k = 0$ contributes $pc_0 \equiv 0$. By (a), among the $k \ge 1$ only $k = p - 1$ contributes, with $-c_{p-1} = -c$. So $\sum_x \left(\frac{f(x)}{p}\right) \equiv -c$, and $a_p = -\sum_x \left(\frac{f(x)}{p}\right) \equiv c \pmod p$ by @eq:ecff-legendre-count. Hence $p \mid a_p$ exactly when $c = 0$.

(c) For $f = x^3 - x$, $f^m = x^m(x^2 - 1)^m$, and $c$ is the coefficient of $x^{2m - m} = x^m$ in $(x^2 - 1)^m$. This polynomial has only even powers. For $p \equiv 3 \pmod 4$, $m$ is odd, so $c = 0$. Then $p \mid a_p$, and $|a_p| \le 2\sqrt{p} < p$ forces $a_p = 0$. For $p = 13$, $m = 6$ and $c = \binom{6}{3}(-1)^3 = -20 \equiv 6 \pmod{13}$. Indeed $a_{13} = 6$.
:::
