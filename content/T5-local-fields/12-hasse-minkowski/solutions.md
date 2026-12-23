---
title: Solutions
---

## Check yourself

::: answer chk:lhmk-opening
1. With $m = 1$ we get $s = -\frac{22}{12} = -\frac{11}6$ and the point $\left(-\frac13, -\frac43\right)$. Up to signs this is the solution $(1, 4, 3)$.
2. The places $\infty$, $2$, $3$, $5$ and $11$. By the product formula of the next section one of them is free. A small solution is $(1, 1, 1)$.
3. Let $(x, y, z, w)$ be a primitive zero in $\mathbb{Z}_2$. If $w$ is odd, then $15w^2 \equiv 7 \pmod 8$, and a sum of three squares is never $7$ modulo $8$. If $w$ is even, then $4$ divides $x^2 + y^2 + z^2$, so $x$, $y$ and $z$ are even. This is a contradiction.
:::

::: answer chk:lhmk-product-formula
1. At $\infty$ the sign is $1$. At $2$ we have $10 = 2 \cdot 5$ and $21 \equiv 5 \pmod 8$, so the exponent is $e(5)e(21) + o(21) = 0 + 1$ modulo $2$, and the sign is $-1$. At $3$ it is $\left(\frac{10}3\right) = 1$, at $5$ it is $\left(\frac{21}5\right) = 1$, and at $7$ it is $\left(\frac{10}7\right) = \left(\frac37\right) = -1$. The product is $1$.
2. As $5 \equiv 1 \pmod 4$, the sign at $2$ is $1$. So the signs at $5$ and $103$ are equal: $\left(\frac5{103}\right) = \left(\frac{103}5\right) = \left(\frac35\right) = -1$.
3. The conic has a point at both places or at none of them.
:::

::: answer chk:lhmk-given-symbols
1. For example $x = 6$. At $3$ the sign is $\left(\frac53\right) = -1$, at $2$ it is $(-1)^{o(5)} = -1$, and at $5$ it is $\left(\frac65\right) = 1$.
2. For $3$ and $\infty$ take $x = -3$. The sign at $3$ is $\left(\frac{-1}3\right) = -1$, and at $2$ it is $1$, because $-3 \equiv 1 \pmod 4$. For $5$ and $7$ there is none: $-1$ is a square in $\mathbb{Q}_5$, so $(-1, x)_5 = 1$ for all $x$.
3. The number $t$ is the product of the primes in $T$, and so $T$ must be finite. The formula $(a_i, x)_\ell = \left(\frac{a_i}\ell\right)$ is for odd $\ell$. In Case 1 this is no loss, since $2 \in S$.
:::

::: answer chk:lhmk-theorem
1. For rank $4$ it is in the proof of @thm:lhmk-given-symbols. The step from rank $4$ to rank $5$ uses only weak approximation. But the induction starts with rank $4$, so Dirichlet's theorem is needed there too.
2. For example $10 = 3^2 + 1^2 = 3 \cdot 1^2 + 7 \cdot 1^2$.
3. For rank $4$ the form $g$ is a unit form of rank $2$ at the places outside of $S$. It has a zero only if minus its discriminant is a square modulo $p$. At all other places the value $c$ must be chosen with care, and there are infinitely many of them.
:::

::: answer chk:lhmk-consequences
1. For all $c \geq 1$. The form has rank $5$ and is indefinite. This is Meyer's theorem.
2. No. Both have the discriminant $6$. The first form has only the signs $(1, 6)_v = 1$. For the second, $(2, 3)_3 = \left(\frac23\right) = -1$.
3. No. As $d = 1$ is a square at each prime, a zero needs $\varepsilon_p = (-1, -1)_p$ for all $p$. Then $\varepsilon_2 = -1$ and $\varepsilon_p = 1$ for the other primes. For a positive definite form $\varepsilon_\infty = 1$. So the product of all signs is $-1$, and this is not possible.
:::

::: answer chk:lhmk-three-squares
1. $96 = 4^2 \cdot 6$ and $1000 = 4 \cdot 250$ are sums of three squares. $112 = 4^2 \cdot 7$ and $2023 = 8 \cdot 252 + 7$ are not.
2. The near point is $y = (1, 0)$. With $t = 5$ and $x = (7, 1)$ we get $a = 1 - 2 = -1$, $b = 2 \cdot 2 \cdot 5 - 2 \cdot 7 = 6$ and $t' = -5 + 6 = 1$. The new point is $-(7, 1) + 6(1, 0) = (-1, -1)$.
3. It holds for $x^2 + y^2$ with the bound $\frac12$ and for $x^2 + 2y^2$ with the bound $\frac34$. For $x^2 + 3y^2$ it fails: at $\left(\frac12, \frac12\right)$ the smallest value is $\frac14 + \frac34 = 1$. For $x^2 + xy + y^2 = \left(x + \frac y2\right)^2 + \frac34y^2$ we first choose the second coordinate and then the first one. This gives at most $\frac14 + \frac3{16} < 1$, so it holds.
:::

::: answer chk:lhmk-failure
1. That $2$ is a square is used to show that $y$ is a square modulo $17$, also if $y$ is even. That $2$ is not a fourth power gives the contradiction at the end.
2. Modulo $7$ we have $17 \equiv 3$, and $(1, 2, 0)$ is a solution, since $2 \cdot 4 = 8 \equiv 1$. Modulo $11$ we have $17 \equiv 6$, and $(1, 5, 1)$ is one: $2 \cdot 25 = 50 \equiv 6$ and $1 - 6 = -5 \equiv 6$.
3. Yes. Take $x = 1$. We need $y^2 = -8$, and $-8 \equiv 9 = 3^2 \pmod{17}$. So $-8$ is a square in $\mathbb{Z}_{17}$.
:::

::: answer chk:lhmk-integral
1. Both discriminants are $-20$: $0 - 4 \cdot 5$ and $4 - 4 \cdot 6$. They are not equivalent over $\mathbb{Q}$. The diagonal form of the second one is $\langle 2, 10 \rangle$, because $2x^2 + 2xy + 3y^2 = 2\left(x + \frac y2\right)^2 + \frac52y^2$ and $\frac52 = 10 \cdot \frac14$. The sign $(2, 10)_5 = \left(\frac25\right)$ is $-1$, and $(1, 5)_5 = 1$.
2. The vector $\left(1, \frac12\right)$ has the value $1 + \frac12 + \frac64 = 3$.
3. In $\mathbb{Z}_2$ it is solvable. The form is equivalent to $2x^2 + xy + 3y^2$ over $\mathbb{Z}_2$, and this form has the value $2$ at $(1, 0)$. In $\mathbb{Z}$ it is not: $(2x + y)^2 + 23y^2 = 8$ has no solution.
:::

::: answer chk:lhmk-computing
1. The first form has no zero. At $p = 2$ we have $d = 1$, and $\varepsilon_2$ is not $(-1, -1)_2$. At $p = 3$ there is no zero either, since $x^2 + y^2$ represents no number with odd valuation at $3$. The second form has no zero at $p = 2$. The number $28$ is $7$ times a square, so this is @ex:lhmk-one-bad-place.
2. Take $t = 3$. Then $9 - 2 = 7 \cdot 1 \cdot 1^2$, so $b_1 = m = 1$ and $(x_1, y_1, z_1) = (0, 1, 1)$. We get $(x, y, z) = (1, 1, 3)$, and $2 + 7 = 9$.
3. By @thm:lqfm-isotropy each form of rank at least $5$ has a zero in each $\mathbb{Q}_p$.
:::

## Exercises

::: solution exr:lhmk-two-conics
1. The solution $(2, 1, 1)$ has $12 + 7 = 19$.
2. There is no solution. Suppose that $(x, y, z)$ is a solution in whole numbers without a common factor. Modulo $3$ we get $2x^2 + 2y^2 \equiv 0$, so $x \equiv y \equiv 0$, because $-1$ is not a square modulo $3$. Then $9$ divides $21z^2$, and $3 \mid z$, a contradiction. (The second bad prime is $11$.)
:::

::: solution exr:lhmk-bad-places
The form is $\langle 1, 1, -21 \rangle$, and its sign at $v$ is $(21, 21)_v = (21, -1)_v$ by @eq:lqfm-ternary. It is $1$ for $v = \infty$. For $v = 3$ it is $\left(\frac{-1}3\right) = -1$ and for $v = 7$ it is $\left(\frac{-1}7\right) = -1$. At $2$ it is $1$, since $21 \equiv 1 \pmod 4$. So the bad places are $3$ and $7$.
:::

::: solution exr:lhmk-small-squares
We have $11 = 9 + 1 + 1$, $14 = 9 + 4 + 1$ and $19 = 9 + 9 + 1$. Also $7 = 4 + 1 + 1 + 1$. The numbers $4^a(8b + 7)$ from $100$ to $120$ are $103$, $111$, $119$ and $112 = 16 \cdot 7$.
:::

::: solution exr:lhmk-only-real
Take $x^2 + y^2 + z^2 + 2w^2$. For odd $p$ the form $\langle 1, 1, 1 \rangle$ already has a zero. For $p = 2$ the discriminant $2$ is not a square, so there is a zero by @thm:lqfm-isotropy. The form is positive definite. For rank $3$ this is not possible, because the number of bad places is even (@cor:lhmk-one-place).
:::

::: solution exr:lhmk-three-five
1. $(3, 5)_3 = \left(\frac53\right)$, $(3, 5)_5 = \left(\frac35\right)$, and $(3, 5)_2 = 1$, because $e(5) = 0$ modulo $2$. $(3, 7)_3 = \left(\frac73\right)$, $(3, 7)_7 = \left(\frac37\right)$, and $(3, 7)_2 = -1$, because $e(3)$ and $e(7)$ are odd. All other signs are $1$.
2. $\left(\frac53\right) = \left(\frac23\right) = -1$. The product is $1$, so $\left(\frac35\right) = -1$. $\left(\frac73\right) = \left(\frac13\right) = 1$. The product of the signs at $2$ and $7$ must be $1$, so $\left(\frac37\right) = -1$.
:::

::: solution exr:lhmk-primes-two-squares
1. By @cor:lhmk-represents we need $(p, -2)_v = (1, 2)_v = 1$ for all $v$ (@lem:lqfm-binary-values). For $p = 2$ this holds, since $2 = 0 + 2 \cdot 1$. For odd $p$ the only places to check are $2$ and $p$, and one of them is free. So the condition is $\left(\frac{-2}p\right) = 1$, that is, $p \equiv 1$ or $p \equiv 3 \pmod 8$.
2. For $x \in \mathbb{Q}^2$ there is a whole point $y$ with $Q(x - y) \leq \frac14 + 2 \cdot \frac14 = \frac34 < 1$. So @lem:lhmk-davenport-cassels gives whole numbers $x$ and $y$.
:::

::: solution exr:lhmk-given-bad
By @eq:lqfm-ternary the form $\langle a, b, -1 \rangle$ is bad exactly at the places with $(a, b)_v = -1$.

1. $a = 2$, $b = 15$. The signs at $3$ and $5$ are $\left(\frac23\right) = \left(\frac25\right) = -1$. At $2$ the sign is $(-1)^{o(15)} = 1$.
2. $a = -1$, $b = -3$. The sign at $\infty$ is $-1$, and at $3$ it is $\left(\frac{-1}3\right) = -1$. At $2$ it is $1$, because $-3 \equiv 1 \pmod 4$.
3. $a = -7$, $b = -15$. At $\infty$ the sign is $-1$. At $3$ and $5$ it is $\left(\frac{-7}3\right) = \left(\frac23\right) = -1$ and $\left(\frac{-7}5\right) = \left(\frac35\right) = -1$. At $7$ it is $\left(\frac{-15}7\right) = \left(\frac{-1}7\right) = -1$. The number of signs $-1$ is even, so the sign at $2$ is $1$.
:::

::: solution exr:lhmk-all-points
1. Divide by $z^2$ and take $P = \left(\frac13, \frac43\right)$. A line through $P$ with the slope $m$ has the points $\left(\frac13 + s, \frac43 + ms\right)$. As $P$ is on the curve, the equation for $s$ is
$$ s \Bigl( (5 + 7m^2)s + \tfrac{10 + 56m}3 \Bigr) = 0 . $$
So the second point has $s = -\frac{10 + 56m}{3(5 + 7m^2)}$ and
$$ X = \frac{7m^2 - 56m - 5}{3(5 + 7m^2)} , \qquad Y = \frac{20 - 10m - 28m^2}{3(5 + 7m^2)} . $$
With $m = \frac uw$ this is the triple of the exercise, divided by its third coordinate. The third coordinate is never $0$. For $w = 0$ the triple is $7u^2(1, -4, 3)$, and this is the second point on the vertical line through $P$. The point $P$ itself belongs to the tangent line, with $m = -\frac{10}{56} = -\frac5{28}$. So each rational point of the curve is on one of the lines. A solution other than $0$ has $z \neq 0$, because $5x^2 + 7y^2 = 0$ has only the zero $0$. So it is a multiple of a triple.
2. For $(1, -1)$ we get $(7 + 56 - 5, 20 + 10 - 28, 36) = (58, 2, 36) = 2 \cdot (29, 1, 18)$. In fact $5 \cdot 841 + 7 = 4212 = 13 \cdot 324$.
:::

::: solution exr:lhmk-scaled-sum
1. The vectors $(1, 1)$ and $(1, -1)$ are orthogonal for $x^2 + y^2$, and both have the value $2$. So the form is $\langle 2, 2 \rangle$ in this basis. For the second pair, $(3, 3)_3 = (3, -1)_3 = -1$, but $(1, 1)_3 = 1$.
2. Exactly if $a$ is a sum of two squares of rational numbers. If the forms are equivalent, then $x^2 + y^2$ represents $a$. If $a = r^2 + s^2$, then $(r, s)$ and $(-s, r)$ are orthogonal, and both have the value $a$.
:::

::: solution exr:lhmk-four-rational
Let $a > 0$ be rational and $Q = \langle 1, 1, 1, 1 \rangle$. By @cor:lhmk-represents we look at each place. At $\infty$ there is a real square root of $a$. For an odd prime the form $\langle 1, 1, 1 \rangle$ is isotropic, so it represents all numbers. For $p = 2$ the form $\langle 1, 1, 1, 1, -a \rangle$ has rank $5$ and has a zero by @thm:lqfm-isotropy, so $Q$ represents $a$ by @cor:lqfm-represents. The last argument works for each prime, so only $\infty$ needs its own argument.
:::

::: solution exr:lhmk-repair
1. Let $x = (x_1, x_2)$, and let $\delta_i \leq \frac12$ be the distance of $x_i$ to the nearest whole number. The smallest value of $Q(x - y)$ is $\delta_1^2 + 3\delta_2^2 \leq \frac14 + \frac34 = 1$. It is $1$ only if $\delta_1 = \delta_2 = \frac12$. So the condition fails exactly if $2x_1$ and $2x_2$ are odd whole numbers.
2. We may change the sign of $b$. So we may suppose $a + b \equiv 0 \pmod 4$. Then $a - 3b = (a + b) - 4b \equiv 0 \pmod 4$. We compute
$$ \Bigl( \frac{a - 3b}4 \Bigr)^2 + 3\Bigl( \frac{a + b}4 \Bigr)^2 = \frac{4a^2 + 12b^2}{16} = \frac{a^2 + 3b^2}4 = n . $$
Here the mixed terms $-6ab$ and $6ab$ cancel.
3. Let $Q$ represent $n$ over $\mathbb{Q}$. We follow the proof of @lem:lhmk-davenport-cassels with a solution $\frac1tx$ of the smallest denominator $t$. If there is a near point, then $t = 1$ or $t$ was not the smallest. If there is none, then $\frac1tx = \left(\frac a2, \frac b2\right)$ with odd $a$ and $b$, and part 2 gives a whole solution. A prime $p$ has this form over $\mathbb{Q}$ if $(p, -3)_v = 1$ for all $v$. For $p = 3$ this holds. For $p = 2$ the sign at $3$ is $\left(\frac23\right) = -1$. For $p > 3$ the sign at $2$ is $1$, because $-3 \equiv 1 \pmod 4$ and $p$ is odd. At $3$ it is $\left(\frac p3\right)$. So the primes are $3$ and all $p \equiv 1 \pmod 3$.
:::

::: solution exr:lhmk-two-z-squared
If $n = x^2 + y^2 + 2z^2$, then
$$ 2n = (x + y)^2 + (x - y)^2 + (2z)^2 . $$
So $2n$ is a sum of three squares. Now let $2n = u^2 + v^2 + w^2$. The sum is even, so the number of odd ones among $u$, $v$, $w$ is $0$ or $2$. So we may suppose that $w$ is even and that $u$ and $v$ have the same parity. With $x = \frac{u + v}2$, $y = \frac{u - v}2$ and $z = \frac w2$ we get $x^2 + y^2 + 2z^2 = n$.

So $n$ has the form exactly if $2n$ is a sum of three squares. By @thm:lhmk-three-squares this fails exactly if $2n = 4^c(8b + 7)$. As $2n$ is even, $c \geq 1$. With $c = a + 1$ this is $n = 2 \cdot 4^a(8b + 7) = 4^a(16b + 14)$.
:::

::: solution exr:lhmk-definite-two-primes
1. A positive definite form has no zero at $\infty$. So with two bad primes there would be three bad places. This contradicts @cor:lhmk-one-place.
2. By weak approximation there is a number $d > 0$ that is a square in $\mathbb{Q}_p$ and in $\mathbb{Q}_q$ and is not a square in $\mathbb{Q}_r$ for one more prime $r$. We choose the signs $\varepsilon_\ell = -(-1, -1)_\ell$ for $\ell = p$ and $\ell = q$, $\varepsilon_\infty = 1$, and $\varepsilon_\ell = (-1, -1)_\ell$ for all other primes $\ell \neq r$. The sign $\varepsilon_r$ is chosen so that the product is $1$. By @thm:lhmk-existence there is a form of rank $4$ with the discriminant $d$, the signature $(4, 0)$ and these signs. By @thm:lqfm-isotropy it has no zero at $p$ and $q$. At $r$ it has one because $d$ is not a square there. At all other primes it has one because of its sign.
3. No. For $d = 1$ the form has a zero at $\ell$ exactly if $\varepsilon_\ell = (-1, -1)_\ell$. The product of the signs $(-1, -1)_v\varepsilon_v$ over all $v$ is $1$. At $\infty$ this sign is $-1$. So the number of bad primes is odd.
:::

::: solution exr:lhmk-three-factors
1. The three numbers $p$, $q$ and $pq$ are not squares, so $f$ has no rational zero. It has the real zero $\sqrt p$. For $\ell = 2$ the number $p \equiv 1 \pmod 8$ is a square in $\mathbb{Q}_2$. For $\ell = p$ the number $q$ is a square modulo $p$, and so in $\mathbb{Q}_p$. For odd $\ell = q$ we have $\left(\frac pq\right) = \left(\frac qp\right) = 1$ by reciprocity, because $p \equiv 1 \pmod 4$. So $p$ is a square in $\mathbb{Q}_q$. For all other $\ell$ the product of the symbols $\left(\frac p\ell\right)$, $\left(\frac q\ell\right)$ and $\left(\frac{pq}\ell\right)$ is $1$. So at least one of them is $1$. The smallest example is $p = 17$ and $q = 2$, since $6^2 = 36 \equiv 2 \pmod{17}$. The primes below $17$ are not $1$ modulo $8$.
2. No. The theorem would speak about one quadratic form $x^2 - py^2$. Each of the three factors fails at infinitely many primes. For different primes a different factor has the zero.
:::

::: solution exr:lhmk-other-primes
1. We go through the proof of @thm:lhmk-lind-reichardt. For $\mathbb{R}$, $p = q$ and $p \equiv \pm 1 \pmod 8$ the number $2$ is a square $c^2$ and $(c, c, 0)$ is a solution. For $p = 2$ the number $q \equiv 1 \pmod{16}$ is a fourth power in $\mathbb{Z}_2$: its square root $u \equiv 1 \pmod 8$ is a square again. For $p \equiv 5 \pmod 8$ and $p \equiv 3 \pmod 8$ the proof uses about $17$ only that $p$ does not divide it.
2. The proof for $17$ carries over. An odd prime $p \mid y$ has $\left(\frac qp\right) = 1$, and then $\left(\frac pq\right) = 1$ because $q \equiv 1 \pmod 4$. The number $2$ is a square modulo $q$ because $q \equiv 1 \pmod 8$. So $y$ is a square modulo $q$, and $2$ would be a fourth power modulo $q$. For $q = 97$ the number $2$ is a fourth power exactly if $2^{24} \equiv 1$. But $2^{12} = 4096 = 42 \cdot 97 + 22$ and $22^2 = 484 = 5 \cdot 97 - 1$. So $2^{24} \equiv -1$.
3. The solution $(5, 16, 1)$ has $2 \cdot 256 = 512 = 625 - 113$.
:::

::: solution exr:lhmk-rank-four-again
1. A zero in a subspace is a zero of $Q$. Now let $Q$ be isotropic. By @eq:lqfm-split $Q \cong \langle 1, -1 \rangle \perp \langle e, f \rangle$. The discriminant is $-ef$, and it is a square. So $f$ is in the class of $-e$, and $\langle e, f \rangle$ is isotropic too. So $K^4$ contains a plane on which $Q$ is $0$: it is spanned by a zero in each of the two parts. This plane and a subspace of dimension $3$ have a common vector other than $0$.
2. A zero over $K$ is a zero over $L$. For the other direction let $Q(u + \sqrt d\,w) = 0$, where $u$ and $w$ are not both $0$. This says
$$ Q(u) + d\,Q(w) = 0 , \qquad B(u, w) = 0 . $$
Suppose that $Q$ has no zero over $K$. Then $u \neq 0$ and $w \neq 0$. With $e = Q(w) \neq 0$ we have $Q(u) = -de \neq 0$. The vectors are orthogonal, so they are a basis of a plane with the form $\langle e, -de \rangle$. Hence $Q \cong \langle e, -de \rangle \perp \langle f, g \rangle$, and the discriminant is $-de^2fg$. It is in the class of $d$, so $-fg$ is a square. Then $\langle f, g \rangle$ has a zero over $K$, a contradiction.
3. Let $Q$ have rank $4$ over $\mathbb{Q}$ with a zero at each place, and let $d$ be its discriminant. If $d$ is a square, then the restriction $Q'$ to a nondegenerate subspace of dimension $3$ has a zero at each place by part 1 over $\mathbb{Q}_v$. So it has a rational zero. If $d$ is not a square, let $L = \mathbb{Q}(\sqrt d)$. Each completion $L_w$ contains a field $\mathbb{Q}_v$, so $Q$ has a zero over $L_w$. Over $L_w$ the discriminant is a square, and by part 1 $Q'$ has a zero over $L_w$. By the theorem for rank $3$ over $L$ the form $Q'$ has a zero over $L$. So $Q$ is isotropic over $L$, and by part 2 it is isotropic over $\mathbb{Q}$.
:::

::: solution exr:lhmk-compute-share
A form with three entries of the same sign has no real zero. These are one quarter of all forms. For the others we may change all signs and exchange variables, so it is enough to count the $\langle a, b, -c \rangle$ with $1 \leq a, b, c \leq N$. The test `TestShare` finds these numbers.

| $N$ | with a zero | of $N^3$ | share of all forms |
| --- | --- | --- | --- |
| $10$ | $502$ | $1000$ | $37.7\%$ |
| $25$ | $5361$ | $15625$ | $25.7\%$ |
| $50$ | $33514$ | $125000$ | $20.1\%$ |

The last column is $\frac34$ of the quotient. Let $p$ be an odd prime that divides exactly one entry, with an odd exponent. Then the other two entries $a$ and $b$ must satisfy $\left(\frac{-ab}p\right) = 1$, and this is true for about half of the pairs. Large numbers have on average more prime factors, so there are more such conditions.
:::

::: solution exr:lhmk-lean
```lean
import Mathlib

theorem no_zero_aux (n : ℕ) : ∀ x y z : ℤ, z.natAbs = n → x ^ 2 + y ^ 2 = 3 * z ^ 2 → z = 0 := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro x y z hn h
    by_contra hz
    have key : ∀ a b : ZMod 3, a ^ 2 + b ^ 2 = 0 → a = 0 ∧ b = 0 := by decide
    have h' : (x : ZMod 3) ^ 2 + (y : ZMod 3) ^ 2 = 0 := by
      have h1 := congrArg (Int.cast : ℤ → ZMod 3) h
      push_cast at h1
      rw [h1, show (3 : ZMod 3) = 0 from by decide, zero_mul]
    obtain ⟨hx, hy⟩ := key _ _ h'
    obtain ⟨a, rfl⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd x 3).1 hx
    obtain ⟨b, rfl⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd y 3).1 hy
    push_cast at h
    have h4 : z ^ 2 = 3 * (a ^ 2 + b ^ 2) := by linarith
    obtain ⟨c, rfl⟩ := Int.prime_three.dvd_of_dvd_pow ⟨_, h4⟩
    have h6 : a ^ 2 + b ^ 2 = 3 * c ^ 2 := by linarith
    have hc : c ≠ 0 := by rintro rfl; exact hz (by norm_num)
    have hlt : c.natAbs < n := by
      have := Int.natAbs_pos.2 hc
      rw [Int.natAbs_mul] at hn
      norm_num at hn
      omega
    exact hc (ih _ hlt a b c rfl h6)

theorem no_zero (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 3 * z ^ 2) : x = 0 ∧ y = 0 ∧ z = 0 := by
  obtain rfl := no_zero_aux _ x y z rfl h
  refine ⟨?_, ?_, rfl⟩ <;> nlinarith [sq_nonneg x, sq_nonneg y]
```
A rational solution can be multiplied by a common denominator. This gives a solution in integers, and it is $0$ only if the first one was $0$.
:::
