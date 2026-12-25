---
title: Solutions
---

## Check yourself

::: answer chk:lunr-opening
1. $-1 \equiv 7 \pmod 8$, so $\sqrt{-1}$ lies in the field with $d = 7$. $-2 = 2 \cdot (-1)$ is in the class of $14$.
2. No. Let $x = \sqrt7 + \sqrt3$ and $y = \sqrt7 - \sqrt3 = x - 2\sqrt3$. Then $v(x) + v(y) = 2$. If $v(x) \neq 1$, then $v(y) = \min(v(x), 1)$, and the sum is not $2$. So $v(x) = 1$, and $\frac x2$ is a unit.
3. Only $\mathbb{Q}_p(\sqrt\varepsilon)$. The class of $\sqrt\varepsilon$ is not in $\mathbb{F}_p$. In the other two fields $v(\sqrt p) = \frac12$, so $e = 2$ and $f = 1$.
:::

::: answer chk:lunr-unramified
1. The reduction is $x^3 + x + 1$, which has no root in $\mathbb{F}_2$, so it is irreducible. The extension is the unramified one with the residue field $\mathbb{F}_8$. It has degree $3$ and the ring of integers $\mathbb{Z}_2[a]$ for each root $a$.
2. The roots of $\bar g(x)$ must be simple. This gives the existence of the root by Newton's method, and it shows that different roots have different classes.
3. The cubes modulo $7$ are $0, 1, 6$. So $x^3 - 2$ is irreducible modulo $7$, and the extension is unramified of degree $3$. It is Galois, because the extension $\mathbb{F}_{343}/\mathbb{F}_7$ of the residue fields is Galois.
:::

::: answer chk:lunr-local
1. The orders of $2$ modulo $7$, $11$ and $15$ are $3$, $10$ and $4$.
2. Yes. The number $2$ is not a square modulo $5$, so the extension is unramified of degree $2$. The norm group has index $2$ and the group of squares has index $4$. Each square $x^2$ is the norm of $x$.
3. $\varphi$ fixes $1 + \pi$. But $(1 + \pi)^q \equiv 1 \pmod{\pi^2}$, because $p$ divides the inner binomial coefficients. So $(1 + \pi)^q \neq 1 + \pi$.
:::

::: answer chk:lunr-maximal
1. $L$ contains $\sqrt{-1}$, and $L_0 = \mathbb{Q}_3(\sqrt{-1})$. The degree of $L$ is $4$, and $e \geq 2$.
2. The field $L = K_n$ is Galois over $K$. So $[LM : M] = [L : L \cap M]$, and this divides $[L : K]$.
3. For example the element that is the identity on $K_{2^j}$ for all $j$ and equal to $\varphi$ on all $K_n$ with odd $n$. A power $\varphi^i$ with the first property has $2^j \mid i$ for all $j$, so $i = 0$.
:::

::: answer chk:lunr-eisenstein
1. Only the first one. In the second $v(9) = 2$, and in the third the constant term is a unit. For the third put $x = y - 1$. Then $(y - 1)^3 - 3(y - 1) + 1 = y^3 - 3y^2 + 3$ is an Eisenstein polynomial.
2. The valuation $v_M(a_0) = e(M/K)$ must be $1$. So it is an Eisenstein polynomial over $M$ exactly for $e(M/K) = 1$.
3. From $\Pi^3 - 2\Pi + 2 = 0$ we get $2 = \Pi(2 - \Pi^2)$. So $\frac2\Pi = 2 - \Pi^2$.
:::

::: answer chk:lunr-tame
1. Here $g = \gcd(4, 2) = 2$. There are $4$ subfields in $2$ classes of $2$ fields each. None is Galois, because each has a conjugate that is different.
2. $7$ divides $2^f - 1$, so $3$ divides $f$.
3. It gives the element $w \in U_K$ in the class of $u$. If $\ell$ is larger than $k$, then the class of $u$ need not lie in $k$.
:::

::: answer chk:lunr-finite
1. The term $i = n$ in the minimum is $n - 1 + n\,v_K(n)$. It is the smallest one exactly if $v_K(ia_i) > v_K(n)$ for $1 \leq i < n$. An example is $x^n - \pi$.
2. The degree of $\mathbb{Q}_2(i)$ is $2$, so there are $2^4 - 1 = 15$.
3. For $x^3 + 3x^2 + 3$ the terms are $3 \cdot 1 + 1 = 4$ and $3 \cdot 1 + 2 = 5$, so $d(L) = 4$. For $x^3 - 3$ only the term $5$ remains.
:::

::: answer chk:lunr-cyclotomic
1. $45 = 9 \cdot 5$, so $e = \varphi(9) = 6$. The order of $3$ modulo $5$ is $4$, so $f = 4$.
2. The order of $2$ modulo $15$ is $4$. So each root generates a field of degree $4$, and $\Phi_{15}(x)$, of degree $8$, has two factors.
3. $\zeta^3$ has order $3$, so $1 - \zeta^3$ is a uniformizer of $\mathbb{Q}_3(\zeta_3)$. The valuation is $\frac12$.
:::

::: answer chk:lunr-computing
1. The three terms have the valuations $6$, $4$ and $5$, so $v_L = 4$. We have $\Pi^2 \cdot \Pi^2 = \Pi^4 = 2\Pi$.
2. In $\mathbb{Q}_2(\sqrt[3]2)$ the residue field is $\mathbb{F}_2$, and $h(0) = 1$ and $h(1) = 3$ are units. So all classes are dropped, and there is no root. In $\mathbb{Q}_7$ the classes $2$ and $4$ have $h(2) = 7$ and $h(4) = 21$, with the units $h'(2) = 5$ and $h'(4) = 9$. So there are two roots.
3. The missing sum is $\frac29$. The class with $d(L) = 5$ has the sum $\frac19$, so $\frac19$ remains. This is one cyclic field with $d(L) = 4$. The other possible sums, $1$ and $\frac13$, are too large.
:::

## Exercises

::: solution exr:lunr-zeta-eight
For $p = 2$ the extension is totally ramified with $e = 4$ and $f = 1$ (@thm:lunr-cyclotomic). For odd $p$ we have $e = 1$, and $f$ is the order of $p$ modulo $8$: $3^2 \equiv 7^2 \equiv 1$, so $f = 2$ for $p = 3$ and $p = 7$. For $p = 17 \equiv 1$ we have $f = 1$, so $\zeta_8 \in \mathbb{Q}_{17}$.
:::

::: solution exr:lunr-sqrt-three
The trace is $6$ and the norm is $9 - 3 = 6$. So $3 + \sqrt3$ is a root of the Eisenstein polynomial $x^2 - 6x + 6$, and it is a uniformizer by @thm:lunr-eisenstein. We have $(3 + \sqrt3)^2 = 12 + 6\sqrt3 = 6(2 + \sqrt3)$. So $u = \frac1{3(2 + \sqrt3)} = \frac{2 - \sqrt3}3$. The norm of $2 - \sqrt3$ is $1$, so $u$ is a unit.
:::

::: solution exr:lunr-seven
The nonzero squares modulo $7$ are $1, 2, 4$.

- The units $-1 \equiv 6$, $3$ and $5$ are not squares. All three fields are the unramified quadratic extension.
- $50 \equiv 1$ is a square, and $98 = 2 \cdot 7^2$ is a square since $2$ is one. These two fields are $\mathbb{Q}_7$.
- $7$ and $14$ have an odd valuation, so these fields are ramified. The quotient $2$ is a square in $\mathbb{Q}_7$, so they are equal.
:::

::: solution exr:lunr-five
The number $1$ is a square, and $2$ is not a square modulo $5$. So $d = 2$. The root of unity is $\zeta = \frac{-1 + \sqrt{-3}}2$. We have $-\frac32 \equiv 1 \pmod 5$, so $-3 = 2c^2$ with $c \in \mathbb{Z}_5$, $c \equiv 1 \pmod 5$. Modulo $25$ the inverse of $2$ is $13$, so $c^2 \equiv -39 \equiv 11$. With $c = 1 + 5s$ we get $1 + 10s \equiv 11$, so $s = 1$ and $c \equiv 6$. Then $\zeta = a + b\sqrt2$ with $a = -\frac12 \equiv 12$ and $b = \frac c2 \equiv 3 \pmod{25}$.

Check: $\zeta^2 + \zeta + 1 = 0$ needs $a^2 + 2b^2 + a + 1 \equiv 144 + 18 + 12 + 1 = 175 \equiv 0 \pmod{25}$.
:::

::: solution exr:lunr-zeta-twelve
By @cor:lunr-cyclotomic:

- $p = 2$: $12 = 4 \cdot 3$, $e = \varphi(4) = 2$, and $f = 2$ is the order of $2$ modulo $3$;
- $p = 3$: $12 = 3 \cdot 4$, $e = \varphi(3) = 2$, and $f = 2$ is the order of $3$ modulo $4$;
- $p = 5$: $e = 1$, and $5^2 \equiv 1 \pmod{12}$ gives $f = 2$.

So over $\mathbb{Q}_5$ there are two factors of degree $2$. Let $c \in \mathbb{Z}_5$ with $c^2 = -1$. Then
$$ (x^2 - cx - 1)(x^2 + cx - 1) = (x^2 - 1)^2 - c^2x^2 = x^4 - x^2 + 1 . $$
:::

::: solution exr:lunr-cyclotomic-norm
1. Let $N = p^{n - m}$. The field $\mathbb{Q}_p(\zeta)$ has the degree $N$ over $F = \mathbb{Q}_p(\zeta_{p^m})$, by @thm:lunr-cyclotomic. The polynomial $x^N - \zeta^N$ has coefficients in $F$, since $\zeta^N$ has order $p^m$, and it has the root $\zeta$. So it is the minimal polynomial of $\zeta$ over $F$. The norm of $1 - \zeta$ is its value at $1$, which is $1 - \zeta^N$.
2. Let $m = p^sm'$ with $p \nmid m'$. Then $m' > 1$, because $m$ has a prime divisor different from $p$. The number $1 - \zeta$ is integral. If it is not a unit, then the class of $\zeta$ is $1$. So the class of $\zeta^{p^s}$ is $1$ too. But $\zeta^{p^s}$ has the order $m' > 1$, prime to $p$, and $x^{m'} - 1$ is separable modulo $p$. So different roots have different classes, and $\zeta^{p^s} = 1$, a contradiction.
:::

::: solution exr:lunr-coprime-roles
$L \cap M$ is unramified over $K$ as a part of $M$. By @prop:lext-tower its residue degree divides $f(L/K) = 1$. So its degree is $1$.

For the composite we have $e(LM/K) \geq e(L/K) = n$ and $f(LM/K) \geq f(M/K) = r$. So $[LM : K] = e(LM/K)f(LM/K) \geq nr$. The degree of the composite is at most $nr$. So all these are equalities. By the rules for towers $f(LM/M) = 1$ and $e(LM/L) = 1$. The extension $LM/L$ is unramified by @prop:lunr-composite, which also gives the separable residue extension.
:::

::: solution exr:lunr-cubic-seven
The cubes modulo $7$ are $0, 1, -1$. So $x^3 - 2$ and $x^3 - 5$ are irreducible modulo $7$, and both give the unramified extension of degree $3$. We have $-\frac52 \equiv 1 \pmod 7$, because $5 \equiv -2$. So $-\frac52 = c^3$ with $c \in \mathbb{Z}_7$, and $\sqrt[3]5 = -c\sqrt[3]2$ for a choice of the roots.

The extensions for $7$ and $14 = 2 \cdot 7$ are different: by the proof of @cor:lunr-tame-count they are isomorphic only if $2$ is a cube, and this is false.

There is one unramified extension, and there are $e = 3$ totally ramified ones. The sum is $4$. Since $\gcd(3, 6) = 3$, all of them are Galois.
:::

::: solution exr:lunr-quartic-five
Here $e = 4$, $q = 5$ and $g = \gcd(4, 4) = 4$. By @cor:lunr-tame-count there are $4$ classes with one field each. They are $L_u = \mathbb{Q}_5(\sqrt[4]{5u})$ for $u = 1, 2, 3, 4$, because fourth powers of units are $1$ modulo $5$. The field $\mathbb{Q}_5$ contains the roots of unity of order $4$. So $L_u$ contains all roots of $x^4 - 5u$, and it is Galois. Its group is $I$, which is cyclic by @prop:lunr-tame-group.

A totally ramified cyclic extension of degree $4$ has one quadratic subfield, here $\mathbb{Q}_5(\sqrt{5u})$. It contains $\sqrt5$ exactly if $u$ is a square modulo $5$, so for $u = 1$ and $u = 4$. By @prop:lunr-zeta-p the field $\mathbb{Q}_5(\zeta_5)$ is generated by $\sqrt[4]{-5}$, and $-1 \equiv 4$. So it is $L_4$.
:::

::: solution exr:lunr-hidden-part
1. The first field contains $\frac{\sqrt{-3}}{\sqrt3} = \sqrt{-1}$ up to the sign, and $\mathbb{Q}_3(\sqrt{-1})$ is unramified. The second one contains $\sqrt{21}$, and $21 \equiv 5 \pmod 8$, so this is the field $\mathbb{Q}_2(\sqrt5)$. In both cases $e \geq 2$ and the degree is $4$. So these are the largest unramified extensions.
2. By @prop:lunr-quadratic the two fields are $K(\sqrt\pi)$ and $K(\sqrt{\varepsilon\pi})$. The composite contains $\sqrt\varepsilon$, so $f \geq 2$. Also $e \geq 2$, and the degree is $4$. For $\mathbb{Q}_2$ this is false: $\mathbb{Q}_2(\sqrt2, \sqrt3)$ contains the quadratic fields for $2$, $3$ and $6$, and none of them is unramified. So $f = 1$ and $e = 4$.
:::

::: solution exr:lunr-count-tame
Let $L$ have degree $n$ and residue degree $f$, and let $e = \frac nf$. Then $L_0 = K_f$, where $K = \mathbb{Q}_p$, and $L$ is a totally ramified extension of $K_f$ of degree $e$. Conversely each totally ramified extension of $K_f$ of degree $e$ in $\bar{\mathbb{Q}}_p$ is an extension of $\mathbb{Q}_p$ of degree $n$ with $L_0 = K_f$. Since $e$ is prime to $p$, there are $e$ of them by @cor:lunr-tame-count. The sum over all $f \mid n$ is $\sum_{e \mid n} e = \sigma(n)$.

For $n = 2$ and odd $p$ this gives $3$, as in @prop:lunr-quadratic.
:::

::: solution exr:lunr-tame-splitting
1. Let $\zeta$ be a root of unity of order $e$ and $\Pi$ a root of $x^e - \pi$. Then $M = K(\zeta, \Pi)$, and $K(\zeta) = K_r$ is unramified of degree $r$ by @cor:lunr-each-degree. The polynomial $x^e - \pi$ is an Eisenstein polynomial over $K_r$. So $[M : K] = er$, and this is the order of the group. For $\sigma \in \operatorname{Gal}(M/K)$ we have $\sigma(\zeta) = \zeta^c$ with a power $c$ of $q$, and $\sigma(\Pi) = \zeta^b\Pi$. So $\sigma(\zeta^j\Pi) = \zeta^{cj + b}\Pi$. The action on the exponents $j$ is a homomorphism to the group of the maps $j \mapsto cj + b$. It is injective, since the roots generate $M$. That group has $er$ elements too, because $q$ has order $r$ modulo $e$.
2. The maps $j \mapsto j + 1$ and $j \mapsto qj$ commute exactly if $q \equiv 1 \pmod e$. In this case $r = 1$, and the group is cyclic of order $e$. So it is abelian exactly if $e$ divides $q - 1$.
:::

::: solution exr:lunr-not-complete
$K^{ur}$ is the union of the fields $F_n = K_{n!}$ for $n \geq 1$, because $K_m \subseteq K_{n!}$ for $m \leq n$. Each $F_n$ is a finite extension of $K$, so it is complete. Hence it is closed in $K^{ur}$. It contains no disc: let $x \in F_n$ and suppose that $x + y \in F_n$ for all $y \in K^{ur}$ with $\lvert y \rvert < \rho$. Then $F_n$ contains all these $y$. Each element of $K^{ur}$ is such a $y$ divided by a power of $\pi$, so $F_n = K^{ur}$. This is false, since $K_{(n + 1)!}$ is larger for $n \geq 1$.

So $K^{ur}$ is a countable union of closed sets without interior. A complete metric space that is not empty has no such representation (@cor:cplt-baire). So $K^{ur}$ is not complete.
:::

::: solution exr:lunr-degree-p
The group $(\mathbb{Z}/p^2)^\times$ is cyclic of order $p(p - 1)$. So it has exactly one subgroup of order $p - 1$. It belongs to the only subfield $L$ of degree $p$. As a part of a totally ramified extension it is totally ramified.

For $p = 3$ let $\zeta$ have order $9$ and $\theta = \zeta + \zeta^{-1}$. Then $\theta^3 = \zeta^3 + \zeta^{-3} + 3\theta = -1 + 3\theta$. So $\theta$ is a root of $x^3 - 3x + 1$, and $\theta + 1$ is a root of $(x - 1)^3 - 3(x - 1) + 1 = x^3 - 3x^2 + 3$. This is an Eisenstein polynomial, so $\theta$ has degree $3$. By @eq:lunr-d-formula the terms are $3 \cdot 1 + 1 = 4$ for $i = 2$ and $3 \cdot 1 + 2 = 5$ for $i = 3$. So $d(L) = 4$.
:::

::: solution exr:lunr-mass-tame
1. Let $\Pi$ be a root and $L = K(\Pi)$. In $\Pi^n = -a_0 - a_1\Pi - \dots - a_{n - 1}\Pi^{n - 1}$ all terms after the first have $v_L \geq n + 1$. So $\Pi^n = -a_0w$ with $w \in U_L^{(1)}$. Since $n$ is prime to $q$, $w = z^n$ with $z \in U_L$ (@prop:lhen-powers). So $(\Pi/z)^n = -a_0$. The polynomial $x^n + a_0$ is an Eisenstein polynomial, and one root lies in $L$. So $L$ is generated by this root.
2. By @cor:lunr-tame-count the class of $L$ depends only on the class of the unit $-\frac{a_0}\pi$ in $k^\times/k^{\times n}$. This group has $\gamma = \gcd(n, q - 1)$ elements, and each occurs for the same share $\frac1\gamma$ of the coefficients $a_0$. The number of automorphisms of $L$ is the number of roots of $x^n + a_0$ in $L$, which is $\gamma$. Also $d(L) = n - 1$. So the share is $\frac1{\lvert \operatorname{Aut}(L/K) \rvert}q^0$, as claimed. Each class has $\frac n\gamma$ subfields, and all terms of the mass formula are $1$. So the sum is $\gamma \cdot \frac n\gamma = n$.
:::

::: solution exr:lunr-mass-two
If $q$ is odd, there are two ramified quadratic extensions, both with $d(L) = 1$. The sum is $1 + 1 = 2$. Now let $q$ be even, and $e = v_K(2) \geq 1$.

1. The polynomial $x^2 - \pi u$ is an Eisenstein polynomial. By @eq:lunr-d-formula $d(L) = 2e + 1$.
2. Let $\Pi = \frac{\sqrt c - 1}{\pi^j}$. Then $(1 + \pi^j\Pi)^2 = c$ gives
$$ \Pi^2 + \frac2{\pi^j}\Pi - \pi u = 0 . $$
Here $v_K(2/\pi^j) = e - j \geq 1$. So this is an Eisenstein polynomial, and $d(L) = \min(2(e - j), 2e + 1) = 2(e - j)$.
3. We compute the squares on the levels. For $x \in \mathcal{O}_K$ and $a \geq 0$ the square of $1 + \pi^ax$ is $1 + 2\pi^ax + \pi^{2a}x^2$. The middle term has the valuation at least $e + a$.

*Level $2j$ with $0 < j < e$.* For $a = j$ we have $2a < e + a$. So the square is $1 + \pi^{2j}x^2$ modulo $\pi^{2j + 1}$. The map $x \mapsto x^2$ is onto on $k$. So each element of $U_K^{(2j)}$ is a square times an element of $U_K^{(2j + 1)}$, and $G_{2j} = G_{2j + 1}$. For $j = 0$ the same holds, since each element of $k^\times$ is a square.

*Level $2j + 1$ with $j < e$.* Let $w^2 \in U_K^{(1)}$ for a unit $w$. The map $x \mapsto x^2$ is injective on $k$, so $w \in U_K^{(1)}$. If $w \neq 1$, then $w = 1 + \pi^ax$ with $a \geq 1$ and a unit $x$. If $a < e$, then $w^2$ lies on the level $2a$ exactly. If $a \geq e$, it lies in $U_K^{(2e)}$. So a square in $U_K^{(2j + 1)}$ is already in $U_K^{(2j + 2)}$. Hence $G_{2j + 1}/G_{2j + 2} \cong U_K^{(2j + 1)}/U_K^{(2j + 2)}$ has $q$ elements.

*Level $2e$.* All elements of $U_K^{(2e + 1)}$ are squares by @prop:lhen-powers, so $G_{2e + 1}$ is trivial. Let $2 = \pi^e\eta$. The square of $1 + \pi^ex$ is $1 + \pi^{2e}(x^2 + \eta x)$. The map $x \mapsto x^2 + \eta x$ on $k$ is additive with a kernel of $2$ elements, so its image has the index $2$. By the last step a square in $U_K^{(2e)}$ has $a \geq e$. So $G_{2e}$ has two elements.

*The count.* So $G_{2j + 1}$ has $2q^{e - j}$ elements, and $2q^{e - j} - 2q^{e - j - 1} = 2q^{e - j - 1}(q - 1)$ classes lie in $G_{2j + 1}$ and not in $G_{2j + 2}$. By part 2 they give totally ramified fields with $d(L) = 2(e - j)$. All classes of units are $2q^e$ in number. So there are also $2q^e$ classes $\pi u$, with $d(L) = 2e + 1$. The class in $G_{2e}$ that is not trivial must be the unramified extension, because exactly one class gives an unramified extension. The sum of all $q^{-(d(L) - 1)}$ is
$$ 2q^e \cdot q^{-2e} + \sum_{j = 0}^{e - 1} 2q^{e - j - 1}(q - 1) \cdot q^{1 - 2(e - j)} = 2q^{-e} + 2(q - 1)\sum_{s = 1}^{e} q^{-s} = 2q^{-e} + 2(1 - q^{-e}) = 2 . $$
:::

::: solution exr:lunr-compute-cubic
For each $p$ the program goes through the Eisenstein polynomials modulo a power of $p$ that is large enough, and keeps one polynomial for each class. A class with $s$ automorphisms contains $\frac ns$ subfields.

*Cubic extensions.* For $\mathbb{Q}_2$ and $\mathbb{Q}_5$ there is one class, given by $x^3 - p$, with one automorphism and $d(L) = 2$. Each of the three subfields gives the term $1$, and the sum is $3$. For $\mathbb{Q}_3$ there are the nine classes of @ex:lunr-cubic-three with $6 + 6 + 9 = 21$ subfields. The mass formula holds, because $6 \cdot \frac13 + 6 \cdot \frac19 + 9 \cdot \frac1{27} = 3$. With the unramified extension there are $4$, $22$ and $4$ subfields of degree $3$ in $\bar{\mathbb{Q}}_p$ for $p = 2, 3, 5$.

*Quartic extensions of $\mathbb{Q}_2$.* There are $48$ classes. This table sorts them by the number of automorphisms.

| Exponent $d(L)$ | classes with $1$ | classes with $2$ | classes with $4$ | subfields | part of the mass |
| --- | --- | --- | --- | --- | --- |
| $4$ | $1$ | $0$ | $0$ | $4$ | $2$ |
| $6$ | $1$ | $2$ | $0$ | $8$ | $1$ |
| $8$ | $2$ | $2$ | $4$ | $16$ | $\frac12$ |
| $9$ | $0$ | $8$ | $0$ | $16$ | $\frac14$ |
| $10$ | $0$ | $8$ | $0$ | $16$ | $\frac18$ |
| $11$ | $0$ | $12$ | $8$ | $32$ | $\frac18$ |

The number of subfields agrees with @ex:lunr-quartic-two in each row, the total is $92$, and the sum of the last column is $4$.
:::

::: solution exr:lunr-lean-cube-roots
```lean
open Polynomial

theorem no_root_int (z : ℤ_[2]) : z ^ 2 + z + 1 ≠ 0 := by
  intro h
  have hz : (PadicInt.toZMod z) ^ 2 + PadicInt.toZMod z + 1 = 0 := by
    simpa using congrArg (PadicInt.toZMod (p := 2)) h
  generalize PadicInt.toZMod z = w at hz
  revert w
  decide

theorem no_root (x : ℚ_[2]) : x ^ 2 + x + 1 ≠ 0 := by
  intro h
  have hx : ‖x‖ ≤ 1 := by
    by_contra hlt
    have hlt : 1 < ‖x‖ := lt_of_not_ge hlt
    have h1 : ‖x + 1‖ ≤ ‖x‖ :=
      (Padic.nonarchimedean x 1).trans (by simp [hlt.le])
    have h2 : ‖x‖ ^ 2 = ‖x + 1‖ := by
      rw [← norm_pow, show x ^ 2 = -(x + 1) by linear_combination h, norm_neg]
    nlinarith
  exact no_root_int ⟨x, hx⟩ (Subtype.ext h)

theorem irreducible_cube_roots : Irreducible (X ^ 2 + X + 1 : ℚ_[2][X]) := by
  have hd : (X ^ 2 + X + 1 : ℚ_[2][X]).natDegree = 2 := by compute_degree!
  refine Polynomial.irreducible_of_degree_le_three_of_not_isRoot (by simp [hd]) ?_
  intro x hx
  exact no_root x (by simpa using hx)
```
A polynomial of degree $2$ over a field is irreducible if it has no root. A root $x$ in $\mathbb{Q}_2$ would lie in $\mathbb{Z}_2$, because $\lvert x \rvert > 1$ gives $\lvert x^2 + x + 1 \rvert = \lvert x \rvert^2$. The reduction of $x$ would be a root of $x^2 + x + 1$ in $\mathbb{F}_2$, and there is none.
:::
