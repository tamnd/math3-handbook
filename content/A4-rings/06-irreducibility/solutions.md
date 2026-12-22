---
title: Solutions
---

## Check yourself

::: answer chk:irrt-small-degree
1. The candidates are $\pm 1$ and $\pm 3$, and $f(-1) = -1 - 2 + 3 = 0$. So $x^3 + 2x + 3 = (x + 1)(x^2 - x + 3)$ is reducible over $\mathbb{Q}$, and the same factorization holds over $\mathbb{F}_5$.
2. A monic quadratic is irreducible when it has no root. Over $\mathbb{F}_3$ these are $x^2 + 1$, $x^2 + x + 2$ and $x^2 + 2x + 2$.
3. A rational root would be an integer dividing 2, and $(\pm 1)^4 + 2$ and $(\pm 2)^4 + 2$ are not 0. The test of roots proves nothing for degree 4, since $x^4 + 2$ could be a product of two quadratics. It is not, since it is an Eisenstein polynomial at 2 (@sec:irrt-eisenstein).
4. Over $\mathbb{F}_2$: $x^3 + 1 = (x + 1)(x^2 + x + 1)$, and the quadratic has no root. Over $\mathbb{F}_3$: $x^3 + 1 = (x + 1)^3$, by the Frobenius map.
:::

::: answer chk:irrt-mod-p
1. Modulo 2: $\overline{f} = x + 1$. Modulo 3: $\overline{f} = x^2$. Modulo 5: $\overline{f} = x^3 + 4x^2 + 2x + 4$. The degree survives only modulo 5, since 2 and 3 divide 6.
2. Modulo 2 the polynomial becomes $x^3 + x^2 + 1$, which takes the value 1 at 0 and at 1. So it has no root and is irreducible over $\mathbb{F}_2$ (@thm:irrt-degree-three). The original polynomial is monic, so @thm:irrt-mod-p applies.
3. Yes. The first prime allows only a factor of degree 3, and the second prime allows only the degrees 1 and 5. No degree between 1 and 5 is in both sets.
4. The prime 2 divides the leading coefficient 2, so the reduction $x + 1$ has smaller degree, and the theorem does not apply.
:::

::: answer chk:irrt-eisenstein
1. $x^4 - 6x + 3$ at 3. $x^4 + 4x^2 + 8$ at no prime: only 2 divides all of 4 and 8, and $4 \mid 8$. $5x^3 + 7x + 14$ at 7. $x^3 + 9x + 18$ at no prime: only 3 divides 9 and 18, and $9 \mid 18$.
2. $f(x + a) = x^2 + (2a + 1)x + a^2 + a + 2$. For $a = 3$ this is $x^2 + 7x + 14$, an Eisenstein polynomial at 7.
3. It is an Eisenstein polynomial at 2, and also at 3.
4. $\Phi_3(x + 1) = (x + 1)^2 + (x + 1) + 1 = x^2 + 3x + 3$. The prime 3 divides 3 and 3, it does not divide 1, and $9 \nmid 3$.
:::

::: answer chk:irrt-finite-fields
1. $N_3(2) = (9 - 3)/2 = 3$ and $N_5(2) = (25 - 5)/2 = 10$. Over $\mathbb{F}_3$ the three are $x^2 + 1$, $x^2 + x + 2$ and $x^2 + 2x + 2$.
2. $64 = N_2(1) + 2N_2(2) + 3N_2(3) + 6N_2(6) = 2 + 2 + 6 + 6N_2(6)$, so $N_2(6) = 9$.
3. $x^4 - x = x(x^3 - 1) = x(x + 1)(x^2 + x + 1)$. These are the monic irreducibles of degree 1 and 2 over $\mathbb{F}_2$, each once.
4. The cubic $x^3 - x + 1$ takes the value 1 at 0, 1 and 2, so it is irreducible of degree 3. Its degree does not divide 2, so it is not a factor of $x^9 - x$ (@prop:irrt-frobenius-product).
:::

::: answer chk:irrt-x4-plus-1
1. Modulo 11, the squares are $1, 3, 4, 5, 9$. So $-1 \equiv 10$ and $2$ are nonsquares, and $-2 \equiv 9 = 3^2$. With $c = 3$: $x^4 + 1 \equiv (x^2 + 3x - 1)(x^2 - 3x - 1)$.
2. The roots are the elements of order 8 in $\mathbb{F}_{41}^\times$: $3, 14, 27, 38$. For example $3^4 = 81 \equiv -1$.
3. Only modulo 2. Division gives $x^4 + 1 = (x^2 + 1)(x^2 - 1) + 2$, so $x^2 + 1$ divides $x^4 + 1$ modulo $p$ only when $p \mid 2$. Modulo 2 both are powers of $x + 1$.
4. $x^4 + 64 = (x^2 + 8)^2 - 16x^2 = (x^2 + 4x + 8)(x^2 - 4x + 8)$. The same step gives $x^4 + 1 = (x^2 + 1)^2 - 2x^2$, and $2x^2$ is not the square of a polynomial over $\mathbb{Q}$.
:::

::: answer chk:irrt-factoring
1. $f = (x + 1)^3$ and $Df = 3x^2 + 2x + 1 = x^2 + 1 = (x + 1)^2$. So $\gcd(f, Df) = (x + 1)^2$, and the repeated factor is $x + 1$.
2. The gcd is $x^4 + 1$ itself, since $x^4 + 1$ divides $x^9 - x$ (it is $(x^2 + x + 2)(x^2 + 2x + 2)$). So all its factors have degree 1 or 2. It has no root modulo 3, so there are two factors of degree 2.
3. $B = 1 + 5/2 = 7/2$, so $\lvert b_0 \rvert \leq 7/2$, that is, $\lvert b_0 \rvert \leq 3$. Indeed $x - 1$ is a factor.
4. The coefficients of a factor lie between $-\text{bound}$ and $\text{bound}$. These are $2 \cdot \text{bound} + 1$ integers, and they have distinct residues modulo $p^k$ only when $p^k$ is larger than twice the bound.
:::

## Exercises

::: solution exr:irrt-cubic
1. A rational root is an integer dividing 7: $\pm 1$ or $\pm 7$. The values are $f(1) = 6$, $f(-1) = 8$, $f(7) = 336$ and $f(-7) = -322$. So $f$ has no rational root, and it is irreducible by @thm:irrt-degree-three.
2. Modulo 5, $f \equiv x^3 + 3x + 2$, with the values $2, 1, 1, 3, 3$ at $0, 1, 2, 3, 4$. There is no root, so the reduction is irreducible, and @thm:irrt-mod-p applies.
3. Modulo 2, $f \equiv x^3 + 1$ has the root 1. Modulo 3, $f \equiv x^3 + x + 1$ has the root 1. A cubic with a root modulo $p$ is reducible modulo $p$, so the theorem gives nothing.
:::

::: solution exr:irrt-eisenstein-check
The prime 5 divides the lower coefficients $0, 0, 0, 15, 10$, it does not divide $3$, and $25 \nmid 10$. At 2 the coefficient 15 is odd, and at 3 the prime divides the leading coefficient and not 10. The content is $\gcd(3, 15, 10) = 1$, so the polynomial is primitive, and it is irreducible in $\mathbb{Z}[x]$ by @thm:irrt-eisenstein.
:::

::: solution exr:irrt-f2-quartic
1. $f(0) = f(1) = 1$, so there is no root. The only irreducible quadratic is $q = x^2 + x + 1$, and $x^4 + x + 1 = (x^2 + x)q + 1$. So $q \nmid f$, and $f$ is irreducible.
2. $x^4 + x^2 + 1 = (x^2 + x + 1)^2$, since the square of $x^2 + x + 1$ is $x^4 + x^2 + 1$ by the Frobenius map.
3. $x^4 + x^3 + x + 1 = x^3(x + 1) + (x + 1) = (x + 1)(x^3 + 1) = (x + 1)^2 (x^2 + x + 1)$.
:::

::: solution exr:irrt-x4-plus-1-q
A rational root would be $\pm 1$, and $(\pm 1)^4 + 1 = 2$. A factorization over $\mathbb{Q}$ into two quadratics gives one over $\mathbb{Z}$ by @prop:pring-irreducible-over-fraction-field, and we may take both factors monic, after a change of sign. Comparing coefficients in $(x^2 + ax + b)(x^2 + cx + d)$ gives $a + c = 0$, $b + d + ac = 0$, $ad + bc = 0$ and $bd = 1$. So $c = -a$ and $a(d - b) = 0$. If $a = 0$, then $b + d = 0$ and $bd = 1$, so $b^2 = -1$, which is impossible. If $a \neq 0$, then $b = d = \pm 1$ and $a^2 = b + d = \pm 2$, which is impossible too.
:::

::: solution exr:irrt-artin-schreier-root
For $c \in \mathbb{F}_p$ we have $c^p = c$ (@cor:idom-fermat), so $c^p - c - a = -a \neq 0$. For $p = 2$ and $a = 1$ the polynomial is $x^2 - x - 1 = x^2 + x + 1$. For $p = 3$ and $a = 1$ it is $x^3 - x - 1$. Both have degree at most 3 and no root, so they are irreducible by @thm:irrt-degree-three.
:::

::: solution exr:irrt-cubics-f3
A cubic $x^3 + ax^2 + bx + c$ needs $c \neq 0$, and no root at 1 or 2. The search gives the eight cubics
$$ \begin{gathered} x^3 + 2x + 1, \; x^3 + 2x + 2, \; x^3 + x^2 + 2, \; x^3 + x^2 + x + 2, \\ x^3 + x^2 + 2x + 1, \; x^3 + 2x^2 + 1, \; x^3 + 2x^2 + x + 1, \; x^3 + 2x^2 + 2x + 2 . \end{gathered} $$
The formula gives $N_3(3) = (27 - 3)/3 = 8$. By @prop:irrt-frobenius-product, $x^{27} - x$ is the product of the three linear polynomials, whose product is $x^3 - x$, and the eight cubics. The degrees agree: $3 + 8 \cdot 3 = 27$.
:::

::: solution exr:irrt-quintic
1. A rational root is an integer dividing 12. The values at $\pm 1, \pm 2, \pm 3, \pm 4, \pm 6, \pm 12$ are all nonzero; for example $f(1) = 8$, $f(-1) = 16$, $f(2) = 34$ and $f(-2) = -10$, and for $\lvert x \rvert \geq 3$ the term $x^5$ is larger than $\lvert 5x - 12 \rvert$.
2. A prime $p$ would divide 5 and 12, and no prime divides both.
3. Modulo 3, $f \equiv x^5 + x = x(x^4 + 1) = x(x^2 + x + 2)(x^2 + 2x + 2)$. The degrees $1, 2, 2$ allow a factor of every degree from 1 to 4.
4. `FactorDegrees(f, 7)` returns `[5]`, so $\overline{f}$ is irreducible over $\mathbb{F}_7$, and $f$ is irreducible over $\mathbb{Q}$ by @thm:irrt-mod-p. The tests of the package check this, together with the degrees modulo the other primes below 50.
:::

::: solution exr:irrt-phi9
1. Put $u = (x + 1)^3 = x^3 + 3x^2 + 3x + 1$. Then $\Phi_9(x + 1) = u^2 + u + 1 = x^6 + 6x^5 + 15x^4 + 21x^3 + 18x^2 + 9x + 3$. The prime 3 divides all coefficients except the first, and $9 \nmid 3$.
2. The primitive $p^k$th roots of unity are the roots of $x^{p^k} - 1$ that are not roots of $x^{p^{k-1}} - 1$. So $\Phi_{p^k} = (x^{p^k} - 1)/(x^{p^{k-1}} - 1)$, and with $y = x^{p^{k-1}}$ this is $(y^p - 1)/(y - 1) = \Phi_p(y)$. Modulo $p$, the Frobenius map gives $\Phi_p(x^{p^{k-1}}) \equiv \Phi_p(x)^{p^{k-1}} \equiv (x - 1)^{(p-1)p^{k-1}}$, since $\Phi_p(x) \equiv (x - 1)^{p - 1}$. So $\Phi_{p^k}(x + 1) \equiv x^{\varphi(p^k)}$.
3. $\Phi_{p^k}(1) = \Phi_p(1) = p$. So $\Phi_{p^k}(x + 1)$ is monic, its other coefficients are divisible by $p$ by part 2, and its constant term is $p$. It is an Eisenstein polynomial at $p$, and @prop:irrt-shift finishes the proof.
:::

::: solution exr:irrt-non-monic-mod-p
1. Modulo 2 the polynomial becomes $x^3 + x + 1$, which has no root, and 2 does not divide 5. The content is 1. So @thm:irrt-mod-p applies.
2. $3x^2 + 7x + 2 = (3x + 1)(x + 2)$. Modulo 3 it becomes $x + 2$, which is irreducible. But 3 divides the leading coefficient, and the factor $3x + 1$ became the unit 1.
3. Let $f = gh$ with $\deg g, \deg h \geq 1$. Then $\overline{f} = \overline{g} \, \overline{h}$, and the degrees fall by 1 in total. Since $\overline{f}$ is irreducible, one factor, say $\overline{g}$, is a nonzero constant. So $\deg g$ fell to 0, by at most 1, and $\deg g = 1$.
:::

::: solution exr:irrt-degree-patterns
1. Modulo 2 a factor has degree 3 or 4, and modulo 3 it has degree 1 or 6. No degree is in both sets.
2. The sums of parts of $1, 2, 4$ are $1, 2, 3, 4, 5, 6$, so the prime 5 excludes nothing. With the prime 2, a factor of degree 3 or 4 remains possible, that is, a factorization into a cubic and a quartic.
3. For example, the degrees $1, 3$ modulo one prime and $2, 2$ modulo another. The first allows the degrees 1 and 3, the second allows only 2.
:::

::: solution exr:irrt-eisenstein-domain
1. Let $f$ be primitive with $\pi \mid a_i$ for $i < n$, $\pi \nmid a_n$ and $\pi^2 \nmid a_0$. Then $f$ is irreducible in $R[x]$ and in $K[x]$. The proof of @thm:irrt-eisenstein works with $D = R/(\pi)$, a domain since $\pi$ is prime. If $f = gh$ with degrees $m, k \geq 1$, then $\overline{g} \, \overline{h} = \overline{a_n} x^n$ in $D[x]$. Let $D \subseteq L$ be its field of fractions. In $L[x]$ unique factorization gives $\overline{g} = u x^m$ and $\overline{h} = v x^k$. So $\pi$ divides $g(0)$ and $h(0)$, and $\pi^2 \mid a_0$, a contradiction. Over $K$ use @prop:pring-irreducible-over-fraction-field.
2. In $(F[y])[x]$ the polynomial $x^n - y$ is monic, and the prime element $y$ of $F[y]$ divides the constant term $-y$ once. So it is an Eisenstein polynomial at $y$.
3. In $(\mathbb{Q}[y])[x]$, $x^2 + y^2 - 1 = x^2 + (y - 1)(y + 1)$. The element $y - 1$ is prime, it divides the coefficients $0$ and $(y - 1)(y + 1)$, and $(y - 1)^2$ does not divide $(y - 1)(y + 1)$, since $y + 1$ is not divisible by $y - 1$.
:::

::: solution exr:irrt-count-formula
1. Apply Möbius inversion to $g(n) = p^n$ and $h(d) = d N_p(d)$, which satisfy $g(n) = \sum_{d \mid n} h(d)$ by @thm:irrt-count.
2. $N_2(12) = (2^{12} - 2^6 - 2^4 + 2^2)/12 = (4096 - 64 - 16 + 4)/12 = 335$. $N_3(6) = (3^6 - 3^3 - 3^2 + 3)/6 = 696/6 = 116$.
3. The sum is $n N_p(n)$. For a prime $n = \ell$ it is $p^\ell - p$, and divisibility by $\ell$ is Fermat's little theorem.
:::

::: solution exr:irrt-biquadratic
1. A rational root is $\pm 1$, and $f(\pm 1) = -8$. Suppose $f = (x^2 + ax + b)(x^2 + cx + d)$ over $\mathbb{Z}$. Then $c = -a$, $a(d - b) = 0$, $bd = 1$ and $b + d - a^2 = -10$. If $a = 0$, then $b + d = -10$ with $bd = 1$, impossible. If $a \neq 0$, then $b = d = \pm 1$ and $a^2 = 10 \pm 2$, which is 8 or 12, not a square.
2. Expand: each expression equals $x^4 - 10x^2 + 1$.
3. Modulo 2, $f \equiv (x + 1)^4$. Modulo 3, $f \equiv (x^2 + 1)^2$. For $p \geq 5$, by @lem:irrt-squares one of $2$, $3$ and $6$ is a square. If $2 = b^2$, then $8 = (2b)^2$ and $f = (x^2 - 2bx - 1)(x^2 + 2bx - 1)$. If $3 = c^2$, then $12 = (2c)^2$ and $f = (x^2 - 2cx + 1)(x^2 + 2cx + 1)$. If $6 = d^2$, then $24 = (2d)^2$ and $f = (x^2 - 5 - 2d)(x^2 - 5 + 2d)$. The tests of the package confirm that $f$ has no irreducible reduction modulo the primes below 100.
:::

::: solution exr:irrt-artin-schreier
1. $(\alpha + c)^p - (\alpha + c) - a = \alpha^p + c - \alpha - c - a = 0$, by the Frobenius map and $c^p = c$. The $p$ roots $\alpha + c$ are distinct, so $f$ is the product of the $x - \alpha - c$ (@thm:pring-roots).
2. In $K[x]$, $g$ is a product of $k$ of the factors, $g = \prod_{c \in S} (x - \alpha - c)$ with $\lvert S \rvert = k$, by unique factorization. The coefficient of $x^{k-1}$ is $-(k\alpha + \sum_{c \in S} c)$, and it lies in $\mathbb{F}_p$. Since $1 \leq k < p$, the element $k$ is invertible in $\mathbb{F}_p$, so $\alpha \in \mathbb{F}_p$.
3. Then $\alpha$ is a root of $f$ in $\mathbb{F}_p$, which @exr:irrt-artin-schreier-root excludes. So $f$ is irreducible. For $p = 5$ and $a = 1$ this is $x^5 - x - 1$ modulo 5.
:::

::: solution exr:irrt-schonemann
1. $f(x + a) = x^n + pF(x + a)$. The polynomial $F(x + a)$ has degree less than $n$, so the leading coefficient is 1, every other coefficient is divisible by $p$, and the constant term is $pF(a)$, which $p^2$ does not divide. Conversely, a monic Eisenstein polynomial is $x^n + pF$ with $F = (f - x^n)/p$, and $p \nmid F(0) = a_0/p$.
2. Suppose $f = gh$ with monic $g$ and $h$ of positive degree. Modulo $p$, $\overline{g} \, \overline{h} = \overline{\varphi}^n$, so by unique factorization $\overline{g} = \overline{\varphi}^s$ and $\overline{h} = \overline{\varphi}^t$ with $s + t = n$ and $s, t \geq 1$. So $g = \varphi^s + pG$ and $h = \varphi^t + pH$ for some $G, H \in \mathbb{Z}[x]$. Then
$$ f = \varphi^n + p(G\varphi^t + H\varphi^s) + p^2 GH , $$
so $F = G\varphi^t + H\varphi^s + pGH$. Modulo $p$, $\overline{F} = \overline{G} \, \overline{\varphi}^t + \overline{H} \, \overline{\varphi}^s$ is divisible by $\overline{\varphi}$. This is a contradiction.
3. $x^2 + 1$ has no root modulo 3, so it is irreducible there, and $F = x$ is not divisible by $x^2 + 1$ modulo 3. So $(x^2 + 1)^2 + 3x = x^4 + 2x^2 + 3x + 1$ is irreducible over $\mathbb{Q}$. No shift makes it an Eisenstein polynomial at 3, since modulo 3 it is not the power of a linear polynomial.
:::

::: solution exr:irrt-lemniscate
1. The norm of $2 + i$ is the prime 5, so $2 + i$ is a Gaussian prime. The polynomial $x^n - (2 + i)$ is monic, $2 + i$ divides all lower coefficients, and $(2 + i)^2$ does not divide $2 + i$. By @exr:irrt-eisenstein-domain it is irreducible over the field of fractions $\mathbb{Q}(i)$.
2. $x^4 + 1 = (x^2 - i)(x^2 + i)$. Over $\mathbb{Z}[i]$ we have $2 = -i(1 + i)^2$, so $(1 + i)^2$ divides the constant term 2, and the third condition fails at $1 + i$. This is consistent with the factorization.
3. The integer 3 is a Gaussian prime, since $3 \equiv 3 \pmod 4$. It divides the constant term $-3$ once, and $9 \nmid 3$ in $\mathbb{Z}[i]$, since $3/9$ is not a Gaussian integer. So $x^2 - 3$ is irreducible over $\mathbb{Q}(i)$.
:::

::: solution exr:irrt-count-compute
1. The two functions agree for every case. The values for $p = 2$ continue $N_2(13) = 630$, $N_2(14) = 1161$, $N_2(15) = 2182$ and $N_2(16) = 4080$. For $p = 3$ the values are $3, 3, 8, 18, 48, 116, 312, 810, 2184$.
2. The ratio $n N_p(n)/p^n$ tends to 1, and for $p = 2$, $n = 16$ it is $4080 \cdot 16/65536 \approx 0.996$. It lies between $1 - p^{\lfloor n/2 \rfloor + 1 - n}$ and $1$, as @cor:irrt-exists says.
3. The function tests all $p^n$ monic polynomials of degree $n$. A reducible polynomial usually has a small factor and stops early. Each of the about $p^n/n$ irreducible ones is divided by all monic polynomials of degree at most $n/2$, which are about $2p^{n/2}$ for $p = 2$. So the time grows roughly like $p^{3n/2}/n$. From $n = 16$ to $n = 24$ for $p = 2$, the time grows by a factor of a few thousand, and the list of $2^{24}$ polynomials also needs much memory.
:::
