---
title: Solutions
---

## Check yourself

::: answer chk:lqfm-opening
1. For example $(1, 3, 1)$, since $1 + 9 = 10 \equiv 3 \pmod 7$. Both $x$ and $y$ are units, so we can correct either of them. If we keep $y = 3$ and $z = 1$, then $x^2 = -6 \equiv 1 \pmod 7$ has a root in $\mathbb{Z}_7$.
2. Let $(x, y, z)$ be a primitive zero in $\mathbb{Z}_3$. Then $x^2 + y^2 \equiv 0 \pmod 3$, so $3$ divides $x$ and $y$, and $9$ divides $3z^2$. So $3 \mid z$, a contradiction. For $p = 2$ take $y = 2$ and $z = 1$. Then $x^2 = -3 - 4 = -7$ has a solution.
3. The argument for $p > 3$ in the text works if $p$ does not divide $2 \cdot 15$. So only $2$, $3$ and $5$ can be bad. The prime $3$ is bad, with the same proof as for $3z^2$. The prime $5$ is not bad, because $(1, 2, 0)$ is a smooth zero modulo $5$. Over $\mathbb{R}$ there is a zero. The number of bad places is even, so $2$ is bad.
:::

::: answer chk:lqfm-forms
1. The form $\langle 1, 1, -1 \rangle$ contains $\langle 1, -1 \rangle \cong H$ over each field. Its rank is $3$, so the index is $1$ in both cases. The form $\langle 1, 2, 3 \rangle$ is positive over $\mathbb{R}$, so the index is $0$. Over $\mathbb{Q}_5$ it has the zero $(1, 1, \sqrt{-1})$, and the index is $1$.
2. $Q \cong H^m \perp Q_0$ has the rank $2m + n_0 = n$, where $n_0 \geq 0$ is the rank of $Q_0$. As $d(H) = -1$, we get $d(Q) = (-1)^m d(Q_0)$.
3. The first two forms are equivalent, because $\langle 2, 3 \rangle$ represents $2 + 3 = 5$ and has the discriminant $6 = 5 \cdot 30$ modulo squares. The form $\langle 2, 3 \rangle$ does not represent $1$: a primitive zero of $2x^2 + 3y^2 = z^2$ in $\mathbb{Z}_3$ has $2x^2 \equiv z^2 \pmod 3$. So $3$ divides $x$ and $z$, and then $y$ too. So it is not equivalent to $\langle 1, 6 \rangle$.
:::

::: answer chk:lqfm-unimodular
1. We ask if $-2$ is a square. It is $1$ modulo $3$: yes. It is $3$ modulo $5$: no. It is $5$ modulo $7$: no. It is $9$ modulo $11$: yes.
2. $\langle 1, 1, 5 \rangle$ is isotropic, since $-1$ is a square modulo $5$. For $\langle 1, 2, 5 \rangle$ the parts are $\langle 1, 2 \rangle$ and $\langle 1 \rangle$, and $-2 \equiv 3$ is not a square. So it is anisotropic. For $\langle 1, 2, 5, 5 \rangle$ the second part $\langle 1, 1 \rangle$ is isotropic, so the form is isotropic.
3. The form represents $c$ if and only if $\langle 1, 1, -c \rangle$ is isotropic. The number $-1$ is not a square modulo $7$, so $\langle 1, 1 \rangle$ is anisotropic over $\mathbb{F}_7$. If $v_7(c)$ is even, then we have a unit form of rank $3$ up to squares, and it is isotropic. If $v_7(c)$ is odd, the parts have rank $2$ and $1$ and are anisotropic. So the answer is: all $c$ with even valuation.
:::

::: answer chk:lqfm-symbol
1. If $a + b = c^2$ with $c \neq 0$, then $(1, 1, c)$ is a solution. The sums are $2 + 7 = 9$, $-3 + 7 = 4$ and $5 - 1 = 4$. So all three symbols are $1$.
2. $N_3 = \{1, 5, 6, 14\}$ does not contain $3$ and $7$. So $(3, 3) = -1$ and $(3, 7) = -1$. By @eq:lqfm-rules $(6, 6) = (6, -1) = (6, 7) = (2, 7)(3, 7)$. As $7 \in N_2$, this is $1 \cdot (-1) = -1$.
3. For $a = 1$ all classes $b$ are good, and for each other class half of them. With $N = 4$ this is $4 + 3 \cdot 2 = 10$ of $16$ pairs. For $\mathbb{Q}_2$ it is $8 + 7 \cdot 4 = 36$ of $64$.
:::

::: answer chk:lqfm-formulas
1. Over $\mathbb{Q}_2$: $(2, 5) = (-1)^{o(5)} = -1$. For $(6, 10)$ with $u = 3$ and $w = 5$ the exponent is $0 + o(5) + o(3) = 2$, so the symbol is $1$. And $(-1, 15) = -1$, since both units are $3$ modulo $4$. Over $\mathbb{Q}_3$: $(2, 5) = 1$, $(6, 10) = \left(\frac{10}3\right) = 1$ and $(-1, 15) = \left(\frac{-1}3\right) = -1$. Over $\mathbb{Q}_5$: $(2, 5) = \left(\frac25\right) = -1$, $(6, 10) = \left(\frac65\right) = 1$ and $(-1, 15) = \left(\frac{-1}5\right) = 1$.
2. $(p, p)_p = (p, -1)_p = \left(\frac{-1}p\right)$ is $1$ exactly for $p \equiv 1 \pmod 4$. Also $(p, p)_2 = (-1)^{e(p)}$, and this is the same sign.
3. By @eq:lqfm-ternary with $c = -5$ the signs are $(5, 10)_v$. For $\infty$ it is $1$. At $2$ it is $(-1)^{o(5)} = -1$, with $5 = 5$ and $10 = 2 \cdot 5$. At $5$ it is $\left(\frac{-1}5\right)\left(\frac25\right) = -1$. So the bad places are $2$ and $5$.
:::

::: answer chk:lqfm-hasse
1. The discriminant is $105$. Over $\mathbb{Q}_2$ we have $105 \equiv 1 \pmod 8$, so $d = 1$. The symbols are $(3, 7) = -1$ and else $1$, so $\varepsilon = -1$. Over $\mathbb{Q}_3$ we have $105 = 3 \cdot 35$ with $35 \equiv -1$, so $d = -3$. Here $(3, 5) = -1$, $(3, 7) = 1$, and $\varepsilon = -1$. Over $\mathbb{Q}_5$ we have $105 = 5 \cdot 21$, so $d = 5$. Here $(3, 5) = -1$ and $(5, 7) = -1$, so $\varepsilon = 1$.
2. $H^m = \langle 1, \dots, 1, -1, \dots, -1 \rangle$ has $\varepsilon = (-1, -1)^{m(m - 1)/2}$. Over $\mathbb{Q}_2$ this is $1, -1, -1, 1$.
3. For odd $n$ we have $d(cQ) = c^nd(Q) = c\,d(Q)$ modulo squares. This is $1$ exactly for the class $c = d(Q)$.
:::

::: answer chk:lqfm-classification
1. For $\langle 1, 1, 7 \rangle$ we have $d = -1$ and $\varepsilon = 1 = (-1, 1)$: yes. For $\langle 3, 3, 3 \rangle$ we have $d = 3$, $\varepsilon = (3, 3)^3 = -1$ and $(-1, -3) = (7, 5) = 1$: no. For $\langle 1, 1, 1, 5 \rangle$ we have $d = 5 \neq 1$: yes. For $\langle 1, 1, 2, 2 \rangle$ we have $d = 1$ and $\varepsilon = (2, 2) = 1 \neq (-1, -1)$: no.
2. Both have $d = 6$. The invariants are $\varepsilon = (2, 3)$ and $\varepsilon = 1$. As $(2, 3)_2 = (2, 3)_3 = -1$ and $(2, 3)_5 = 1$, the forms are equivalent over $\mathbb{Q}_5$ only.
3. Here $d = 1$ and $\varepsilon = (3, 3) = -1$, but $(-1, -1) = 1$. So the form is anisotropic, and the missing class is $-d = -1$.
:::

::: answer chk:lqfm-quaternion
1. For $v = 2$ and $v = 3$, by @ex:lqfm-three-minus-one.
2. $N(2 + i + 3j) = 4 - 5 - 18 = -19$, so the level is $0$. $N(3 + i + 2j) = 9 - 5 - 8 = -4$, so the level is $2$. With @eq:lqfm-quaternion-valuation we get the same: in the second case $\alpha = 3 + \sqrt5$ has $v_L(\alpha) = 1$ and $\beta = 2$, so the minimum is $\min(2, 3) = 2$.
3. The norm is a form of rank $4$. By @cor:lqfm-values it represents each $c \in K^\times$.
:::

::: answer chk:lqfm-computing
1. At $p = 3$ we have $\alpha = 4$ and $\beta = 2$. Both are even, so no Legendre symbol is needed, and the value is $1$. At $p = 5$ we have $\alpha = 0$ and $\beta = 1$. One symbol is needed, $\left(\frac{1134}5\right) = \left(\frac45\right) = 1$. At $p = 7$ we have $\alpha = 1$ and $\beta = 0$. One symbol is needed, $\left(\frac{45}7\right) = \left(\frac37\right) = -1$.
2. With $y = 0$ and $z = 1$ we need $x^2 = -3 \equiv 4 \pmod 7$. We start with $x = 2$ and put $x = 2 + 7t$. Modulo $49$ this gives $4 + 28t \equiv -3$, so $4t \equiv -1 \pmod 7$ and $t = 5$. The zero is $(37, 0, 1)$ modulo $49$. Indeed $37^2 + 3 = 1372 = 28 \cdot 49$.
3. The vector $(1, 1)$ has $2 + 6 = 8 \equiv 0 \pmod 8$, and both coordinates are units. But $\langle 2, 6 \rangle$ is anisotropic, because $-12$ is $-3$ up to squares, and $-3 \equiv 5 \pmod 8$ is not a square in $\mathbb{Q}_2$.
:::

## Exercises

::: solution exr:lqfm-six-fifteen
Only $2$, $3$, $5$ and $\infty$ can give $-1$. Both numbers are positive, so $(6, 15)_\infty = 1$. At $2$ we have $6 = 2 \cdot 3$, and $15$ is a unit. The exponent is $e(3)e(15) + o(15) = 1 + 0$, so the sign is $-1$. At $3$ we have $6 = 3 \cdot 2$ and $15 = 3 \cdot 5$. The sign is $(-1)^1\left(\frac23\right)\left(\frac53\right) = -(-1)(-1) = -1$. At $5$ the sign is $\left(\frac65\right) = 1$. So two signs are $-1$, at $2$ and $3$.
:::

::: solution exr:lqfm-two-three-five
The first equation has the rational zero $(1, 1, 1)$. So it has a zero over each field.

For $2x^2 + 3y^2 = z^2$ the sign is $(2, 3)_v$. At $2$ it is $(-1)^{o(3)} = -1$. At $3$ it is $\left(\frac23\right) = -1$. At $5$ both numbers are units, and it is $1$. So this equation has a zero over $\mathbb{Q}_5$, and none over $\mathbb{Q}_2$ and $\mathbb{Q}_3$.
:::

::: solution exr:lqfm-invariants-three
$d = 6$, and $\varepsilon = (1, 2)(1, 3)(2, 3) = \left(\frac23\right) = -1$. The condition for a zero is $\varepsilon = (-1, -6)$. This symbol is $\left(\frac{-1}3\right) = -1$. So the form is isotropic. We can see it directly: $-2 \equiv 1 \pmod 3$ is a square, and $(\sqrt{-2}, 1, 0)$ is a zero.
:::

::: solution exr:lqfm-steinberg
For $z^2 = ax^2 - ay^2$ we take $(x, y, z) = (1, 1, 0)$. For $z^2 = ax^2 + (1 - a)y^2$ we take $(1, 1, 1)$.

Let $s = a + b \neq 0$. Then $\frac as + \frac bs = 1$, so $1 = \left( \frac as, \frac bs \right)$. Dividing by $s$ is the same as multiplying by $s$ modulo squares. So
$$ 1 = (as, bs) = (a, b)(a, s)(s, b)(s, s) = (a, b)(s, ab)(s, -1) = (a, b)(s, -ab) . $$
This is the claim.
:::

::: solution exr:lqfm-forms-five
By @prop:lqfm-finite there are two classes, with $d = 1$ and $d = 2$. They are $\langle 1, 1 \rangle$ and $\langle 1, 2 \rangle$.

As $-1 = 2^2$, the first form is equivalent to $H = xy$. The equation $xy = 0$ has $9$ solutions, and $xy = c$ has $4$ solutions for each $c \neq 0$. Check: $9 + 4 \cdot 4 = 25$.

For the second form $-2 = 3$ is not a square, so the only zero is $(0, 0)$. The form is $x^2 - 3y^2$, the norm from the field with $25$ elements. The norm is a homomorphism from the $24$ nonzero elements to $\mathbb{F}_5^\times$. The form represents each $c \neq 0$ by @prop:lqfm-finite, so all fibers have the same size. So each $c \neq 0$ has $6$ solutions. Check: $1 + 4 \cdot 6 = 25$.
:::

::: solution exr:lqfm-two-squares
The number $a$ is represented by $\langle 1, 1 \rangle$ if and only if $\langle a, a \rangle$ represents $1$, that is, $(a, a) = (a, -1) = 1$.

- $p \equiv 1 \pmod 4$: the number $-1$ is a square, so all $a \in \mathbb{Q}_p^\times$ are sums of two squares.
- $p \equiv 3 \pmod 4$: we have $(a, -1) = (-1)^{v_p(a)}$. So $a$ is a sum of two squares exactly if $v_p(a)$ is even.
- $p = 2$: for $a = 2^mu$ we have $(a, -1) = (-1)^{e(u) + m\,o(-1)} = (-1)^{e(u)}$. So the condition is $u \equiv 1 \pmod 4$.
:::

::: solution exr:lqfm-real
1. Over $\mathbb{C}$ each $b$ is a square, so $(a, b) = 1$ always. The theorem holds, because each $a$ is a square. Over $\mathbb{R}$ the equation $z^2 = ax^2 + by^2$ has a zero if $a > 0$ or $b > 0$: take $(1, 0, \sqrt a)$ or $(0, 1, \sqrt b)$. If both are negative, there is none. So $(a, b) = -1$ exactly for $a, b < 0$. This is bimultiplicative, because it depends only on the signs. For $a < 0$ the group $N_a$ of the positive numbers has index $2$. So the theorem holds for $\mathbb{R}$ too.
2. The pairs of two negative entries count, so $\varepsilon = (-1)^{s(s - 1)/2}$. Also $d = (-1)^s$. The two signs are $1, 1$ for $s \equiv 0$, then $-1, 1$ for $s \equiv 1$, then $1, -1$ for $s \equiv 2$ and $-1, -1$ for $s \equiv 3$ modulo $4$, with $d$ first. So $d$ and $\varepsilon$ decide $s$ modulo $4$. The number $s$ is between $0$ and $n$. So the three invariants decide the class exactly for $n \leq 3$. For $n = 4$ the values $s = 0$ and $s = 4$ have the same invariants.
:::

::: solution exr:lqfm-infinitely-many
For $n = 2$ we have $Q \cong H$ by @prop:lqfm-isotropic. The zeros of $xy$ are the multiples of $(1, 0)$ and of $(0, 1)$.

For $n \geq 3$ we have $Q \cong H \perp Q'$, where $Q'$ has rank $n - 2 \geq 1$ and is nondegenerate. So there is a $w$ with $c = Q'(w) \neq 0$. For $t \in K^\times$ the vector $\left( t, -\frac ct, w \right)$ is a zero. Two of these vectors with different $t$ are not multiples of each other, because they have the same last part $w \neq 0$. As $K$ is infinite, there are infinitely many.
:::

::: solution exr:lqfm-ones-threes
Both forms have rank $2$ and $d = 1$. The Hasse invariants are $1$ and $(3, 3) = (3, -1)$. By @ex:lqfm-three-minus-one the second one is $-1$ for $p = 2$ and $p = 3$, and $1$ for all other $p$. So the forms are equivalent exactly for $p \neq 2, 3$.
:::

::: solution exr:lqfm-quaternary-three
Take $Q = \langle 1, 1, 3, 3 \rangle$. Let $x^2 + y^2 + 3(z^2 + w^2) = 0$ with a primitive vector in $\mathbb{Z}_3^4$. Then $x^2 + y^2 \equiv 0 \pmod 3$. As $-1$ is not a square modulo $3$, both $x$ and $y$ are divisible by $3$. So $9$ divides $3(z^2 + w^2)$, and $z^2 + w^2 \equiv 0 \pmod 3$. Then $z$ and $w$ are divisible by $3$ too, a contradiction.

Here $d = 9 = 1$. The only symbol that is not $1$ is $(3, 3) = -1$, so $\varepsilon = -1$. But $(-1, -1) = 1$ over $\mathbb{Q}_3$. So $\varepsilon \neq (-1, -1)$, as the theorem demands.
:::

::: solution exr:lqfm-cancellation-integers
1. Let $Q = x^2 + y^2 - z^2$ with the bilinear form $B$. Take $e = (1, 0, 1)$, $f = (0, 1, -1)$ and $g = (1, -1, 1)$. Then $Q(e) = Q(f) = 0$ and $Q(g) = 1$. Also $B(e, f) = 0 + 0 + 1 = 1$, $B(e, g) = 1 + 0 - 1 = 0$ and $B(f, g) = 0 - 1 + 1 = 0$. So $Q(xe + yf + zg) = 2xy + z^2$. The matrix with the rows $e, f, g$ has the determinant $1 \cdot (1 - 1) + 1 \cdot (0 - 1) = -1$.
2. All values of $2xy$ at whole numbers are even, but $x^2 - y^2$ has the value $1$ at $(1, 0)$. Equivalent forms over $\mathbb{Z}$ have the same values.
3. We have $x^2 + y^2 - z^2 \cong (x^2 - y^2) \perp z^2$ by exchanging variables. So $2xy \perp \langle 1 \rangle$ and $(x^2 - y^2) \perp \langle 1 \rangle$ are equivalent, but we cannot cancel $\langle 1 \rangle$.
:::

::: solution exr:lqfm-gaussian
1. The space has the dimension $2 + 2 = 4$, so it is enough to show that the four classes are independent. Suppose that $s = 5^ai^b\eta^c\pi^d$ is a square, with exponents $0$ or $1$. The valuation of a square is even, so $d = 0$. The norm of a square is a square in $\mathbb{Q}_2$. The norms of $5$, $i$ and $\eta$ are $25$, $1$ and $9 + 4 = 13$. As $13 \equiv 5 \pmod 8$ is not a square, $c = 0$. Now let $(x + yi)^2 = x^2 - y^2 + 2xyi$ with $x, y \in \mathbb{Q}_2$. If this is $5$, then $xy = 0$, and $5$ or $-5$ is a square in $\mathbb{Q}_2$, which is false. If it is $i$ or $5i$, then $x = \pm y$ and $2x^2 = \pm1$ or $2x^2 = \pm5$. The left side has odd valuation and the right side is a unit. So $a = b = 0$.
2. The residue field of $K$ is $\mathbb{F}_2$, because $K/\mathbb{Q}_2$ is ramified. The field $\mathbb{Q}_2(\sqrt5)$ contains a root $\zeta$ of $x^2 + x + 1$, which has no root in $\mathbb{F}_2$. So $K(\sqrt5) = K(\zeta)$ is the unramified quadratic extension of $K$. By @prop:lunr-norm-units its norms are the elements with even valuation, and $(5, b) = (-1)^{v_K(b)}$. Next, $(a, a) = (a, -1) = 1$, because $-1 = i^2$ is a square.
3. We use $(a, b) = 1$ if $ax^2 + by^2 = 1$ for some $x, y$. From $\pi = 1 - i^3$ we get $i \cdot i^2 + \pi \cdot 1^2 = 1$, so $(i, \pi) = 1$. From $\pi^2 = 2i$ we get $i\pi^3 = -2\pi = -2 - 2i$, so indeed $\eta = 1 - i\pi^3$. Then $i\pi \cdot \pi^2 + \eta \cdot 1^2 = 1$ and $(i\pi, \eta) = 1$. Hence $(i, \eta) = (\pi, \eta)$. Now $i$ is not a square, so there is a class $b$ with $(i, b) = -1$. But $(i, 5) = (i, i) = (i, \pi) = 1$. So $(i, \eta) = -1$, and $(\pi, \eta) = -1$ too.

| Symbol | with $5$ | with $i$ | with $\eta$ | with $\pi$ |
| --- | --- | --- | --- | --- |
| row of $5$ | $1$ | $1$ | $1$ | $-1$ |
| row of $i$ | $1$ | $1$ | $-1$ | $1$ |
| row of $\eta$ | $1$ | $-1$ | $1$ | $-1$ |
| row of $\pi$ | $-1$ | $1$ | $-1$ | $1$ |
:::

::: solution exr:lqfm-nine-variables
We multiply $Q_1$ and $Q_2$ by a power of $t$, so that all coefficients are in $\mathcal{O} = \mathbb{F}_q[[t]]$. By part 2 of @prop:lhen-compactness it is enough to find, for each $r \geq 1$, a primitive common zero modulo $t^r$.

Fix $r$. We replace each coefficient by its part of degree less than $r$. This changes nothing modulo $t^r$. So we may take the coefficients to be polynomials of degree at most $r - 1$. We look for a zero with $x_i = \sum_{j < m}x_{ij}t^j$ and $x_{ij} \in \mathbb{F}_q$. These are $9m$ unknowns. The value $Q_1(x)$ is a polynomial in $t$ of degree at most $2(m - 1) + r - 1$. Its $2m + r - 2$ coefficients are quadratic forms in the $x_{ij}$, or zero. The same holds for $Q_2$. The sum of all degrees is at most $2 \cdot 2 \cdot (2m + r - 2) = 8m + 4r - 8$. This is less than $9m$ if $m > 4r - 8$. For such an $m \geq 1$ the theorem gives a common zero $x \neq 0$ whose coordinates are polynomials.

We divide $x$ by the largest power of $t$ that divides all coordinates. The result is still a common zero of the two forms with polynomial coefficients, and it is primitive. So it is a primitive common zero of $Q_1$ and $Q_2$ modulo $t^r$.
:::

::: solution exr:lqfm-class-count
By @cor:lcdv-square-classes there are $N = 2^{d + 2}$ square classes. @prop:lqfm-existence gives $2^{d + 2}$ classes of rank $1$, $2^{d + 3} - 1$ classes of rank $2$, and $2^{d + 3}$ classes of each rank $n \geq 3$.

By @cor:lqfm-anisotropic the number of anisotropic classes is $N + 2(N - 1) + N + 1 = 4N - 1 = 2^{d + 4} - 1$. For $\mathbb{Q}_2$ this is $8 + 14 + 8 + 1 = 31$. If we count the form of rank $0$ too, we get the power of two $2^{d + 4}$.
:::

::: solution exr:lqfm-other-convention
The new factors are $(a_i, a_i) = (a_i, -1)$, and their product is $(-1, a_1 \cdots a_n) = (-1, d)$.

*Sums.* We have $(-1, d(Q \perp Q')) = (-1, d(Q))(-1, d(Q'))$. So $\tilde\varepsilon(Q \perp Q') = \tilde\varepsilon(Q)\,\tilde\varepsilon(Q')\,(d(Q), d(Q'))$, the same rule as before.

*Zeros.* For $n = 2$ the condition is $d = -1$ as before, and then $\tilde\varepsilon = (-1, -1)$. For $n = 3$ the condition $\varepsilon = (-1, -d)$ becomes $\tilde\varepsilon = (-1, -d)(-1, d) = (-1, -1)$. For $n = 4$ it is $d \neq 1$ or $\tilde\varepsilon = (-1, -1)$, because $\tilde\varepsilon = \varepsilon$ for $d = 1$. So in this convention the sign $(-1, -1)$ stands in all three cases.
:::

::: solution exr:lqfm-even-clifford
Let $Q \cong \langle a, b, c \rangle$ with the orthogonal basis $e_1, e_2, e_3$. The product $abc$ is a square, so after a change of $e_3$ by a factor we may take $abc = 1$. In the Clifford algebra $e_1^2 = a$, $e_2^2 = b$, $e_3^2 = c$, and different $e_i$ anticommute. The even part has the basis $1, e_1e_2, e_2e_3, e_1e_3$.

Put $u = e_1e_2$ and $w = e_2e_3$. Then $u^2 = -ab$ and $w^2 = -bc$. Also $uw = e_1e_2^2e_3 = b\,e_1e_3$, and $wu = e_2e_3e_1e_2 = e_3e_1e_2^2 = -b\,e_1e_3$. So $wu = -uw$. By @lem:csa-quaternion-maps there is a homomorphism $\mathsf A_{-ab, -bc} \to \operatorname{Cl}^0(Q)$. The algebra on the left is simple, so the map is injective, and both sides have dimension $4$. So $\operatorname{Cl}^0(Q) \cong \mathsf A_{-ab, -bc}$.

By @eq:lqfm-quaternion-norm the norm on the pure quaternions of this algebra is $\langle ab, bc, (-ab)(-bc) \rangle = \langle ab, bc, ab^2c \rangle \cong \langle ab, bc, ac \rangle$. From $abc = 1$ we get $ab = \frac1c$, which is $c$ up to squares. In the same way $bc$ is $a$ and $ac$ is $b$. So the norm on the pure quaternions is equivalent to $\langle c, a, b \rangle \cong Q$, and the whole norm is $\langle 1 \rangle \perp Q$.

By @lem:lqfm-quaternion-norm $\operatorname{Cl}^0(Q) \cong \operatorname{Cl}^0(Q')$ if and only if $\langle 1 \rangle \perp Q \cong \langle 1 \rangle \perp Q'$. By @thm:lqfm-cancellation this is the same as $Q \cong Q'$.
:::

::: solution exr:lqfm-compute-random
The function `Invariants` in `examples/T5/hilbert` gives the class. With the random numbers of `TestRandomForms` in the test file we got this table:

| Value of $d$ | $1$ | $3$ | $5$ | $7$ | $2$ | $6$ | $10$ | $14$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| forms with $\varepsilon = 1$ | $47$ | $84$ | $31$ | $80$ | $55$ | $63$ | $49$ | $61$ |
| forms with $\varepsilon = -1$ | $79$ | $61$ | $92$ | $52$ | $54$ | $63$ | $70$ | $59$ |

All $16$ classes occur, and $583$ of the $1000$ forms are isotropic.

*The expected shares.* A random whole number has even $2$-adic valuation with probability $\frac12 + \frac18 + \dots = \frac23$. The four classes of units are equally frequent. So each of the classes $1, 3, 5, 7$ has the probability $\frac16$, and each of $2, 6, 10, 14$ has the probability $\frac1{12}$. The sum over the $8^3$ triples of classes gives the share of each class of forms. For $d$ in $1, 3, 5, 7$ the isotropic class has the share $\frac1{12}$ and the anisotropic one $\frac5{108}$. For $d$ in $2, 6, 10, 14$ the shares are $\frac1{16}$ and $\frac{25}{432}$. So the share of the isotropic forms is $4 \cdot \frac1{12} + 4 \cdot \frac1{16} = \frac7{12}$, which means about $583$ of $1000$. In each class of $d$ the isotropic form is the more frequent one.
:::

::: solution exr:lqfm-lean-three-squares
```lean
import Mathlib.NumberTheory.Padics.RingHoms

theorem one_add_ne (b c : ℤ_[2]) : 1 + b ^ 2 + c ^ 2 ≠ 0 := by
  intro h
  have h' := congrArg (PadicInt.toZModPow 2) h
  simp only [map_add, map_one, map_pow, map_zero] at h'
  revert h'
  generalize PadicInt.toZModPow 2 b = u
  generalize PadicInt.toZModPow 2 c = v
  revert u v
  decide

theorem all_zero (x y z : ℚ_[2]) (hy : ‖y‖ ≤ ‖x‖) (hz : ‖z‖ ≤ ‖x‖)
    (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) : x = 0 ∧ y = 0 ∧ z = 0 := by
  by_cases hx : x = 0
  · subst hx
    simp only [norm_zero, norm_le_zero_iff] at hy hz
    exact ⟨rfl, hy, hz⟩
  · have h1 : ‖y / x‖ ≤ 1 := by
      rw [norm_div]; exact div_le_one_of_le₀ hy (norm_nonneg x)
    have h2 : ‖z / x‖ ≤ 1 := by
      rw [norm_div]; exact div_le_one_of_le₀ hz (norm_nonneg x)
    have e : 1 + (y / x) ^ 2 + (z / x) ^ 2 = 0 := by
      field_simp
      linear_combination h
    exact absurd (Subtype.ext e) (one_add_ne ⟨y / x, h1⟩ ⟨z / x, h2⟩)

example (x y z : ℚ_[2]) (h : x ^ 2 + y ^ 2 + z ^ 2 = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  rcases le_total ‖y‖ ‖x‖ with a | a
  · rcases le_total ‖z‖ ‖x‖ with b | b
    · exact all_zero x y z a b h
    · obtain ⟨hz, hx, hy⟩ := all_zero z x y b (a.trans b) (by linear_combination h)
      exact ⟨hx, hy, hz⟩
  · rcases le_total ‖z‖ ‖y‖ with b | b
    · obtain ⟨hy, hx, hz⟩ := all_zero y x z a b (by linear_combination h)
      exact ⟨hx, hy, hz⟩
    · obtain ⟨hz, hx, hy⟩ := all_zero z x y (a.trans b) b (by linear_combination h)
      exact ⟨hx, hy, hz⟩
```
The first lemma is a check of the $16$ pairs of residues modulo $4$, and `decide` does it. The second lemma divides by $x$, which has the largest absolute value, so that $\frac yx$ and $\frac zx$ are in $\mathbb{Z}_2$. The rest is a choice of the largest coordinate.
:::
