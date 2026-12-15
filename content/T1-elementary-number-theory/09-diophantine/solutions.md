---
title: Solutions
---

## Check yourself

::: answer chk:dio-methods
1. Divide by 3 to get $3x + 5y = 7$. One solution is $(-1, 2)$, so all solutions are $(x, y) = (-1 + 5t, 2 - 3t)$ with $t \in \mathbb{Z}$.
2. Write $(x - y)(x + y) = 24$ with both factors of the same parity, so both even. The pairs $(2, 12)$ and $(4, 6)$ give $(x, y) = (7, 5)$ and $(5, 1)$.
3. Modulo 3 the equation reads $x^2 \equiv 2$, but the squares modulo 3 are 0 and 1.
:::

::: answer chk:dio-pythagoras
1. $2mn = 20$ and $m^2 - n^2 = 21$ give $(m, n) = (5, 2)$, and $m^2 + n^2 = 29$.
2. $(3, 4, 5)$, $(5, 12, 13)$, $(15, 8, 17)$, $(7, 24, 25)$, $(21, 20, 29)$, $(35, 12, 37)$ and $(9, 40, 41)$.
3. The line through $(-1, 0)$ and $(x, y)$ has slope $t = y/(x + 1) = (12/13)/(18/13) = 2/3$.
:::

::: answer chk:dio-descent
1. Multiply out: $\sqrt 2 (p - q) = 2q - p$ is the same as $\sqrt 2 p + p = 2q + \sqrt 2 q$, that is $p(\sqrt 2 + 1) = q(2 + \sqrt 2) = q\sqrt 2(\sqrt 2 + 1)$. This holds since $p = q\sqrt 2$.
2. $(24/5)^2 + (35/12)^2 = (82944 + 30625)/3600 = 113569/3600 = (337/60)^2$, and the area is $\frac12 \cdot \frac{24}{5} \cdot \frac{35}{12} = 7$.
3. Every $n \geq 3$ is divisible by 4 or by an odd prime $p$. In the first case @prop:dio-flt4 applies. In the second, a solution for $n$ gives a solution $(x^{n/p}, y^{n/p}, z^{n/p})$ for $p$.
:::

::: answer chk:dio-conics
1. Put $x = 1 + s$, $y = 1 + ts$. Then $(1 + s)^2 + (1 + ts)^2 = 2$ gives $s\bigl((1 + t^2)s + 2 + 2t\bigr) = 0$, so $s = -(2 + 2t)/(1 + t^2)$. For $t = 0$ this gives $(-1, 1)$, and for $t = 2$ it gives $(-1/5, -7/5)$.
2. No. Here $-ab = -1$ must be a square modulo 7, and it is not, since $7 \equiv 3 \pmod 4$.
3. If they have the same sign, $ax^2 + by^2 + cz^2$ is a sum of terms of one sign, which vanishes only when $x = y = z = 0$.
:::

::: answer chk:dio-cubic
1. $(1 + \sqrt{-2})^3 = (1 - 6) + (3 - 2)\sqrt{-2} = -5 + \sqrt{-2}$. So $y = -5$, and $x = N(1 + \sqrt{-2}) = 3$: indeed $25 = 27 - 2$.
2. If $x$ is even, then $x^3 + 7 \equiv 3 \pmod 4$, but squares are 0 or 1 modulo 4.
3. An odd number is a product of odd primes. If all of them were $\equiv 1 \pmod 4$, the product would be $\equiv 1 \pmod 4$.
:::

::: answer chk:dio-flt
1. If $x^6 + y^6 = z^6$, then $(x^2)^3 + (y^2)^3 = (z^2)^3$.
2. Since $1 + \zeta + \zeta^2 = 0$ and $\zeta^3 = 1$, $x^3 + y^3 = (x + y)(x + \zeta y)(x + \zeta^2 y)$.
3. The multiples of 4: $n = 4, 8, 12, 16, 20$.
:::

## Exercises

::: solution exr:dio-factor
$(x - y)(x + y) = 45$ with $x - y < x + y$ and both odd. The pairs $(1, 45)$, $(3, 15)$, $(5, 9)$ give $(23, 22)$, $(9, 6)$ and $(7, 2)$.

The second equation is $(x - 3)(y - 2) = 6$. Both factors negative would need $y - 2 \leq -3$, so $y < 0$. The positive pairs $(1, 6)$, $(2, 3)$, $(3, 2)$, $(6, 1)$ give $(4, 8)$, $(5, 5)$, $(6, 4)$ and $(9, 3)$.
:::

::: solution exr:dio-leg
Write $144 = (c - b)(c + b)$ with both factors even and $c - b < 12$. The values $c - b = 2, 4, 6, 8$ give $(12, 35, 37)$, $(12, 16, 20)$, $(12, 9, 15)$ and $(12, 5, 13)$.

For 15, $225 = (c - b)(c + b)$ with $c - b \in \{1, 3, 5, 9\}$ gives $(15, 112, 113)$, $(15, 36, 39)$, $(15, 20, 25)$ and $(15, 8, 17)$. Only the first and the last are primitive.
:::

::: solution exr:dio-4n3
The squares modulo 4 are 0 and 1, so $x^2 + y^2 \in \{0, 1, 2\}$ modulo 4. The squares modulo 8 are 0, 1 and 4, and no three of them add up to $7 \pmod 8$.
:::

::: solution exr:dio-cubes-mod-9
Modulo 9 every cube is $0$, $1$ or $-1$: if $x = 3k \pm 1$, then $x^3 = 27k^3 \pm 27k^2 + 9k \pm 1$. A sum of three such values lies between $-3$ and $3$, and none of these is $\equiv \pm 4 \pmod 9$.
:::

::: solution exr:dio-hyp-leg
By @thm:dio-pythagorean, $c - b = (m - n)^2 = 1$, so $m = n + 1$. The triples are $(2n + 1, 2n^2 + 2n, 2n^2 + 2n + 1)$ for $n \geq 1$, for example $(3, 4, 5)$, $(5, 12, 13)$ and $(7, 24, 25)$.

If $c - a = 2$, then $b^2 = (c - a)(c + a) = 4(a + 1)$. So $b = 2t$, $a = t^2 - 1$ and $c = t^2 + 1$ with $t \geq 2$. If $t$ is odd, all three are even. If $t$ is even, $a$ and $c$ are odd and $\gcd(a, c)$ divides 2, so the triple is primitive. For example $t = 4$ gives $(15, 8, 17)$.
:::

::: solution exr:dio-sum-cube
$(a + bi)^3 = (a^3 - 3ab^2) + (3a^2 b - b^3)i$, and taking norms gives $x^2 + y^2 = (a^2 + b^2)^3$ for $x = a^3 - 3ab^2$, $y = 3a^2 b - b^3$. Take $b = 1$ and $a \geq 2$ even. Then $x = a(a^2 - 3) > 0$ and $y = 3a^2 - 1 > 0$. A prime dividing $x$ and $y$ does not divide $a$, since $y \equiv -1 \pmod a$. So it divides $3(a^2 - 3) - (3a^2 - 1) = -8$, but $y$ is odd. So $\gcd(x, y) = 1$. For $a = 2$ and $a = 4$ this gives $2^2 + 11^2 = 5^3$ and $52^2 + 47^2 = 17^3$.
:::

::: solution exr:dio-ellipse-points
The line $y = t(x + 1)$ meets the ellipse where $(x + 1)\bigl((x - 1) + 3t^2(x + 1)\bigr) = 0$. So the rational points are $(-1, 0)$ and
$$
\left( \frac{1 - 3t^2}{1 + 3t^2}, \frac{2t}{1 + 3t^2} \right), \qquad t \in \mathbb{Q} .
$$
The vertical line $x = -1$ is tangent and gives no new point. For $t = 1$ the point is $(-1/2, 1/2)$, and $1/4 + 3/4 = 1$.
:::

::: solution exr:dio-congruent
$3^2 + 4^2 = 5^2$ and the area is 6. $(3/2)^2 + (20/3)^2 = 1681/36 = (41/6)^2$ and the area is 5. The third triangle is in @chk:dio-descent.

If a right triangle with rational sides has area $n$, scaling its sides by a rational $k$ gives one with area $nk^2$. Scaling by $1/k$ goes back. So $n$ and $nk^2$ are both congruent or both not. The numbers 1, 4 and 9 are squares, so they are not congruent by @thm:dio-right-triangle.
:::

::: solution exr:dio-legendre-apply
For $x^2 + y^2 - 13z^2$ the conditions are trivial modulo 1, and $-1 \equiv 5^2 \pmod{13}$. So a solution exists: $(2, 3, 1)$.

For $x^2 + y^2 - 7z^2$, $-1$ is not a square modulo 7, so there is no nonzero solution (@chk:dio-conics).

For $x^2 + 2y^2 - 11z^2$ we need $11$ to be a square modulo 2, which it is, and $-2 \equiv 9 = 3^2 \pmod{11}$. A solution is $(3, 1, 1)$.
:::

::: solution exr:dio-rational-slope
The line $y = t(x + 1)$ gives $(x + 1)\bigl((x - 1) - 2t^2(x + 1)\bigr) = 0$. So the rational points are $(-1, 0)$ and
$$
x = \frac{1 + 2t^2}{1 - 2t^2}, \qquad y = \frac{2t}{1 - 2t^2},
$$
where $1 - 2t^2 \neq 0$ for every rational $t$. With $t = p/q$ these are $x = (q^2 + 2p^2)/(q^2 - 2p^2)$ and $y = 2pq/(q^2 - 2p^2)$, integers when $q^2 - 2p^2 = \pm 1$. For $t = 2/3$, $q^2 - 2p^2 = 1$ and the point is $(17, 12)$. For $t = 5/7$, $q^2 - 2p^2 = -1$ and the point is $(-99, -70)$.
:::

::: solution exr:dio-three-z
Let $(x, y, z)$ be a solution other than $(0, 0, 0)$. Then $z \neq 0$, since $x^2 + y^2 = 0$ forces $x = y = 0$. Modulo 3, $x^2 + y^2 \equiv 0$. The squares modulo 3 are 0 and 1, so $3 \mid x$ and $3 \mid y$. Then $9 \mid 3z^2$, so $3 \mid z$, and $(x/3, y/3, z/3)$ is a solution with a smaller $|z| > 0$. By @prop:dio-descent with $h = |z|$, there is no such solution.
:::

::: solution exr:dio-cube-plus-one
Write the equation as $x^3 = y^2 + 1$. If $y$ is odd, then $x$ is even and $8 \mid x^3$, but $y^2 + 1 \equiv 2 \pmod 4$. So $y$ is even. In $\mathbb{Z}[i]$, $(y + i)(y - i) = x^3$. A common divisor divides $2i = -i(1 + i)^2$. If $1 + i$ divided $y + i$, then 2 would divide the norm $y^2 + 1$, which is odd. So the factors are coprime, and $y + i$ is a unit times a cube. The units $\pm 1$, $\pm i$ are cubes, so $y + i = (a + bi)^3$. The coefficient of $i$ gives $b(3a^2 - b^2) = 1$. If $b = 1$, then $3a^2 = 2$, impossible. If $b = -1$, then $a = 0$, so $y = a^3 - 3ab^2 = 0$ and $x = 1$.
:::

::: solution exr:dio-berggren
1. Substitute: $B(a, -b, c) = (a - 2b + 2c, 2a - b + 2c, 2a - 2b + 3c) = A(a, b, c)$, and in the same way for $C$. Expanding $B(a', b', c')$ gives $(a, b, c)$.
2. Expanding gives $a'^2 + b'^2 - c'^2 = a^2 + b^2 - c^2 = 0$. Since $c < a + b$, $c' = 3c - 2(a + b) < c$. Since $(a + b)^2 = c^2 + 2ab \leq 2c^2$, $a + b \leq \sqrt 2 c < \frac32 c$, so $c' > 0$.
3. $a' \equiv a \pmod 2$, so $a'$ is odd. The maps have integer inverses, so $\gcd(a', b', c') = \gcd(a, b, c) = 1$. If $b' = 0$, then $|a'| = c' = 1$, and $B(\pm 1, 0, 1)$ is $(3, 4, 5)$ or $(1, 0, 1)$, both excluded. If $a' < 0$ and $b' < 0$, then $|a'| + |b'| = 4c - 3(a + b)$. Since $a'^2 + b'^2 = c'^2$, this is at least $c' = 3c - 2(a + b)$, which gives $c \geq a + b$, a contradiction.
4. By part 3, $(a, b, c)$ is $B(a', b', c')$, $A(a', -b', c')$ or $C(-a', b', c')$, according to the signs of $a'$ and $b'$. The parent has positive entries, odd first entry, and a smaller hypotenuse. Repeating, we reach a triple with no parent, which can only be $(3, 4, 5)$. So every triple lies in the tree. The parent and the map are fixed by the signs of $a'$ and $b'$, so the path from $(3, 4, 5)$ is unique and each triple appears once.
:::

::: solution exr:dio-sqrt-minus-two
The division is in @sec:dio-cubic: $N(\rho) \leq \frac34 N(\beta) < N(\beta)$. So Euclid's algorithm ends, and the last nonzero remainder $\delta$ is a gcd with $\delta = \mu\alpha + \nu\beta$. If a prime $\pi$ divides $\alpha\beta$ but not $\alpha$, then $1 = \mu\alpha + \nu\pi$ up to a unit, and $\pi$ divides $\beta = \mu\alpha\beta + \nu\pi\beta$. Unique factorization follows as for $\mathbb{Z}$, by induction on the norm. Finally, if $\alpha\beta = \gamma^3$ with $\alpha$, $\beta$ coprime, each prime of $\gamma$ divides only one of $\alpha$, $\beta$, so the exponent of each prime in $\alpha$ is a multiple of 3. Hence $\alpha = \pm \kappa^3$ for some $\kappa$, and $\pm 1 = (\pm 1)^3$.
:::

::: solution exr:dio-catalan
Mihăilescu proved that $x^a - y^b = 1$ in integers $x, y, a, b \geq 2$ has the single solution $3^2 - 2^3 = 1$. If $b = 2$, the equation is $x^a = y^2 + 1$, which Lebesgue solved in $\mathbb{Z}[i]$ as in @exr:dio-cube-plus-one. If $a = 2$, it is $x^2 = y^b + 1$, which factors as $(x - 1)(x + 1) = y^b$ and was settled in 1965. For two odd prime exponents $p$ and $q$, Mihăilescu worked in the cyclotomic field of the $p$th roots of unity. He used the Stickelberger theorem on its class group and proved first that $p^{q - 1} \equiv 1 \pmod{q^2}$ and $q^{p - 1} \equiv 1 \pmod{p^2}$ [@mihailescu2004].
:::

::: solution exr:dio-wiles
Wiles proved that every semistable elliptic curve over $\mathbb{Q}$ is modular [@wiles1995]. If $a^p + b^p = c^p$ with $p \geq 5$ prime, the curve $y^2 = x(x - a^p)(x + b^p)$ of Frey is semistable after a suitable choice of signs and order. Ribet proved that it cannot be modular, so no such solution exists. Wiles's proof compares a ring of deformations of Galois representations with a Hecke ring. One step of this comparison had a gap. The paper of Taylor and Wiles proves that the Hecke rings have the needed algebraic property, and this closes the gap [@taylorwiles1995].
:::

::: solution exr:dio-mordell-table
For $|x| \leq 10^4$ the list is empty for 42 of the 100 values of $k$. The most points belong to $k = 17$: sixteen points, with $x = -2, -1, 2, 4, 8, 43, 52, 5234$ and both signs of $y$. The largest $x$ is $8158$, for $k = 24$: $8158^3 + 24 = 736844^2$. The search cannot show that the empty lists are complete.
:::
