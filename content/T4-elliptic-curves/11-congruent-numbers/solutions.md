---
title: Solutions
---

## Check yourself

::: answer chk:cnum-problem
1. Yes. Since $54 = 6 \cdot 3^2$, the triangle $9, 12, 15$ has area $54$. 2. $(u, v) = (2, 1)$, and $uv(u - v)(u + v) = 2 \cdot 1 \cdot 1 \cdot 3 = 6$. 3. With $c/2 = 5/2$: $1/4$, $25/4$ and $49/4$, the squares of $1/2$, $5/2$ and $7/2$, with common difference 6.
:::

::: answer chk:cnum-curve
1. $x = 6 \cdot 3/(5 - 4) = 18$ and $y = 72/(5 - 4) = 72$, so $(18, 72)$, as in the table. 2. $a = (16 - 25)/6 = -3/2$, $b = 2 \cdot 5 \cdot (-4)/6 = -20/3$ and $c = (16 + 25)/6 = 41/6$. The area is $\frac12 \cdot \frac32 \cdot \frac{20}{3} = 5$. 3. Here $D = 4 \cdot (-36)^3 = -186624$, and $y^2 = 81$ divides it, since $186624 = 81 \cdot 2304$. So Nagell-Lutz allows $(-3, 9)$. It is ruled out at the next step: $x(2P) = 25/4$ is not an integer.
:::

::: answer chk:cnum-torsion
1. Modulo 3, $x^3 - 25x \equiv x^3 - x$, which is 0 at $x = 0, 1, 2$. So $\tilde{E}_5(\mathbb{F}_3)$ is $O$ and three points of order 2, four points. Since $3 \nmid 2 \cdot 4 \cdot 5^6$, the torsion has order dividing 4, and it holds the four points of order at most 2. 2. Its $y$-coordinate is not 0, so it is not one of the four torsion points of @thm:cnum-torsion. 3. $12 = du^2/t^2$ with $d \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$: $d = 3$, $u = 2$, $t = 1$.
:::

::: answer chk:cnum-twists
1. $E_{10} = E_1^{(10)}$. The two curves are isomorphic over $\mathbb{Q}(\sqrt{10})$, by $x = 10X$, $y = 10\sqrt{10}\,Y$. 2. $(2/13) = -1$, so $\#E_2(\mathbb{F}_{13}) = 14 + 6 = 20$. $(3/13) = 1$, since $4^2 = 16 \equiv 3$, so $\#E_3(\mathbb{F}_{13}) = 14 - 6 = 8$. 3. $13 \equiv 5$ and $14 \equiv 6 \pmod 8$, so the root number is $-1$ and the rank is predicted odd. $17 \equiv 1 \pmod 8$, so the root number is $+1$ and the rank is predicted even.
:::

::: answer chk:cnum-tunnell
1. $x^2 + 2y^2 + 8z^2 = 3$ has the solutions $(\pm 1, \pm 1, 0)$, so $A(3) = 4$, and in the same way $B(3) = 4$. As $4 \neq 8$, 3 is not congruent. 2. $13 \equiv 5 \pmod 8$, and @prop:cnum-tunnell-zero gives $A(13) = 0$. 3. $x^2 + 4y^2 + 8z^2 = 21$ has no solution with $z = 0$, and with $z = \pm 1$ it has $(\pm 3, \pm 1)$. So $C(21) = 8$ and $D(21) = 0$. As $8 \neq 0$, 42 is not congruent.
:::

::: answer chk:cnum-known
1. Yes to both. $101$ is a prime with $101 \equiv 5 \pmod 8$, and $38 = 2 \cdot 19$ with $19 \equiv 3 \pmod 4$. Both follow from @prop:cnum-heegner. 2. That the rank of $E_n$ has the parity of the order of vanishing of the L-function, or that Ш$(E_n)$ is finite. Either one is enough. 3. The rank is positive by @thm:cnum-congruent-rank, and even by part 3 of @thm:cnum-parity. So it is at least 2.
:::

## Exercises

::: solution exr:cnum-area-six
$a = (144 - 36)/36 = 3$, $b = 2 \cdot 6 \cdot 12/36 = 4$ and $c = (144 + 36)/36 = 5$. The area is $3 \cdot 4/2 = 6$. Back: $x = 6 \cdot 4/(5 - 3) = 12$ and $y = 72/2 = 36$.
:::

::: solution exr:cnum-four
A triangle of area 4 scaled by $1/2$ has area 1, which is impossible by @thm:dio-right-triangle. So 4 is not congruent. Second way: $(x, y) \mapsto (4x, 8y)$ is an isomorphism from $E_1$ to $E_4$, the scaling with $k = 2$ of @sec:cnum-curve. $E_1$ has rank 0 by @prop:tdsc-x3-minus-x, so $E_4$ has rank 0, and 4 is not congruent by @thm:cnum-congruent-rank.
:::

::: solution exr:cnum-tunnell-one
In each of the four equations with right side 1, the terms $2y^2$, $4y^2$, $8z^2$ and $32z^2$ must vanish. So the only solutions are $(\pm 1, 0, 0)$, and $A(1) = B(1) = C(1) = D(1) = 2$. Then $A(1) \neq 2B(1)$, so 1 is not congruent. For $n = 2$ the counts are $C(1) = 2$ and $D(1) = 2$, so 2 is not congruent. Both agree with @prop:cnum-one-two-three.
:::

::: solution exr:cnum-lean
The identity is $81 = -27 + 108$. For the curve, `equation_iff` turns `Equation` into $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$, which for $a_4 = -36$ and the other $a_i = 0$ is the identity.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic
import Mathlib.Tactic.NormNum

def E6 : WeierstrassCurve ℚ := ⟨0, 0, 0, -36, 0⟩

example : (9 : ℚ) ^ 2 = (-3) ^ 3 - 36 * (-3) := by norm_num

example : E6.toAffine.Equation (-3) 9 := by
  rw [WeierstrassCurve.Affine.equation_iff]
  norm_num [E6]
```
:::

::: solution exr:cnum-thirty-four
$(-2)^3 - 34^2 \cdot (-2) = -8 + 2312 = 2304 = 48^2$. The triple is $a = (4 - 1156)/48 = -24$, $b = 2 \cdot 34 \cdot (-2)/48 = -17/6$ and $c = (4 + 1156)/48 = 145/6$. So the triangle is $24$, $17/6$, $145/6$, with area $24 \cdot 17/12 = 34$. Also $576 + 289/36 = 21025/36 = (145/6)^2$.
:::

::: solution exr:cnum-area-seven
$a = (625 - 49)/120 = 24/5$, $b = 2 \cdot 7 \cdot 25/120 = 35/12$ and $c = (625 + 49)/120 = 337/60$, the triangle of @fig:cnum-opening. For $(35/12, 24/5, 337/60)$, $c - a = (337 - 175)/60 = 27/10$. So $x = 7 \cdot (24/5)/(27/10) = 112/9$ and $y = 98/(27/10) = 980/27$, the point that the search finds.
:::

::: solution exr:cnum-counts-five-eleven
For 5: $z = 0$ in both forms, and $x^2 + 2y^2 = 5$ has no solution, since $5$ and $3$ are not squares. So $A(5) = B(5) = 0$, and the criterion holds, as it must since 5 is congruent. For 11: $x^2 + 2y^2 = 11$ gives $(\pm 3, \pm 1)$, and with $z = \pm 1$, $x^2 + 2y^2 = 3$ gives $(\pm 1, \pm 1)$. So $A(11) = 4 + 8 = 12$, and $B(11) = 4$ from $z = 0$. As $12 \neq 8$, 11 is not congruent.
:::

::: solution exr:cnum-progression
If $(a, b, c)$ has area $n$, take $r = c/2$. Then $r^2 \pm n = (a^2 + b^2 \pm 2ab)/4 = ((a \pm b)/2)^2$. Conversely, let $r^2 - n = p^2$ and $r^2 + n = q^2$ with $p, q \geq 0$. Put $a = q - p$, $b = q + p$ and $c = 2r$. Then $a^2 + b^2 = 2(p^2 + q^2) = 4r^2 = c^2$ and $ab = q^2 - p^2 = 2n$, so $a, b > 0$ and the area is $n$. For 6: $r = 5/2$ gives $1/4$, $25/4$, $49/4$. For 7: $r = 337/120$ gives the squares of $113/120$, $337/120$, $463/120$.
:::

::: solution exr:cnum-torsion-five
(a) Modulo 3 the curve is $y^2 = x^3 - x$, and $\tilde{E}_5(\mathbb{F}_3) = \{O, (0, 0), (1, 0), (2, 0)\}$. As $3 \nmid 2 \cdot 4 \cdot 5^6$, @thm:tors-reduction-injective gives a torsion of order dividing 4. It holds $O$, $(0, 0)$, $(\pm 5, 0)$, so it is these four points. (b) $P$ has $y = 6 \neq 0$, so it is not torsion. (c) The tangent slope is $(3 \cdot 16 - 25)/12 = 23/12$, so $x(2P) = 529/144 + 8 = 1681/144 = (41/12)^2$ and $y(2P) = -62279/1728$. Its triple is $(-1519/492, -4920/1519, -3344161/747348)$, and $\frac12 \cdot \frac{1519}{492} \cdot \frac{4920}{1519} = 5$.
:::

::: solution exr:cnum-twist-five
For $E_1$, $x^3 - x$ takes the values $0, 0, 1, 4, 0$ at $x = 0, \dots, 4$. So $E_1(\mathbb{F}_5)$ is $O$, $(0, 0)$, $(1, 0)$, $(4, 0)$, $(2, \pm 1)$, $(3, \pm 2)$, eight points. For $E_2$, $x^3 - 4x$ takes $0, 2, 0, 0, 3$, and 2 and 3 are not squares, so there are 4 points. $E_3$ is $E_2$ modulo 5, since $9 \equiv 4$, and $E_4$ is $E_1$, since $16 \equiv 1$. By @thm:cmul-gaussian-count, $5 = (-1)^2 + 2^2$ with $-1 + 2 \equiv 1 \pmod 4$, so $a_5(E_1) = -2$. The formula gives $6 + 2 = 8$ for $n = 1, 4$, where $(n/5) = 1$, and $6 - 2 = 4$ for $n = 2, 3$.
:::

::: solution exr:cnum-scaling
The point of $(ka, kb, kc)$ on $E_{nk^2}$ is $(nk^2 \cdot kb/(k(c - a)), \ 2n^2k^4/(k(c - a)))$, which is $(k^2x, k^3y)$ for the point $(x, y)$ of $(a, b, c)$. For $(3, 4, 5)$ and $k = 2$: the point $(12, 36)$ of $E_6$ goes to $(48, 288)$, and $(6, 8, 10)$ gives $x = 24 \cdot 8/4 = 48$ and $y = 2 \cdot 576/4 = 288$.
:::

::: solution exr:cnum-compute
(a) There are 608 squarefree $n < 1000$. The criterion fails for 247 of them: 76 in the class 1, 82 in the class 2, 89 in the class 3, and none in the classes 5, 6 and 7. (b) For $n \leq 50$ it fails for 1, 2, 3, 10, 11, 17, 19, 26, 33, 35, 42 and 43. All of them except 17 have Selmer rank $s = 0$, and 17 has $s = 2$. So Tunnell's theorem adds exactly 17 to the list of Chapter 5. (c) It holds for 53 numbers. Below 300 they are 34, 41, 65, 137, 138, 145, 154, 161, 194, 210, 219, 226, 257, 265, 291 and 299. From 300 to 599 they are 313, 323, 330, 353, 371, 386, 395, 410, 426, 434, 442, 457, 465, 505, 514, 546 and 561. From 600 on they are 602, 609, 651, 658, 674, 689, 721, 723, 731, 761, 777, 793, 866, 889, 890, 905, 915, 985, 987 and 995.
:::

::: solution exr:cnum-triangles-points-proof
(a) $t^2 = (c - a)^2/b^2 = (c - a)/(c + a)$, since $b^2 = (c - a)(c + a)$. So $(1 - t^2)/(1 + t^2) = 2a/2c = a/c$, and $2t/(1 + t^2) = 2(c - a)/b \cdot (c + a)/(2c) = b/c$. (b) $ab = c^2 \cdot 2t(1 - t^2)/(1 + t^2)^2 = 2n$, so $c^2t(1 - t^2) = n(1 + t^2)^2$. Then $x^3 - n^2x = n^3(1 - t^2)/t^3 = n^4(1 + t^2)^2/(c^2t^4) = y^2$. (c) $x = n/t = nb/(c - a)$. By (a), $c - a = 2t^2c/(1 + t^2)$, so $y = n^2(1 + t^2)/(t^2c) = 2n^2/(c - a)$. (d) For $(x, y)$ with $y \neq 0$ we have $x \neq 0$. Put $t = n/x$ and $c = n^2(1 + t^2)/(t^2y) = (x^2 + n^2)/y$. Then (a) gives $a = c(1 - t^2)/(1 + t^2) = (x^2 - n^2)/y$ and $b = 2tc/(1 + t^2) = 2nx/y$, which is @eq:cnum-to-triangle.
:::

::: solution exr:cnum-torsion-proof
(a) By Mazur's theorem a torsion group with four points of order at most 2 is $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2N\mathbb{Z}$ with $N \leq 4$. For $N = 2$ or $4$ it has a point of order 4, and for $N = 3$ a point of order 3. (b) By @eq:tors-double-x, $x(2P) = (x^2 + n^2)^2/(4y^2) > 0$. So $x(2P) \neq 0, -n$. If $x(2P) = n$, then $(x^2 + n^2)^2 = 4n(x^3 - n^2x)$, which is $(x^2 - 2nx - n^2)^2 = 0$. So $x = n(1 \pm \sqrt2)$, which is not rational. (c) With $a = -n^2$ and $b = 0$, $\psi_3 = 3x^4 - 6n^2x^2 - n^4$. Its roots have $x^2 = n^2(3 \pm 2\sqrt3)/3$, which is not rational. (d) So $N = 1$, and the torsion has order 4.
:::

::: solution exr:cnum-twist-count-proof
(a) $(x, y) \mapsto (m^2x, m^3y)$ maps $y^2 = x^3 - x$ to $y^2 = x^3 - m^4x = x^3 - n^2x$. (b) If $f(x) = 0$, each equation has the one solution $y = 0$. If $f(x)$ is a nonzero square, $y^2 = f(x)$ has 2 solutions and $y^2 = f(x)/n$ none, since $f(x)/n$ is not a square. If $f(x)$ is not a square, it is the other way round. (c) Summing over $x$ gives $2p$ affine points on the two curves, and each has one point $O$. The curve $ny^2 = x^3 - x$ is isomorphic to $E_n$ by the third fact of @sec:cnum-twists. So $\#E_n(\mathbb{F}_p) = 2p + 2 - (p + 1 - a_p) = p + 1 + a_p$, which is @eq:cnum-twist-count for $(n/p) = -1$. In case (a), $\#E_n(\mathbb{F}_p) = p + 1 - a_p$.
:::

::: solution exr:cnum-congruent-rank-proof
(a) A triangle of area $n$ gives a point $P$ with $y \neq 0$. By @thm:cnum-torsion it is not torsion, so the rank is positive. (b) For $(6, 8, 10) = 2(3, 4, 5)$ we get $q = 2$, so $r = 2$, and $r^2 = 4$ divides $n = 24$. The step "$r = 1$" fails. Then $c = 10$ and $x(2P) = 25$ is an integer, so Nagell-Lutz says nothing. The reduction replaces $E_{24}$ by $E_6$ and the triangle by $(3, 4, 5)$, where $c = 5$ is odd.
:::

::: solution exr:cnum-fermat1670
(a) $(X^2/Y^2)^3 - X^2/Y^2 = X^2(X^4 - Y^4)/Y^6 = (XZ/Y^3)^2$. (b) If $ab = 2$ and $a^2 + b^2 = c^2$, then $c^4 - 2^4 = (a^2 + b^2)^2 - 4a^2b^2 = (a^2 - b^2)^2$. Multiplying by $d^4$, for $d$ a common denominator, gives a solution in integers, and $a^2 \neq b^2$ since $a^2 = 2$ has no rational solution. With $X = c$ and $Y = 2$, the point of (a) has $x = c^2/4$, which is $x(2P)$ for the point $P$ of $(a, b, c)$ by @thm:cnum-triangles-points. (c) Fermat shows that a triangle with square area gives a smaller triangle of the same kind, and repeats. Scaled, such a triangle has area 1, so it is a point $P$ of $E_1$ with $y \neq 0$, and (b) turns it into $2P$. His smaller triangle matches a point of smaller height, as the step from $2P$ back to $P$ does. Since $E_1(\mathbb{Q})$ has only the four points of order at most 2 (@prop:tdsc-x3-minus-x), no such $P$ exists.
:::

::: solution exr:cnum-tunnell1983
(a) The product gives these values of $g_1, g_3, \dots, g_{39}$:

$$ 1, 2, 0, 0, 1, -2, 0, 0, -4, -2, 0, 0, -3, 0, 0, 0, 4, -4, 0, 0 . $$

For example $A(17) - 2B(17) = 16 - 8 = 8 = -2 \cdot (-4)$. A machine check confirms $A(n) - 2B(n) = -2g_n$ for all odd $n < 600$, and $g_n = 0$ for even $n$. (b) With $h = q\prod(1 - q^{8k})(1 - q^{16k})\sum q^{4m^2} = \sum h_n q^n$, the same check gives $C(n) - 2D(n) = -2h_n$ for odd $n < 600$. For instance $h_{21} = -4$ and $C(21) - 2D(21) = 8$. (c) Tunnell proves that for odd squarefree $n$, $L(E_n, 1)$ is $g_n^2/\sqrt{n}$ times a nonzero constant, and that a similar formula with $h_{n/2}$ holds for even $n$. So $L(E_n, 1) = 0$ exactly when the criterion holds. With the theorem of Coates and Wiles this gives parts 1 and 2 of @thm:cnum-tunnell, and the conjecture gives part 3.
:::
