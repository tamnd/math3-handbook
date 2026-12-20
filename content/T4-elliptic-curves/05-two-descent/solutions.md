---
title: Solutions
---

## Check yourself

::: answer chk:tdsc-map
1. $-12 = -3 \cdot 2^2$ is $-3$, $50 = 2 \cdot 5^2$ is 2, and $-1/8 = -8/8^2$ is $-2$.
2. $T_1 + T_2 = T_3$, so $\delta(T_1 + T_2) = \delta(T_3) = (-6, -12) = (-6, -3)$. The product is $(-1, -6)(6, 2) = (-6, -12)$, the same class. 3. $\delta$ depends only on $x$, and $-P = (x, -y)$ has the same $x$.
:::

::: answer chk:tdsc-candidates
1. The products are $(e_1 - e_2)(e_1 - e_3) = -1$ and $(e_2 - e_1)(e_2 - e_3) = 2$. So $d_1 \in \{1, -1\}$ and $d_2 \in \{\pm 1, \pm 2\}$. 2. $16 = 2^{r + 2}$, so $r = 2$. 3. The equations are $v^2 - u^2 = t^2$ and $u^2 + w^2 = t^2$. The point $(u, v, w, t) = (0, 1, 1, 1)$ lies on it, and it maps to $T_1 = (0, 0)$.
:::

::: answer chk:tdsc-local
1. In $\mathbb{Q}_2$ only 17 is a square: $3 \equiv 3$ and $-1 \equiv 7 \pmod 8$, and 6 has odd valuation. In $\mathbb{Q}_3$ none is: 2 and $-1 \equiv 2$ are not squares modulo 3, and 3 has odd valuation.
2. No. The first equation is $-u^2 - v^2 = 2t^2$, which over $\mathbb{R}$ forces $u = v = t = 0$, and then the second gives $w = 0$. This agrees with the test $d_1d_2 > 0$. 3. The equations are homogeneous, so a point may be scaled by a power of $p$.
:::

::: answer chk:tdsc-examples
1. $\delta(T_1) = (-100, -10) = (-1, -10)$, $\delta(T_2) = (10, 200) = (10, 2)$, and $\delta(T_3) = (-10, -20) = (-10, -5)$.
2. $(-4)^3 + 100 = 36 = 6^2$. The tangent at $(-4, 6)$ has slope $(48 - 25)/12 = 23/12$, so $x(2P) = 529/144 + 8 = 1681/144$. This is $c^2/4$ with $c = 41/6$, the hypotenuse of the triangle with legs $3/2$ and $20/3$, of area 5.
3. $18^3 - 36 \cdot 18 = 5184 = 72^2$, and $\delta(18, 72) = (18, 12) = (2, 3)$.
:::

::: answer chk:tdsc-isogeny
1. The partner is $y^2 = x^3 - 20x$, and $\bar{\alpha}(\bar{T}) = -20$, which is $-5$. 2. The classes $-1$ and $-7$: for them both terms of $dM^4 + (7/d)e^4$ are negative. 3. $2^r = 2 \cdot 2/4 = 1$, so $r = 0$.
:::

::: answer chk:tdsc-selmer
1. Here $32 = 2^{s+2}$, so $s = 3$, and the point gives $f \geq 1$. So $r$ is 1, 2 or 3. 2. A rational point of a covering is a point over $\mathbb{R}$ and over every $\mathbb{Q}_p$. 3. With $x = 0$ and $z = 1$, $4y^3 = -5$, and $y = -(5/4)^{1/3}$ is real.
:::

## Exercises

::: solution exr:tdsc-image-origin
Here $\delta(0, 0) = ((e_1 - e_2)(e_1 - e_3), \, 0 - 1) = (-1, -1)$. Next $\delta(1, 0) = (1, (e_2 - e_1)(e_2 - e_3)) = (1, 2)$, and $\delta(-1, 0) = (-1, -2)$. The product is $(1, 4)$, which is $(1, 1)$ modulo squares, as $T_1 + T_2 + T_3 = O$ requires.
:::

::: solution exr:tdsc-divisors
The divisors of 2 are $\pm 1$, $\pm 2$, and those of 6 are $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$. There are $4 \cdot 8 = 32$ candidates. Half of them have $d_1d_2 > 0$, since changing the sign of $d_2$ swaps the two halves. So 16 pass.
:::

::: solution exr:tdsc-real-conic
The point $(x, y) = (0, 1)$ is rational, so the first equation is soluble over $\mathbb{Q}$ and over $\mathbb{R}$. In the second, $2x^2 + y^2 = -1$ has a positive left side, so there is no real solution.
:::

::: solution exr:tdsc-covering-x3-x
With $d_1 = 1$ and $d_2 = 2$, the equations are $u^2 - 2v^2 = t^2$ and $u^2 - 2w^2 = -t^2$. With $v = 0$ the first gives $u = t$, and then $2w^2 = 2t^2$. So $(u, v, w, t) = (1, 0, 1, 1)$ is a point. It maps to $(e_1 + d_1u^2, d_1d_2uvw) = (1, 0) = T_2$, and indeed $\delta(T_2) = (1, 2)$.
:::

::: solution exr:tdsc-lean-mod8
`ZMod 8` is a finite type with decidable equality, so `decide` checks the eight values.

```lean
import Mathlib.Data.ZMod.Basic

/-- 3 is not a square modulo 8. -/
example : ∀ x : ZMod 8, x ^ 2 ≠ 3 := by decide

/-- The squares modulo 8 are 0, 1 and 4. -/
example : ∀ x : ZMod 8, x ^ 2 = 0 ∨ x ^ 2 = 1 ∨ x ^ 2 = 4 := by decide

/-- 2 is not a square modulo 8. -/
example : ∀ x : ZMod 8, x ^ 2 ≠ 2 := by decide
```

The first fact is the case $p = 2$ of @prop:tdsc-local-test for the unit 3. The list of squares is behind every parity argument of @prop:tdsc-n2-n3 and @prop:tdsc-n6. The third fact ends the argument for $C_{1,2}$ of $y^2 = x^3 - 4x$ in @sec:tdsc-local.
:::

::: solution exr:tdsc-x3-4x-isogeny
Here $a = 0$ and $b = -4$, so the candidates for $\alpha$ are $\pm 1$, $\pm 2$. All are hit: $\alpha(T) = -4 \equiv -1$, $\alpha(2, 0) = 2$, $\alpha(-2, 0) = -2$. The partner has $\bar{a} = 0$ and $\bar{b} = 16$, so it is $y^2 = x^3 + 16x$, and $\bar{\alpha}(\bar{T}) = 16 \equiv 1$. For $d < 0$ the quartic $dM^4 + (16/d)e^4$ is negative. For $d = 2$ it is $N^2 = 2M^4 + 8e^4$. Then $N = 2N_1$ and $2N_1^2 = M^4 + 4e^4$, so $M = 2M_1$ is even. This gives $N_1^2 = 8M_1^4 + 2e^4$, so $N_1 = 2N_2$ and $2N_2^2 = 4M_1^4 + e^4$. So $e$ is even, against $\gcd(M, e) = 1$. So $\bar{\alpha}$ has image $\{1\}$ and $2^r = 4 \cdot 1/4 = 1$, so $r = 0$.
:::

::: solution exr:tdsc-x3-9x-isogeny
The candidates for $\alpha$ are $\pm 1$, $\pm 3$, and all are hit: $\alpha(T) = -9 \equiv -1$, $\alpha(3, 0) = 3$, $\alpha(-3, 0) = -3$. On $y^2 = x^3 + 36x$, $\bar{\alpha}(\bar{T}) = 36 \equiv 1$, and the negative classes fail the real test. For $d = 3$, $N^2 = 3M^4 + 12e^4$ gives $N = 3N'$ and $3N'^2 = M^4 + 4e^4$. Since fourth powers are 0 or 1 modulo 3, 3 divides $M$ and $e$. For $d = 6$, $N^2 = 6M^4 + 6e^4$ makes 3 divide $N$, then $M^4 + e^4$, and again $M$ and $e$. For $d = 2$, $N^2 = 2M^4 + 18e^4$ gives $N = 2N_1$ and $2N_1^2 = M^4 + 9e^4$. So $M$ and $e$ are both odd, $M^4 + 9e^4 \equiv 10 \pmod{16}$, and $N_1^2 \equiv 5 \pmod 8$, which is impossible. So $2^r = 4 \cdot 1/4$, and $r = 0$, as in @prop:tdsc-n2-n3.
:::

::: solution exr:tdsc-grid-36
(a) A cell fails the real test when $d_1d_2 < 0$, which happens for 32 of the 64 cells. (b) $x = 18$ gives $18^3 - 648 = 72^2$ and $\delta = (18, 12) = (2, 3)$. $x = 12$ gives $1728 - 432 = 36^2$ and $\delta = (12, 6) = (3, 6)$. $x = -2$ gives $-8 + 72 = 8^2$ and $\delta = (-2, -8) = (-2, -2)$. (c) $(2, 1) = (2, 3)(1, 3)$ modulo squares. If $(2, 1)$ were hit, so would be $(1, 3) = (2, 1)(2, 3)$, since the image is a group. The proof of @prop:tdsc-n6 shows that $C_{1,3}$ has no 2-adic point.
:::

::: solution exr:tdsc-x3-5x
For $d < 0$ both terms of $dM^4 + (5/d)e^4$ are negative, so $\alpha$ has image $\{1, 5\}$, with $5 = \alpha(T)$. On $y^2 = x^3 - 20x$, $\bar{\alpha}(\bar{T}) = -20 \equiv -5$, and $(-4, 4)$ is a point, since $-64 + 80 = 16$, with $\bar{\alpha} = -4 \equiv -1$. So the image of $\bar{\alpha}$ contains $\{1, -1, 5, -5\}$, and the other coset contains 2. For $d = 2$ the quartic is $N^2 = 2M^4 - 10e^4$. If 5 does not divide $M$, then $N^2 \equiv 2M^4 \equiv 2 \pmod 5$, but the squares modulo 5 are 0, 1 and 4. If 5 divides $M$, it divides $N$, then 25 divides $10e^4$, and 5 divides $e$. So $2^r = 2 \cdot 4/4 = 2$ and $r = 1$. The point $(1/4, 9/8)$ is not integral, so it has infinite order by @thm:tors-nagell-lutz.
:::

::: solution exr:tdsc-n7
$25^3 - 49 \cdot 25 = 15625 - 1225 = 14400 = 120^2$. Then $\delta(25, 120) = (25, 18) = (1, 2)$. Here $4a^3 + 27b^2 = 4 \cdot (-49)^3 = -470596$, and $120^2 = 14400$ does not divide it, since $470596/14400$ is not an integer. So $(25, 120)$ is not a torsion point, and $E_7$ has rank at least 1. A point with $y \neq 0$ gives a triangle by Chapter 11, so 7 is congruent; the triangle with sides $35/12$, $24/5$ and $337/60$ has area 7.
:::

::: solution exr:tdsc-congruent-table
The test `TestCongruentTable` of `examples/T4/descent` runs @alg:tdsc-rank for all 31 squarefree $n \leq 50$. The Selmer rank is 1 for $n = 5$, 6, 7, 13, 14, 15, 21, 22, 23, 29, 30, 31, 37, 38, 39, 46, 47, and 2 for $n = 17$, 34, 41. It is 0 for the other 11. With $B = 100$ the program finds $f = s$ except at $n = 17$, 23, 37 and 47, where $f = 0$.

Raising the bound closes 23, 37 and 47. For $n = 23$ the pair $(1, 2)$ needs $u = 205/17$, so $B = 205$ suffices, and the point has $x = 42025/289$. For $n = 37$ the pair $(-1, -1)$ is hit at $u = 42/145$, and for $n = 47$ the pair $(1, 2)$ at $u = 4105/511$. No bound closes $n = 17$. There Ш$[2]$ has order 4, as in @sec:tdsc-selmer, and the rank is 0.
:::

::: solution exr:tdsc-doubling
Shift $x$ so that $e_1 = 0$. Then $f(x) = x^3 + ax^2 + bx$ with $a = -(e_2 + e_3)$ and $b = e_2e_3 = (e_1 - e_2)(e_1 - e_3)$. The tangent at $P$ has slope $\lambda = f'(x)/(2y)$, and $x(2P) = \lambda^2 - a - 2x$. So
$$ 4y^2\,x(2P) = (3x^2 + 2ax + b)^2 - 4(x^3 + ax^2 + bx)(2x + a) = x^4 - 2bx^2 + b^2 = (x^2 - b)^2 . $$
Shifting back gives the formula. So $x(2P) - e_1$ is a square, or 0 when $2P = T_1$, where the special value $\varphi_1(T_1) = b$ is a square because $x^2 = b$. At $P = (-3, 9)$, $(x - e_1)^2 - (e_1 - e_2)(e_1 - e_3) = 9 + 36 = 45$, and $45^2/(4 \cdot 81) = 25/4 = x(2P)$.
:::

::: solution exr:tdsc-rational-roots
If $y^2 = \prod (x - e_i)$, then $(c^3y)^2 = \prod (c^2x - c^2e_i)$, so $(c^2x, c^3y)$ lies on $E' : Y^2 = \prod (X - c^2e_i)$. The roots $c^2e_i = c(ce_i)$ are integers. The map has the inverse $(X, Y) \mapsto (X/c^2, Y/c^3)$, and it is an admissible change of variables, so it is an isomorphism of groups. Now $c^2x - c^2e_i = c^2(x - e_i)$, and the special values change by $c^4$. Both are the same classes modulo squares, so $\delta'$ of the image is $\delta$ of the point. So $\delta(E(\mathbb{Q})) = \delta'(E'(\mathbb{Q}))$ is finite, and $E(\mathbb{Q}) \cong E'(\mathbb{Q})$ has the rank given by @thm:tdsc-rank-formula.
:::

::: solution exr:tdsc-torsion-index
By Mordell's theorem (@thm:mord-mordell) and @thm:fab-structure, $E(\mathbb{Q}) \cong T \times \mathbb{Z}^r$ with $T$ finite. Then $E(\mathbb{Q})/2E(\mathbb{Q}) \cong T/2T \times (\mathbb{Z}/2\mathbb{Z})^r$. Multiplication by 2 on $T$ has kernel $T[2]$ and image $2T$, so $|T/2T| = |T|/|2T| = |T[2]|$. Every point with $2P = O$ is a torsion point, so $|T[2]| = t$. A curve with one rational point of order 2 has $t = 2$, so $|E(\mathbb{Q})/2E(\mathbb{Q})| = 2^{r+1}$.
:::

::: solution exr:tdsc-odd-classes
(a) Write $\xi = p^k\epsilon$. By @prop:tdsc-local-test the class of $\xi$ depends only on $k$ modulo 2 and on whether $\epsilon$ is a square modulo $p$. If it is not, $\epsilon/c$ is, so $\epsilon$ has the class of $c$. So the classes are those of 1, $c$, $p$ and $cp$, and they are distinct. (b) Take $c = 2$. The numbers 10, 15 and $1/5$ have odd valuation, so they are not squares. $-1 \equiv 4 = 2^2$ and $6 \equiv 1 \pmod 5$, so $-1$ and 6 are squares. (c) $-1$ is a unit, so it is a square in $\mathbb{Q}_p$ exactly when it is a square modulo $p$. By @thm:qres-euler-criterion, this holds exactly when $(-1)^{(p-1)/2} = 1$, that is, when $p \equiv 1 \pmod 4$.
:::

::: solution exr:tdsc-alpha-first
Here $e_1 = 0$, so $\varphi_1(P) = x - e_1 = x = \alpha(P)$ for $P \neq O, T_1$. Also $\alpha(O) = 1 = \varphi_1(O)$, and $\alpha(T_1) = b = -n^2 = (e_1 - e_2)(e_1 - e_3) = \varphi_1(T_1)$. So $\alpha$ is the first component of $\delta$, and its image is the set of first components of $\delta(E(\mathbb{Q}))$. For $n = 6$ the first components of the eight pairs of @prop:tdsc-n6 are 1, $-1$, 6, $-6$, $-3$, 3, $-2$, 2. These are the eight classes found for $\alpha$ in @sec:tdsc-isogeny.
:::

::: solution exr:tdsc-selmer-cubic-local
Over $\mathbb{R}$, $(0, -(5/4)^{1/3}, 1)$ is a point. Over $\mathbb{Q}_2$, put $x = y = 1$ and $g(z) = 5z^3 + 7$. Then $g(1) = 12$ is even and $g'(1) = 15$ is odd, so @thm:zn-hensel lifts $z = 1$ to a root in $\mathbb{Z}_2$. Over $\mathbb{Q}_5$, put $y = 1$, $z = 0$ and $g(x) = 3x^3 + 4$. Then $g(3) = 85 \equiv 0 \pmod 5$ and $g'(3) = 81$ is prime to 5, so $x = 3$ lifts.

Over $\mathbb{Q}_3$ the derivative of $g(y) = 4y^3 + 5$ is $12y^2$, always divisible by 3, so Hensel lifting does not apply at once. But $g(7) = 1377 = 3^4 \cdot 17$. Put $y = 7 + 3s$. Then $g(7 + 3s) = 9h(s)$ with
$$ h(s) = 12s^3 + 84s^2 + 196s + 153 . $$
Here $h(0) = 153 = 9 \cdot 17$ and $h'(0) = 196$ is prime to 3, so $s = 0$ lifts to a root in $\mathbb{Z}_3$, and $(0, 7 + 3s, 1)$ is a point.
:::

::: solution exr:tdsc-quartic-model
(a) Put $t = 1$ and $v = 3 + m(u - 1)$. Substituting into $v^2 - 3u^2 = 6$ and dividing by $u - 1$ gives $u - 1 = 6(1 - m)/(m^2 - 3)$. With $m = M/N$ this gives
$$ u = M^2 - 6MN + 3N^2 , \quad v = -3M^2 + 6MN - 9N^2 , \quad t = M^2 - 3N^2 , $$
and one checks that $v^2 - 3u^2 = 6t^2$ identically. (b) Then $w^2 = 2t^2 - u^2$, which expands to
$$ w^2 = M^4 + 12M^3N - 54M^2N^2 + 36MN^3 + 9N^4 . $$
(c) At $(M, N) = (1, 0)$, $w = \pm 1$ and $(u, v, t) = (1, -3, 1)$. The map $(x, y) = (-3u^2/t^2, \, 3uvw/t^3)$ gives $(-3, \mp 9)$, the points $\mp P$. At $(M, N) = (1, 5)$ the quartic is $8836 = 94^2$, with $(u, v, t) = (46, -198, -74)$. This gives $x = -3(23/37)^2 = -1587/1369$, the $x$-coordinate of $3P$. Both images have $\delta = (-3, -1)$, since $3P = P + 2P$.
:::
