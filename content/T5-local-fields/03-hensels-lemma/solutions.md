---
title: Solutions
---

## Check yourself

::: answer chk:lhen-opening
1. The roots are $42, 44, 169$ modulo $256$, so modulo $8$ they are $2$, $4$ and $1$. The solutions $0$ and $6$ are not the reduction of a root.
2. The sum of the roots is $-1$ by the coefficient of $x^2$, and $255 \equiv -1 \pmod{256}$.
3. Modulo $2$ it is $1$, modulo $4$ they are $1$ and $3$, and modulo $8$ there is none, because the squares modulo $8$ are $0, 1, 4$. So $x^2 - 5$ has no root in $\mathbb{Z}_2$.
:::

::: answer chk:lhen-factorization
1. With $s, t$ for the next digits, $(x^2 + 7 + 25s)(x^2 + 18 + 25t)$ needs $s + t \equiv -1$ and $18s + 7t \equiv -5 \equiv 0 \pmod 5$, because $126 = 1 + 5 \cdot 25$. This gives $s = 2$, $t = 2$ and $(x^2 + 57)(x^2 + 68)$.
2. We have $x^2 - 6 \equiv (x - 1)(x + 1)$. So $x^2 - 6 = (x - \rho)(x + \rho)$ with $\rho \equiv 1 \pmod 5$ and $\rho^2 = 6$. For $x^2 - 5 \equiv x^2$ the only coprime factorizations have a constant factor, and the theorem gives nothing new.
3. Then $g$ is a unit of $\mathcal{O}$ and $h = g^{-1}f$. This is true without a theorem.
:::

::: answer chk:lhen-ends
1. The middle coefficient is the largest, so the polynomial splits. The roots have the absolute values $\lvert 14/3 \rvert = \frac17$ and $\lvert 3/7 \rvert = 7$, so they are different.
2. $\lvert f(0) \rvert > 1$, and no other coefficient has a larger absolute value.
3. No. We have $\lvert \frac13 \rvert_3 = 3$, and the coefficients at the ends have the absolute values $1$ and $\frac13$.
:::

::: answer chk:lhen-roots
1. All four. The derivative $2a - 1$ is always a unit, and $a^2 - a + 4$ is always even. The starts $0$ and $2$ give the even root, which is $0$ modulo $4$. The sum of the roots is $1$, so $1$ and $3$ give the root that is $1$ modulo $4$.
2. The residue field is $\mathbb{F}_9$, so there are $8$.
3. Every element of $1 + \mathfrak{m}$ is a cube, since $3$ is a unit. A unit is a cube only if its class in $\mathbb{F}_4^\times$ is a cube. This group has order $3$, so only the units in $1 + \mathfrak{m}$ are cubes.
:::

::: answer chk:lhen-several
1. The determinant is $2x^2 - 2y^2$, and at $(1, 2)$ it is $-6$, a unit. The two polynomials have the values $0$ and $-5$ there. So @thm:lhen-several applies with $\lvert J \rvert = 1$, and the zero is the only one with $\lVert \xi - (1, 2) \rVert < 1$.
2. It is $(-2 + 3)^2 = 1$. So the two factors are coprime modulo each prime, and over $\mathbb{Z}_5$ they lift in exactly one way.
3. The error is $c$ and the resultant is $2$. The condition is $\lvert c \rvert < \frac14$, so $c \in 8\mathbb{Z}_2$.
:::

::: answer chk:lhen-congruences
1. Modulo $3$ there are the $4$ zeros $(0, \pm1)$ and $(\pm1, 0)$, and all are smooth. So the numbers are $4$, $12$ and $36$.
2. From $4 \mid x^2 - 2y^2$ we get that $x$ is even, then $4 \mid 2y^2$, and $y$ is even. By @prop:lhen-compactness the equation has only the zero $(0, 0)$, so $2$ is not a square in $\mathbb{Q}_2$.
3. The derivative $2x$ is $0$ modulo $2$ at each zero, so no zero is smooth.
:::

::: answer chk:lhen-henselian
1. Yes. The maximal ideal is $0$, and the reduction changes nothing.
2. Take $x^2 - 17$ and $a = 1$. Then $\lvert -16 \rvert_2 = \frac1{16} < \frac14 = \lvert 2 \rvert_2^2$, but $17$ is not a square in $\mathbb{Q}$.
3. The squares in $\mathbb{F}_7^\times$ are $1, 2, 4$. So $A$ contains a square root of $2$ and of $15 \equiv 1$, and none of $3$.
:::

::: answer chk:lhen-computing
1. We need $2^{10} = 1024 \geq 1000$, so $10$ steps. The step by step proof needs $999$.
2. It is irreducible. The degree of a factor over $\mathbb{Z}$ is a sum of some of the numbers $2, 3$ and also a sum of some of the numbers $1, 4$. Only $0$ and $5$ are both.
3. Modulo $5$ it is $x^4 - 1 = (x - 1)(x + 1)(x - 2)(x + 2)$. The products $(x - 1)(x - 2) \equiv x^2 + 2x + 2$ and $(x + 1)(x + 2) \equiv x^2 - 2x + 2$ are the factors over $\mathbb{Z}$.
:::

## Exercises

::: solution exr:lhen-root-minus-one
We have $5^2 = 25 = -1 + 2 \cdot 13$. With $x = 5 + 13s$ the condition modulo $13^2$ is $2 + 10s \equiv 0 \pmod{13}$, so $s = 5$ and $x = 70$. In the next step $70^2 + 1 = 4901 = 29 \cdot 13^2$, and $29 + 140s \equiv 0 \pmod{13}$ gives $s = 1$ and $x = 239$. Now $239^2 + 1 = 57122 = 2 \cdot 13^4$, so the next digit is $0$. One root is
$$ 5 + 5 \cdot 13 + 1 \cdot 13^2 + 0 \cdot 13^3 + \cdots . $$
The other is its negative $28561 - 239 = 28322 = 8 + 7 \cdot 13 + 11 \cdot 13^2 + 12 \cdot 13^3$ modulo $13^4$.
:::

::: solution exr:lhen-cubes-seven
The number $7$ is no cube, since its order $1$ is not divisible by $3$. A unit $u$ is a cube exactly when its class in $\mathbb{F}_7^\times$ is a cube, because the roots of $x^3 - \bar u$ are simple. The cubes there are $\pm1$. So $6 \equiv -1$ and $8 = 2^3$ are cubes, and $2$ is not.
:::

::: solution exr:lhen-factor-three
Modulo $3$ it is $x^3 - x = x(x - 1)(x + 1)$. The factors are coprime. We search the roots modulo $27$ in each class. The values at $0, 3, 6$ are $6, 30, 216$, and $216 = 8 \cdot 27$, so $6$ is a root modulo $27$. In the same way we find $25$ and $23$. The sum is $54 \equiv 0$, as it must be, and
$$ x^3 - x + 6 \equiv (x - 6)(x - 25)(x - 23) \equiv (x - 6)(x + 2)(x + 4) \pmod{27} . $$
:::

::: solution exr:lhen-no-simple-root
Take $f(x) = x^2 - 17$. Modulo $2$ it is $(x + 1)^2$. It is irreducible over $\mathbb{Q}$, and it has a root in $\mathbb{Z}_2$, since $\lvert 17 - 1 \rvert_2 < \lvert 2 \rvert_2^2$ (@prop:lhen-powers).
:::

::: solution exr:lhen-artin-schreier
A root in $\mathbb{Q}_2$ lies in $\mathbb{Z}_2$, since the polynomial is monic with coefficients in $\mathbb{Z}_2$. For each $x \in \mathbb{Z}_2$ the number $x^2 + x$ is even. So a root forces $a$ to be even. If $a$ is even, the reduction is $x(x + 1)$ with two simple roots, and both lift.

The polynomial has a root exactly when its discriminant $1 - 4a$ is a square. So a unit of the form $1 - 4a$ is a square exactly when $a$ is even, that is, when the unit is $1$ modulo $8$. The units that are $3$ modulo $4$ are no squares modulo $4$. This gives the squares among the units of $\mathbb{Z}_2$ without division by $2$.
:::

::: solution exr:lhen-not-integral
Let $g(y) = y^nf(1/y)/a_0 = y^n + \frac{a_1}{a_0}y^{n - 1} + \dots + \frac{a_{n - 1}}{a_0}y + \frac1{a_0}$. It is irreducible, because a factorization of $g(y)$ gives one of $f(x)$. Its constant term is in $p\mathbb{Z}_p$. By part 2 of @cor:lhen-ends, $g(y) \in \mathbb{Z}_p[y]$. Write $\bar g = y^rh_1$ with $h_1(0) \neq 0$ and $r \geq 1$. If $r < n$, then @thm:lhen-factorization gives a factor of degree $r$. So $\bar g = y^n$, and $\lvert a_i/a_0 \rvert < 1$ for $1 \leq i \leq n - 1$.

An example is $f(x) = x^3 + p^{-1}x^2 + p^{-2}x + p^{-4}$, with $g(y) = y^3 + p^2y^2 + p^3y + p^4$. A polynomial of degree $3$ without a root is irreducible. Let $g(y) = 0$ and let $s$ be the order of $y \in \mathbb{Q}_p$. The four terms have the orders $3s$, $2 + 2s$, $3 + s$ and $4$. For $s \leq 1$ the first is smaller than all others, and for $s \geq 2$ the last. So the sum is not $0$.
:::

::: solution exr:lhen-quartic-every-prime
Over $\mathbb{Q}$ use the criterion of Eisenstein for $(x + 1)^4 + 1 = x^4 + 4x^3 + 6x^2 + 4x + 2$ at $2$. Modulo $2$ we have $x^4 + 1 = (x^2 + 1)^2$. Let $p$ be odd. If $-1$ and $2$ are not squares modulo $p$, then their product $-2$ is one. So there is an $r$ with $r^2 = -1$, $2$ or $-2$, and in the three cases
$$ x^4 + 1 = (x^2 + r)(x^2 - r) , \quad (x^2 + rx + 1)(x^2 - rx + 1) , \quad (x^2 + rx - 1)(x^2 - rx - 1) . $$
:::

::: solution exr:lhen-hyperbola
Modulo $p$ the equation is $xy = 0$ with $2p - 1$ zeros. The derivatives are $y$ and $x$, so all zeros except $(0, 0)$ are smooth. For $n \geq 2$ no zero lies over $(0, 0)$, since $xy$ is then divisible by $p^2$ and $p$ is not. So by @prop:lhen-smooth there are $2(p - 1)p^{n - 1}$ zeros modulo $p^n$. The rule fails at $(0, 0)$, which has $0$ zeros above it and not $p$.
:::

::: solution exr:lhen-roots-power-series
They are the elements of $\mathbb{F}_q^\times$. Let $\zeta^n = 1$ with $n = p^rm$ and $p \nmid m$. Then $(\zeta^m - 1)^{p^r} = \zeta^n - 1 = 0$, so $\zeta^m = 1$. By @prop:lhen-roots-of-unity there are exactly $q - 1$ roots of unity with order prime to $p$. The $q - 1$ constants are such roots.
:::

::: solution exr:lhen-accuracy
1. By @prop:lhen-newton, $\lvert \xi - a \rvert = \lvert f(a) \rvert/\lvert 2a \rvert = \lvert 2a \rvert\,t$. This is the claim for $n = 0$. The step is $a_{n + 1} = \frac12(a_n + u/a_n)$ with $u = \xi^2$, so
$$ a_{n + 1} - \xi = \frac{(a_n - \xi)^2}{2a_n} . $$
We have $\lvert a_n - a \rvert < \lvert 2a \rvert \leq \lvert a \rvert$, so $\lvert a_n \rvert = \lvert a \rvert$. By induction $\lvert \xi - a_{n + 1} \rvert = \lvert 2a \rvert^2t^{2^{n + 1}}/\lvert 2a \rvert$.
2. Here $f(3) = 7$ and $f'(3) = 6$, so $t = \frac17$ and $\lvert \xi - a_n \rvert = 7^{-2^n}$. We need $2^n \geq 100$, so $7$ steps. They give exactly $128$ digits. The first step gives $\frac{11}6$, with $(\frac{11}6)^2 - 2 = \frac{49}{36}$.
:::

::: solution exr:lhen-selmer-small
*The prime $2$.* Put $y = 0$, $z = 1$. The equation $3x^3 + 5 = 0$ has the simple root $1$ modulo $2$.

*The prime $5$.* Put $z = 0$, $y = 1$. Modulo $5$ the equation $3x^3 + 4 = 0$ has the root $3$, since $3 \cdot 27 + 4 = 85$. The derivative $9 \cdot 9$ is not $0$ modulo $5$.

*The prime $3$.* Put $x = 0$, $z = 1$. For $f(y) = 4y^3 + 5$ and $a = 7$ we have $f(7) = 1377 = 3^4 \cdot 17$ and $f'(7) = 12 \cdot 49$. So $\lvert f(7) \rvert_3 = 3^{-4} < 3^{-2} = \lvert f'(7) \rvert_3^2$, and @prop:lhen-newton gives a root.

The equation has the real zero with $z = 0$ and $x^3 = -\frac43y^3$ too. Selmer proved that it has no rational zero other than $(0, 0, 0)$ [@selmer1951].
:::

::: solution exr:lhen-selmer-large
By @prop:lhen-smooth it is enough to find a zero modulo $p$ other than $(0, 0, 0)$. If $x \neq 0$ there, then the derivative $9x^2$ is not $0$, and $y$ and $z$ are similar.

If $p \equiv 2 \pmod 3$, then $3$ is prime to $p - 1$ and every element of $\mathbb{F}_p$ is a cube. Take $y = 1$, $z = 0$ and $x^3 = -\frac43$.

Let $p \equiv 1 \pmod 3$ and $n = \frac{p - 1}3$. Suppose that two of the coefficients $3, 4, 5$ lie in the same coset of $C_0$, say $a$ and $b$. Then $-b/a$ is a cube, since $-1 = (-1)^3$. So $ax^3 + b = 0$ has a solution, with the third coordinate $0$.

Now let the three coefficients lie in different cosets. We need $u \in C_0$, $v \in C_1$ and $w \in C_2$ with $u + v + w = 0$. Then each term has the form coefficient times a cube. We divide by $u$ and use $-1 \in C_0$. So we need a $v \in C_1$ with $v + 1 \in C_2$.

Let $N_{ij}$ be the number of $v \in C_i$ with $v + 1 \in C_j$, with the indices modulo $3$. The map $v \mapsto -1 - v$ gives $N_{ij} = N_{ji}$. The map $v \mapsto 1/v$ gives $N_{ij} = N_{-i, j - i}$, because $1 + \frac1v = \frac{v + 1}v$. So
$$ N_{11} = N_{20} = N_{02} , \qquad N_{10} = N_{01} . $$
The sum over $j$ of $N_{0j}$ is $n - 1$, because $v = -1$ is left out, and the sum of $N_{1j}$ is $n$. So
$$ N_{12} = n - N_{01} - N_{02} = N_{00} + 1 \geq 1 . $$
:::

::: solution exr:lhen-factor-digits
Put $G = g - g^*$ and $H = h - h^*$. The degrees of $g$ and $g^*$ are equal, so $\deg G < \deg g$. We have
$$ f - f^* = gH + h^*G . $$
Let $c$ be a coefficient of $G$ or $H$ with the largest absolute value. The case $c = 0$ is trivial. The equation gives $\lVert f - f^* \rVert \leq \lvert c \rvert$. Suppose that the inequality is strict. We divide by $c$ and reduce. With $G_1, H_1 \in k[x]$ for the reductions of $G/c$ and $H/c$, not both $0$, we get $\bar gH_1 = -\bar hG_1$. Since $\bar g$ and $\bar h$ are coprime, $\bar g$ divides $G_1$. By the degree $G_1 = 0$, and then $H_1 = 0$, a contradiction.

So $f$ modulo $\pi^m$ fixes all $m$ digits of the coefficients of both factors. It fixes no more, because a change of $g$ in the next digit changes $f$ only in the next digit.
:::

::: solution exr:lhen-liouville
Let $f(x) \in \mathbb{Z}[x]$ be nonzero of degree $d$ with $f(\xi) = 0$, and let $C$ be the sum of the absolute values of its coefficients. The integers $s_N$ are different, so $f(s_N) \neq 0$ for large $N$. In $\mathbb{Z}_p$ the number $s_N - \xi$ divides $f(s_N) - f(\xi) = f(s_N)$. So $p^{(N + 1)!}$ divides $f(s_N)$, and
$$ p^{(N + 1)!} \leq \lvert f(s_N) \rvert \leq C s_N^d \leq C(2p^{N!})^d $$
with the usual absolute value of $\mathbb{R}$. So $(N + 1)! - dN! = N!\,(N + 1 - d)$ is bounded, which is false.
:::

::: solution exr:lhen-algebraic-series
1. The elements of $\mathbb{Q}((t))$ that are algebraic over $\mathbb{Q}(t)$ form a field $K_0$ with $t \in K_0$. The ring $A$ is its valuation ring, with the value group of $\mathbb{Q}((t))$ and with residue field $\mathbb{Q} \subset A$. Let $f(x) \in A[x]$ be monic with a simple root modulo $t$. It lifts to a root in the complete ring $\mathbb{Q}[[t]]$. This root is algebraic over $K_0$, so it is algebraic over $\mathbb{Q}(t)$ and lies in $A$.
2. The polynomial $x^2 - (1 + t)$ has the simple root $1$ modulo $t$, so it has a root in $A$. Suppose that $e(t)$ is algebraic, with the minimal polynomial $x^d + c_{d - 1}x^{d - 1} + \dots + c_0$ over $\mathbb{Q}(t)$. We put $x = e(t)$ and take the derivative with $e' = e$. Then we subtract $d$ times the equation itself. This gives
$$ \sum_{i < d} \bigl( c_i' + (i - d)c_i \bigr)e^i = 0 . $$
The degree $d$ is minimal, so all coefficients are $0$, and $c_0' = dc_0$. Here $c_0 \neq 0$, since $e \neq 0$. For a quotient of two polynomials, the difference of the degrees of numerator and denominator is smaller for the derivative than for the function, or the derivative is $0$. So $c_0' = dc_0$ is impossible.
3. The polynomials in $t$ lie in $A$, and the partial sums of $e(t)$ converge to $e(t) \notin A$. The second proof is as in @prop:lhen-algebraic: $\mathbb{Q}(t)$ is countable, so $A$ is countable. The ring $\mathbb{Q}[[t]]$ is not countable, and $A$ is dense in it.
:::

::: solution exr:lhen-near-polynomials
*Reduction to integral coefficients.* Choose $r \geq 0$ with $p^{r(n - i)}a_i \in \mathbb{Z}_p$ for each coefficient $a_i$ of $f(x)$. For $\lVert f - g \rVert \leq 1$ this holds for $g(x)$ too. The polynomials $p^{rn}f(x/p^r)$ and $p^{rn}g(x/p^r)$ have the roots multiplied by $p^r$, and their distance is at most $\lVert f - g \rVert$. So let $f, g \in \mathbb{Z}_p[x]$. Then all roots in $\mathbb{Q}_p$ lie in $\mathbb{Z}_p$.

*Near the roots.* Let $\xi_1, \dots, \xi_s$ be the roots of $f(x)$ in $\mathbb{Z}_p$, and let $B_i$ be the disc $\lvert x - \xi_i \rvert < \lvert f'(\xi_i) \rvert$. By @prop:lhen-newton, $\xi_i$ is the only root of $f(x)$ in $B_i$. Two discs that meet are nested, so the $B_i$ are disjoint. Let $\delta$ be the smallest $\lvert f'(\xi_i) \rvert$, or $1$ if $s = 0$, and let $\lVert f - g \rVert < \delta^2$. Then $\lvert g'(\xi_i) \rvert = \lvert f'(\xi_i) \rvert \geq \delta$ and $\lvert g(\xi_i) \rvert < \delta^2$. So $g(x)$ has exactly one root in $B_i$.

*Away from the roots.* The set $\mathbb{Z}_p$ without the discs $B_i$ is closed, so it is compact. If it is empty, we are done. Otherwise $\lvert f(x) \rvert$ has a minimum $\mu > 0$ on it. For $\lVert f - g \rVert < \mu$ the polynomial $g(x)$ has no root there. So $\varepsilon = \min(\delta^2, \mu)$ is enough.

The polynomial $x^2$ has one root. Near it $x^2 - p^{2r}$ has two roots, and $x^2 - p^{2r + 1}$ has none.
:::

::: solution exr:lhen-no-compactness
1. Whether $a \in C_m$ depends only on $a$ modulo $t$. So $C_m$ and its complement are unions of classes, and both are open. No integer is $\geq m$ for all $m$, so the intersection is empty. So $\mathcal{O}$ is not compact. In the proof the sets $Z_m$ are still closed, not empty and nested, but there are infinitely many classes modulo $t^m$, and the last step fails.
2. The polynomials $f$ and $f'$ are coprime over $\mathbb{Q}((t))$. After multiplication by a common denominator, there are $u, v \in \mathcal{O}[x]$ and a nonzero $c \in \mathcal{O}$ with $uf + vf' = c$. Choose $m$ with $\lvert t \rvert^m < \lvert c \rvert^2$ and $a \in \mathcal{O}$ with $\lvert f(a) \rvert \leq \lvert t \rvert^m$. Then $\lvert u(a)f(a) \rvert < \lvert c \rvert$, so $\lvert f'(a) \rvert \geq \lvert v(a)f'(a) \rvert = \lvert c \rvert$. Now $\lvert f(a) \rvert < \lvert c \rvert^2 \leq \lvert f'(a) \rvert^2$, and @prop:lhen-newton gives a root.
:::

::: solution exr:lhen-two-absolute-values
Suppose that $K$ is not separably closed. Then there is a monic irreducible separable $g(x) \in K[x]$ of degree $n \geq 2$. The field $K$ is infinite, since it has a nontrivial absolute value. Let $h(x) = (x - c_1) \cdots (x - c_n)$ with different $c_i \in K$. We apply weak approximation (@thm:labs-weak-approximation) to each coefficient. For each $\varepsilon > 0$ there is a monic $f(x) \in K[x]$ of degree $n$ with
$$ \lVert f - g \rVert_1 < \varepsilon , \qquad \lVert f - h \rVert_2 < \varepsilon . $$

*The second absolute value.* As in @exr:lhen-near-polynomials we replace $x$ by $x/b$ with a suitable $b \in K^\times$, and assume that $h, f$ have coefficients in $\mathcal{O}_2$. We have $h(c_1) = 0 \neq h'(c_1)$. If $\varepsilon$ is small, then $\lvert f'(c_1) \rvert_2 = \lvert h'(c_1) \rvert_2$ and $\lvert f(c_1) \rvert_2 < \lvert f'(c_1) \rvert_2^2$. By part 3 of @thm:lhen-henselian, $f(x)$ has a root $\eta \in K$.

*The first absolute value.* Again we may assume that $g, f$ have coefficients in $\mathcal{O}_1$. Since $f(x)$ is monic, $\eta \in \mathcal{O}_1$, and $\lvert g(\eta) \rvert_1 = \lvert (g - f)(\eta) \rvert_1 < \varepsilon$. As in @exr:lhen-no-compactness there is an equation $ug + vg' = c \neq 0$ with $u, v \in \mathcal{O}_1[x]$. For $\varepsilon \leq \lvert c \rvert_1^2$ it gives $\lvert g(\eta) \rvert_1 < \lvert g'(\eta) \rvert_1^2$. So $g(x)$ has a root in $K$, by part 3 of @thm:lhen-henselian. But $g(x)$ is irreducible of degree at least $2$, a contradiction.

The field $\mathbb{Q}_p$ is not separably closed, because $x^2 - p$ is irreducible. So up to equivalence the $p$-adic one is the only nontrivial nonarchimedean absolute value for which $\mathbb{Q}_p$ is complete. An archimedean one is impossible too. By @thm:labs-archimedean the field would be isomorphic to $\mathbb{R}$ or $\mathbb{C}$. The first has no square root of $1 - 4p$, and the second has a root of $x^2 - p$. Schmidt proved the theorem for complete fields [@schmidt1933].
:::

::: solution exr:lhen-compute-degree-twelve
Modulo $3$, $5$ and $7$ the reduction has a multiple factor. Modulo $11$ it has none, and it is a product of $5$ irreducible factors of degrees $1, 2, 2, 3, 4$:
$$ (x + 6)(x^2 + 4x + 8)(x^2 + x + 4)(x^3 - x + 3)(x^4 + x^2 + x + 2) . $$
Here $M = 30$, so all coefficients of factors over $\mathbb{Z}$ are less than $32^{12} = 2^{60}$. We need $11^n > 2^{61}$, and $n = 18$ is the first such $n$. We test the lifted factors one by one. The lifts of the last two are $x^3 - x + 3$ and $x^4 + x^2 + x + 2$ again, and both divide the polynomial. The first three lifts have coefficients with $18$ or more digits. For example, the first one is
$$ x - 681982148453077202 , $$
and its constant term does not divide $30$. So none of the three is a factor over $\mathbb{Z}$. If their product had a proper factor, then one of the three or the product of the two others would be a factor. In both cases one of the three would divide. So $5$ tests are enough, and the third factor is the quotient:
$$ (x^3 - x + 3)(x^4 + x^2 + x + 2)(x^5 + 2x^3 - x^2 + 5) . $$
:::

::: solution exr:lhen-lean-simple-root
The theorem `hensels_lemma` of Mathlib is @prop:lhen-newton for $\mathbb{Z}_p$. It speaks of `Polynomial.aeval`, which is `Polynomial.eval` here.

```lean
import Mathlib.NumberTheory.Padics.Hensel

open Polynomial

theorem simple_root_lifts (p : ℕ) [Fact p.Prime] (f : Polynomial ℤ_[p]) (a : ℤ_[p])
    (h0 : ‖f.eval a‖ < 1) (h1 : ‖f.derivative.eval a‖ = 1) :
    ∃ z : ℤ_[p], f.eval z = 0 ∧ ‖z - a‖ < 1 := by
  have h : ‖f.aeval a‖ < ‖f.derivative.aeval a‖ ^ 2 := by
    simpa [Polynomial.coe_aeval_eq_eval, h1] using h0
  obtain ⟨z, hz, hza, -⟩ := hensels_lemma h
  refine ⟨z, ?_, ?_⟩
  · simpa [Polynomial.coe_aeval_eq_eval] using hz
  · simpa [Polynomial.coe_aeval_eq_eval, h1] using hza
```
:::
