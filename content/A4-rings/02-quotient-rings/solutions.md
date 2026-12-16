---
title: Solutions
---

## Check yourself

::: answer chk:rquo-quotients
1. $100 = 14 \cdot 7 + 2$ and $45 = 6 \cdot 7 + 3$, so the product is $\bar 2 \cdot \bar 3 = \bar 6$.
2. With $\alpha^2 = -1$ and $\alpha^3 = -\alpha$, the class is $-\alpha - 2 + 3 = 1 - \alpha$.
3. $(2 + i)^2 = 3 + 4i$, and its representative is $0 + 1 \cdot i = i$.
4. The classes $0 + 2\mathbb{Z}$ and $2 + 2\mathbb{Z}$ are equal. With $b = \tfrac12$, the rule gives $0 + 2\mathbb{Z}$ for the first and $1 + 2\mathbb{Z}$ for the second, and $1 \notin 2\mathbb{Z}$.
:::

::: answer chk:rquo-first
1. Evaluation at $0$ maps $\mathbb{Q}[x]$ onto $\mathbb{Q}$, and its kernel is $(x)$. So $\mathbb{Q}[x]/(x) \cong \mathbb{Q}$.
2. Yes, since $2^2 = 4 \equiv -1 \pmod 5$, so the proof of @ex:rquo-gaussian-z5 works with $2$ in place of $3$. The kernel is $(2 - i)$, since $a + bi = -b(2 - i) + (a + 2b)$ and $5 = (2 - i)(2 + i)$.
3. $x^2 - x = x(x - 1)$ vanishes at $0$ and at $1$.
:::

::: answer chk:rquo-correspondence
1. One ideal $(\bar d)$ for each $d$ that divides 18: $d = 1, 2, 3, 6, 9, 18$, with $18, 9, 6, 3, 2, 1$ elements.
2. $(\bar 6) = (\bar 2)$ in $\mathbb{Z}/20$, since $\gcd(6, 20) = 2$. It matches $2\mathbb{Z}$.
3. $(\mathbb{Z}/30)/(\bar 6) \cong \mathbb{Z}/6$.
4. An integer $n = 3(c + di)$ needs $d = 0$, so $S \cap I = 3\mathbb{Z}$. And $S + I = \{a + 3di\}$ is the set of $a + bi$ with $3 \mid b$.
:::

::: answer chk:rquo-prime-maximal
1. $(4)$ is neither, since $2 \cdot 2 \in (4)$. $(7)$ is prime and maximal. $(0)$ is prime but not maximal.
2. $\mathbb{Q}[x]/(x) \cong \mathbb{Q}$ is a field, so $(x)$ is maximal in $\mathbb{Q}[x]$. In $\mathbb{Z}[x]$ the quotient is $\mathbb{Z}$, so $(x)$ is not maximal there.
3. By @exr:rquo-primes-zn, they are $(\bar 2)$ and $(\bar 3)$.
4. Yes. The map $f \mapsto \overline{f(0)}$ onto $\mathbb{F}_3$ has kernel $(3, x)$, as in @ex:rquo-zx-chain.
:::

::: answer chk:rquo-zorn
1. $(2)$, $(3)$ and $(5)$, one for each prime factor of $60$. There are three.
2. In the proof that $a - b \in U$: two elements of $U$ must lie in one ideal of $\mathcal{C}$.
3. No. It lies in $M_0$, and the function $f(t) = t$ is in $M_0$ but not in the ideal, since $f(1) = 1$. So $M_0$ is a maximal ideal that contains it, and so is $M_1$.
:::

::: answer chk:rquo-adjoin
1. The squares in $\mathbb{F}_7$ are $0, 1, 2, 4$, so $x^2 + 1$ has no root and is irreducible. As in @ex:rquo-two-steps, $\mathbb{Z}[i]/(7) \cong \mathbb{F}_7[x]/(x^2 + 1)$ is a field.
2. $\alpha + 1 = \alpha^3$ and $\alpha^2 + \alpha = \alpha^4$, so the product is $\alpha^7 = 1$.
3. $(3 + \sqrt 2)(3 - \sqrt 2) = 7$, so the inverse is $(3 - \sqrt 2)/7$.
4. The polynomial takes the value 1 at $0$, $1$ and $2$, so it is irreducible, and the field has $3^3 = 27$ elements.
:::

::: answer chk:rquo-linear
1. $T^2(x, y) = T(y, 2x) = (2x, 2y)$, so $T^2 = 2I$. As $T$ is not a multiple of $I$, $m_T = x^2 - 2$. It is irreducible over $\mathbb{Q}$, so $\mathbb{Q}[T] \cong \mathbb{Q}(\sqrt 2)$ is a field.
2. No. $m_T = x(x - 1)$ is not irreducible, and $T(T - I) = 0$ with $T \neq 0$ and $T \neq I$.
:::

## Exercises

::: solution exr:rquo-tables-z2x
1. Reduce the coefficients modulo 2 and drop the multiples of $x^2$: each class contains some $a + bx$ with $a, b \in \{0, 1\}$. The elements of $(2, x^2)$ have even coefficients of $1$ and $x$, so these four classes differ.
2. The sum is addition of $a$ and $b$ modulo 2, so each element is its own negative. For the product, $\alpha^2 = 0$, $\alpha(1 + \alpha) = \alpha$ and $(1 + \alpha)^2 = 1 + 2\alpha + \alpha^2 = 1$. The element $1$ is the identity, and $0$ times anything is $0$.
3. The units are $1$ and $1 + \alpha$. The only zero divisor is $\alpha$, since $\alpha \cdot \alpha = 0$. The nilpotent elements are $0$ and $\alpha$.
4. Neither. In $R$, $1 + 1 = 0$, but not in $\mathbb{Z}/4$. And $R$ has a nonzero nilpotent element, but a field has none.
:::

::: solution exr:rquo-x2-plus-1
- $\mathbb{R}[x]$: maximal, since the quotient is $\mathbb{C}$ (@ex:rquo-complex).
- $\mathbb{C}[x]$: not maximal. $x^2 + 1 = (x - i)(x + i)$, and $(\alpha - i)(\alpha + i) = 0$.
- $\mathbb{F}_2[x]$: not maximal. $x^2 + 1 = (x + 1)^2$, and $\alpha + 1$ is a zero divisor (@ex:rquo-f2-not-field).
- $\mathbb{F}_3[x]$: maximal (@ex:rquo-f9).
- $\mathbb{F}_5[x]$: not maximal. $x^2 + 1 = (x - 2)(x + 2)$, and $(\alpha - 2)(\alpha + 2) = 0$.
:::

::: solution exr:rquo-order-zi-3
The ideal $(n)$ is the set of $n(c + di) = nc + ndi$. So $a + bi$ and $a' + b'i$ lie in one class exactly when $n$ divides both $a - a'$ and $b - b'$. Replace $a$ and $b$ by their remainders on division by $n$: this gives one representative with $0 \leq a, b \leq n - 1$, and two such representatives in one class are equal. There are $n \cdot n$ of them. For $n = 3$ they are the nine points of the shaded tile.
:::

::: solution exr:rquo-zx-mod-x
1. Evaluation at $a$ maps $\mathbb{Z}[x]$ onto $\mathbb{Z}$. Since $x - a$ is monic, division works over $\mathbb{Z}$: $f = q \cdot (x - a) + f(a)$. So $f(a) = 0$ exactly when $f \in (x - a)$, and the first isomorphism theorem gives $\mathbb{Z}[x]/(x - a) \cong \mathbb{Z}$.
2. The class $\alpha$ of $x$ is not zero, but $\alpha^2 = 0$. The classes are $a + b\alpha$ with $a, b \in \mathbb{Z}$, and $(a + b\alpha)^k = a^k + k a^{k-1} b \alpha$. So $a + b\alpha$ is nilpotent exactly when $a = 0$. The nilpotent elements are the $b\alpha$.
3. No. $x^2 - x = x(x - 1)$, so $\alpha(\alpha - 1) = 0$, and neither factor is zero, since $x^2 - x$ does not divide a nonzero polynomial of degree 1.
:::

::: solution exr:rquo-primes-zn
By @thm:rquo-correspondence the ideals of $\mathbb{Z}/n$ are the $(\bar d)$ with $d \mid n$, $d \geq 1$. By @prop:rquo-third-isomorphism, $(\mathbb{Z}/n)/(\bar d) \cong \mathbb{Z}/d$. By @thm:rquo-prime-maximal, $(\bar d)$ is prime exactly when $\mathbb{Z}/d$ is a domain, and maximal exactly when $\mathbb{Z}/d$ is a field. By @cor:rquo-zn-field both happen exactly when $d$ is prime. For $n = 60$ the prime ideals are $(\bar 2)$, $(\bar 3)$ and $(\bar 5)$.
:::

::: solution exr:rquo-zi-mod-1-plus-i
In $\mathbb{F}_2$ we have $1^2 = 1 = -1$, so $\bar 1$ plays the part of $i$. Sums are clear. For products, $\varphi$ of $(a + bi)(c + di)$ is $\overline{ac - bd + ad + bc}$, and $(a + b)(c + d) = ac + ad + bc + bd$. The two differ by $2bd$, which is even. The map is onto, since $\varphi(1) = \bar 1$.

The kernel contains $1 + i$. Conversely, let $a + b$ be even. Then $a - b$ is even too, say $2k$, and
$$ a + bi = b(1 + i) + (a - b) = b(1 + i) + (1 + i)(1 - i)k . $$
So the kernel is $(1 + i)$ and $\mathbb{Z}[i]/(1 + i) \cong \mathbb{F}_2$. As $\mathbb{F}_2$ is a field, $(1 + i)$ is maximal.
:::

::: solution exr:rquo-build-f8
1. The polynomial $x^3 + x^2 + 1$ takes the value 1 at $0$ and at $1$, and it has degree 3, so it is irreducible. By @thm:rquo-adjoin-root, $K$ is a field with $2^3 = 8$ elements.
2. With $\beta^3 = \beta^2 + 1$: $\beta^0 = 1$, $\beta$, $\beta^2$, $\beta^3 = \beta^2 + 1$, $\beta^4 = \beta^2 + \beta + 1$, $\beta^5 = \beta + 1$, $\beta^6 = \beta^2 + \beta$, and $\beta^7 = \beta^3 + \beta^2 = 1$. The seven powers are distinct, so $\beta$ has order 7.
3. $\gamma = \alpha^2 + 1 = \alpha^6$. Then $\gamma^2 = \alpha^{12} = \alpha^5$ and $\gamma^3 = \alpha^{18} = \alpha^4$. So $\gamma^3 + \gamma^2 + 1 = (\alpha^2 + \alpha) + (\alpha^2 + \alpha + 1) + 1 = 0$. So evaluation at $\gamma$ kills $x^3 + x^2 + 1$, and by @prop:rquo-universal it gives a homomorphism from $K$ with $\beta \mapsto \gamma$. It is one to one since $K$ is a field, and onto since both fields have eight elements.
:::

::: solution exr:rquo-third-proof
The quotient map $\pi : R \to R/I$ is onto, so $J/I = \pi(J)$ is an ideal by @prop:rquo-image-preimage. The quotient map $R \to R/J$ kills $I$, since $I \subseteq J$. By @prop:rquo-universal it gives a homomorphism $\psi : R/I \to R/J$ with $\psi(a + I) = a + J$. It is onto. Its kernel is the set of $a + I$ with $a \in J$, which is $J/I$. By @thm:rquo-first-isomorphism, $(R/I)/(J/I) \cong R/J$, with $(a + I) + J/I \mapsto a + J$.
:::

::: solution exr:rquo-preimage-prime
1. Let $P$ be prime in $S$ and $Q = \varphi^{-1}(P)$. It is an ideal by @prop:rquo-image-preimage. It is not $R$, since $\varphi(1) = 1 \notin P$. If $ab \in Q$, then $\varphi(a)\varphi(b) \in P$, so $\varphi(a) \in P$ or $\varphi(b) \in P$, that is, $a \in Q$ or $b \in Q$.
2. The map $R \to S \to S/M$ is onto, with kernel $\varphi^{-1}(M)$. So $R/\varphi^{-1}(M) \cong S/M$, which is a field, and $\varphi^{-1}(M)$ is maximal by @thm:rquo-prime-maximal.
3. Evaluation at $i$ is a homomorphism $\mathbb{Z}[x] \to \mathbb{Z}[i]$. The ideal $(2 + i)$ is prime, since $\mathbb{Z}[i]/(2 + i) \cong \mathbb{Z}/5$ is a domain. The set in question is its preimage.
:::

::: solution exr:rquo-prime-maximal-proof
1. $M + (a)$ is an ideal that contains $M$ and $a \notin M$, so it is not $M$, and it is $R$ since $M$ is maximal. So $1 = m + ra$, and $\bar r \bar a = \bar 1$ in $R/M$. Also $\bar 1 \neq \bar 0$, since $M \neq R$. So every nonzero class has an inverse, and $R/M$ is a field.
2. Since $R/M$ is a field, $\bar 1 \neq \bar 0$, so $M \neq R$. The class $\bar a$ is not zero, so there is $b$ with $\bar a \bar b = \bar 1$, that is, $ab - 1 \in M \subseteq J$. As $ab \in J$, we get $1 \in J$ and $J = R$. So $M$ is maximal.
:::

::: solution exr:rquo-finite-prime-maximal
1. If $P$ is prime in a finite commutative ring $R$, then $R/P$ is a finite domain. By @exr:rng-finite-domain it is a field, so $P$ is maximal.
2. $P = \{0\} \times \mathbb{Z}$ is the kernel of $(a, b) \mapsto a$, which maps $\mathbb{Z} \times \mathbb{Z}$ onto $\mathbb{Z}$. The quotient $\mathbb{Z}$ is a domain but not a field, so $P$ is prime but not maximal.
:::

::: solution exr:rquo-sum-quotient
1. $I + J$ is an ideal that contains $I$. The image of $J$ is the set of $b + I$ with $b \in J$. Since $a + b + I = b + I$ for $a \in I$, it is also the set of classes of the elements of $I + J$, which is $(I + J)/I$. Now apply @prop:rquo-third-isomorphism to $I \subseteq I + J$.
2. Take $I = (m)$ and $J = (n)$ in $\mathbb{Z}$. By Bézout, $(m) + (n) = (\gcd(m, n))$, and part 1 gives the claim.
3. Killing $x^2 + 1$ first gives $\mathbb{Z}[i]/(i - 2) = \mathbb{Z}[i]/(2 - i)$. Killing $x - 2$ first gives $\mathbb{Z}$ by @exr:rquo-zx-mod-x, and $x^2 + 1$ goes to $5$, so the result is $\mathbb{Z}/5$. So $\mathbb{Z}[i]/(2 - i) \cong \mathbb{Z}/5$. Complex conjugation maps $(2 + i)$ onto $(2 - i)$, which matches @ex:rquo-gaussian-z5.
:::

::: solution exr:rquo-2x-not-principal
Suppose that $(2, x) = (g)$. Then $2 = gh$ for some $h$. Degrees add in $\mathbb{Z}[x]$, so $g$ is a constant, and it divides 2: $g \in \{\pm 1, \pm 2\}$. If $g = \pm 1$, then $(2, x) = \mathbb{Z}[x]$, but $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$ is not the zero ring (@ex:rquo-zx-chain). If $g = \pm 2$, then $x = 2k$ for some $k \in \mathbb{Z}[x]$, but the coefficient of $x$ on the right is even. So $(2, x)$ is not principal.
:::

::: solution exr:rquo-kronecker
1. Reduction of the coefficients modulo $p$ maps $\mathbb{Z}[x]$ onto $\mathbb{F}_p[x]$ with kernel $(p)$, and it maps $(p, f)$ onto $(\bar f)$. By @exr:rquo-sum-quotient, $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar f)$. This is a field with $p^n$ elements, by @thm:rquo-adjoin-root, so $(p, f)$ is maximal.
2. Repeat @ex:rquo-two-steps with $p$ in place of 3.
3. For $p = 2$, $x^2 + 1 = (x + 1)^2$. Let $p \equiv 1 \pmod 4$ and $m = (p - 1)/2$, which is even. Pair $k$ with $p - k \equiv -k$ in $(p - 1)!$:
$$ -1 \equiv (p - 1)! \equiv \prod_{k = 1}^{m} k(-k) = (-1)^m (m!)^2 = (m!)^2 \pmod p . $$
So $m!$ is a root of $x^2 + 1$, which is not irreducible. Let $p \equiv 3 \pmod 4$, and suppose $a^2 = -1$ in $\mathbb{F}_p$. Then $a^4 = 1$ and $a^2 \neq 1$, so $a$ has order 4 in $\mathbb{F}_p^{\times}$. By Lagrange, 4 divides $p - 1$, but $p - 1 \equiv 2 \pmod 4$. So there is no root, and a polynomial of degree 2 with no root is irreducible.
4. $(p)$ is maximal exactly when $\mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1)$ is a field, exactly when $x^2 + 1$ is irreducible over $\mathbb{F}_p$, exactly when $p \equiv 3 \pmod 4$.
:::

::: solution exr:rquo-primes-zx
1. $P \cap \mathbb{Z}$ is the preimage of $P$ under the inclusion $\mathbb{Z} \to \mathbb{Z}[x]$, so it is prime by @exr:rquo-preimage-prime.
2. Let $J \neq (0)$ be an ideal and $g \in J$ nonzero of least degree. For $f \in J$, divide: $f = qg + r$ with $\deg r < \deg g$ or $r = 0$. Then $r = f - qg \in J$, so $r = 0$ by the choice of $g$. So $J = (g)$.
3. $P$ contains $(p)$, so by @thm:rquo-correspondence it matches a prime ideal of $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$. By part 2 that ideal is $(\bar g)$ for some $\bar g$, which we take monic or zero. If $\bar g = 0$, then $P = (p)$. Otherwise $\mathbb{F}_p[x]/(\bar g)$ is a domain, so $\bar g$ is irreducible by @prop:rquo-irreducible-maximal. Lift $\bar g$ to a monic $f$ in $\mathbb{Z}[x]$. Then $P$ is the preimage of $(\bar g)$, which is $(p, f)$. The ideals $(p, f)$ are maximal by @exr:rquo-kronecker. The ideal $(p)$ is not, since $\mathbb{F}_p[x]$ is not a field.
4. Let $a$ be the leading coefficient of $f$, and let $p$ be a prime that does not divide $a$. Then $\bar f$ has degree at least 1 in $\mathbb{F}_p[x]$, so it is not a unit, and $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar f)$ is not the zero ring. So $(p, f)$ is proper. It contains $P = (f)$, and it is larger, since $p \notin P$ because $P \cap \mathbb{Z} = (0)$. So $P$ is not maximal.
:::

::: solution exr:rquo-compute-tables
With `fpoly`, `NewQuotient(f)` builds the ring, `Tables` gives the two tables, and `IsField` tests whether every nonzero element has an inverse.

1. The quotient by $x^2 + 1$ is a field for $p = 3, 7, 11$ and not for $p = 2, 5, 13$. These are the primes with $p \equiv 3 \pmod 4$, as @exr:rquo-kronecker proves.
2. Only $x^3 + x + 1$ and $x^3 + x^2 + 1$ give fields. The other six have $0$ or $1$ as a root.
:::
