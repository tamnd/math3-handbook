---
title: Solutions
---

## Check yourself

::: answer chk:idom-domains
1. $\mathbb{Z}/9$ is not a domain, since $3 \cdot 3 = 0$. $\mathbb{Z}/11$ is a domain, since $11$ is prime. In $\mathbb{Z}[x]/(x^2)$ the class $\alpha$ of $x$ is not zero, but $\alpha \cdot \alpha = 0$. In $\mathbb{Q} \times \mathbb{Q}$, $(1, 0)(0, 1) = (0, 0)$. So only $\mathbb{Z}/11$ is a domain.
2. Take $c = 4$, $a = 0$ and $b = 3$. Then $ac = 0$ and $bc = 12 = 0$.
3. The values $4x$ for $x = 1, 2, 3$ are $4, 8, 1$. So $4^{-1} = 3$.
4. $x^2 + x = x(x + 1)$ is $0$ at $x = 0, 2, 3, 5$. These are four roots of a polynomial of degree $2$, but $\mathbb{Z}/6$ is not a domain, so @prop:idom-roots does not apply.
:::

::: answer chk:idom-quadratic
1. $(2 + \sqrt 3)(5 - 2\sqrt 3) = 10 - 4\sqrt 3 + 5\sqrt 3 - 6 = 4 + \sqrt 3$. The norms are $4 - 3 = 1$, $25 - 12 = 13$ and $16 - 3 = 13$, and $1 \cdot 13 = 13$.
2. We need $a^2 + 5b^2 = 9$. Then $b = 0$ and $a = \pm 3$, or $b = \pm 1$ and $a = \pm 2$. The elements are $\pm 3$ and $\pm 2 \pm \sqrt{-5}$, six in all.
3. $N(3 + 2\sqrt 2) = 9 - 8 = 1$, so the inverse is the conjugate $3 - 2\sqrt 2$. Since $(1 + \sqrt 2)^2 = 3 + 2\sqrt 2$, the inverse is $(1 + \sqrt 2)^{-2}$.
4. No. If $3 = (1 + \sqrt{-5})y$, then $9 = 6N(y)$, but $6$ does not divide $9$.
:::

::: answer chk:idom-characteristic
1. The characteristics are $3$, $6$ and $3$. For the last ring, $3 \cdot 1$ lies in the ideal $(3)$, but $1$ and $2$ do not, since $1/3$ and $2/3$ are not Gaussian integers.
2. No, since $10$ is not prime (@thm:idom-characteristic). Since $10a = 0$, $25a = 5a + 2 \cdot 10a = 5a$.
3. There is none with $15$ elements, since $15$ is not a power of a prime (@cor:idom-finite-domain-size). There is one with $49$ elements: the squares in $\mathbb{F}_7$ are $0, 1, 2, 4$, so $x^2 - 3$ has no root in $\mathbb{F}_7$, and $\mathbb{F}_7[x]/(x^2 - 3)$ is a field.
:::

::: answer chk:idom-frobenius
1. $(a + b)^3 = a^3 + b^3$ by @eq:idom-freshman. In characteristic $2$, $(a + b)^4 = \big((a + b)^2\big)^2 = (a^2 + b^2)^2 = a^4 + b^4$.
2. $3^{13} \equiv 3 \pmod{13}$ by @cor:idom-fermat. Since $2^3 = 8 \equiv 1 \pmod 7$, we get $2^{100} = (2^3)^{33} \cdot 2 \equiv 2 \pmod 7$.
3. $\operatorname{Fr}(2 + \alpha) = 2 - \alpha = 2 + 2\alpha$. Since $\operatorname{Fr}^2$ is the identity, $(1 + \alpha)^9 = \operatorname{Fr}^2(1 + \alpha) = 1 + \alpha$.
4. The map $x \mapsto x^2$ is not, since $(1 + 1)^2 = 4$ but $1^2 + 1^2 = 2$. The map $x \mapsto x^3$ is the identity of $\mathbb{Z}/6$, since $x^3 - x = (x - 1)x(x + 1)$ is a product of three consecutive integers, so a multiple of $6$. So it is a ring homomorphism, although $6$ is not prime.
:::

::: answer chk:idom-fractions
1. The pair $(a, b)$ is related to $(1, 3)$ when $3a = b$. This holds for $(2, 6)$, $(-1, -3)$ and $(5, 15)$, but not for $(3, 1)$.
2. $\dfrac{1}{x} + \dfrac{1}{x + 1} = \dfrac{2x + 1}{x^2 + x}$, and $\dfrac{x}{x + 1} \cdot \dfrac{x + 1}{x^2} = \dfrac{x(x + 1)}{x^2(x + 1)} = \dfrac{1}{x}$.
3. $\dfrac{2 + i}{1 + i} = \dfrac{(2 + i)(1 - i)}{2} = \dfrac32 - \dfrac12 i$, and $\dfrac{1}{1 + \sqrt 2} = \dfrac{1 - \sqrt 2}{-1} = -1 + \sqrt 2$.
:::

::: answer chk:idom-universal
1. Yes. A polynomial $f \neq 0$ in the kernel would have $\pi$ as a root. So $\Phi$ exists, and it maps $(x^2 + 1)/(x - 3)$ to $(\pi^2 + 1)/(\pi - 3)$.
2. The map is not one to one: it maps $x - 2 \neq 0$ to $0$. An extension would map $1/(x - 2)$ to an inverse of $0$.
3. The field $\mathbb{Q}(\sqrt{-5})$ of the numbers $r + s\sqrt{-5}$ with rational $r$ and $s$, by @cor:idom-smallest-field and the computation of @sec:idom-fractions.
:::

::: answer chk:idom-localization
1. The powers of $3$, the set $\{1\} \cup 2\mathbb{Z}$ and the odd integers are multiplicative sets. The second one contains $0$, so it gives no ring of fractions. The set $\{1, 2, 3\}$ is not one, since $2 \cdot 2 = 4$ is not in it.
2. The fraction is in lowest terms, and $3 \mid 21$, so it is not in $\mathbb{Z}_{(3)}$. It is in $\mathbb{Z}_{(5)}$, since $5 \nmid 21$. It is not a unit there, since $5 \mid 10$ (@prop:idom-local).
3. $\tfrac{18}{5} = 3^2 \cdot \tfrac25$, with $k = 2$ and the unit $\tfrac25$.
:::

## Exercises

::: solution exr:idom-is-domain
1. $\mathbb{Z}/15$ is not a domain, since $3 \cdot 5 = 0$. $\mathbb{Z}/13$ is a domain by @prop:idom-zn-domain.
2. Not a domain: the constants $2$ and $2$ are nonzero, and $2 \cdot 2 = 0$.
3. Not a domain: $(1, 0)(0, 1) = (0, 0)$.
4. A domain. The set contains $1$, and $(a + 2bi)(c + 2ei) = (ac - 4be) + 2(ae + bc)i$, so it is a subring of the field $\mathbb{C}$. A subring of a field has no zero divisors.
5. Not a domain: the product of the diagonal matrices with entries $1, 0$ and $0, 1$ is $0$.
:::

::: solution exr:idom-char-product
1. In $\mathbb{Z}/4 \times \mathbb{Z}/6$, $n(1, 1) = (0, 0)$ exactly when $4 \mid n$ and $6 \mid n$, so the characteristic is $12$. In the same way, $\mathbb{Z}/5 \times \mathbb{Z}/5$ has characteristic $5$. In $\mathbb{Z} \times \mathbb{Z}/2$, $n \cdot 1 \neq 0$ in $\mathbb{Z}$ for $n \neq 0$, so the characteristic is $0$.
2. The kernel of $\mathbb{Z} \to R$ is $m\mathbb{Z}$, so $k \cdot 1_R = 0$ exactly when $m \mid k$. So $k(1_R, 1_S) = 0$ exactly when $m \mid k$ and $n \mid k$. The least such $k > 0$ is $\operatorname{lcm}(m, n)$.
3. None of them, since $(1, 0)(0, 1) = 0$ in each product of two nonzero rings.
:::

::: solution exr:idom-units-sqrt-minus-two
Here $N(a + b\sqrt{-2}) = a^2 + 2b^2$.

1. Norm $1$ needs $b = 0$ and $a = \pm 1$. The units are $\pm 1$.
2. Norm $2$ gives $\pm \sqrt{-2}$. Norm $3$ gives $\pm 1 \pm \sqrt{-2}$. Norm $6$ needs $b = \pm 1$ and $a^2 = 4$, so it gives $\pm 2 \pm \sqrt{-2}$.
3. $\sqrt{-2}\,(1 - \sqrt{-2}) = \sqrt{-2} - (-2) = 2 + \sqrt{-2}$. In the same way $2 - \sqrt{-2} = -\sqrt{-2}\,(1 + \sqrt{-2})$. Also $2 = -(\sqrt{-2})^2$ and $3 = (1 + \sqrt{-2})(1 - \sqrt{-2})$. So both factorizations of $6$ break into the same four factors $\sqrt{-2}$, $\sqrt{-2}$, $1 + \sqrt{-2}$ and $1 - \sqrt{-2}$, up to the unit $-1$. In $\mathbb{Z}[\sqrt{-5}]$ no element has norm $2$ or $3$. So $2$, $3$ and $1 \pm \sqrt{-5}$, of norms $4$, $9$ and $6$, do not break into smaller factors, and the two factorizations of $6$ stay different.
:::

::: solution exr:idom-norm-mult
1. The left side is $a^2c^2 - da^2e^2 - db^2c^2 + d^2b^2e^2$. The right side is
$$ a^2c^2 + 2dabce + d^2b^2e^2 - d(a^2e^2 + 2abce + b^2c^2) , $$
and the terms $\pm 2dabce$ cancel. The two sides are equal.
2. $(1 + 2i)(2 + 3i) = -4 + 7i$ and $(1 + 2i)(2 - 3i) = 8 + i$. Both have norm $5 \cdot 13 = 65$. So $65 = 4^2 + 7^2 = 8^2 + 1^2$.
3. $(3 + \sqrt 2)^2 = 11 + 6\sqrt 2$ has norm $7 \cdot 7 = 49$. So $u = 11$ and $v = 6$: $121 - 72 = 49$.
:::

::: solution exr:idom-sqrt3-units
1. $N(2 + \sqrt 3) = 4 - 3 = 1$, so $2 + \sqrt 3$ is a unit with inverse $2 - \sqrt 3$. Since $2 + \sqrt 3 > 1$, its powers increase, so they are all different units.
2. $a^2 - 3b^2 \equiv a^2 \pmod 3$, and the squares modulo $3$ are $0$ and $1$. Since $-1 \equiv 2 \pmod 3$, no element has norm $-1$.
3. Put $\varepsilon = 2 + \sqrt 3$. Let $v = a + b\sqrt 3$ be a unit with $v > 1$. By part 2, $v\bar v = 1$, so $0 < \bar v < 1$. As in @prop:idom-sqrt2-units, $2a = v + \bar v > 0$ and $2b\sqrt 3 = v - \bar v > 0$. So $a, b \geq 1$, and $a^2 = 1 + 3b^2 \geq 4$ gives $a \geq 2$. So $v \geq 2 + \sqrt 3 = \varepsilon$. The second part of the proof of @prop:idom-sqrt2-units now applies word for word: every unit is $\pm \varepsilon^n$.
:::

::: solution exr:idom-finite-char
1. The order $m$ of $1$ in the group $(R, +)$ is the least $m > 0$ with $m \cdot 1 = 0$, so $m = \operatorname{char} R$. By Lagrange's theorem, $m$ divides $n$.
2. Let $q$ be a prime that divides $n$. By @thm:act-cauchy there is an $a \neq 0$ in $R$ with $q \cdot a = 0$. Then $(q \cdot 1)a = 0$ with $a \neq 0$, so $q \cdot 1 = 0$, since $R$ is a domain. So $p \mid q$, and $q = p$. Every prime factor of $n$ is $p$, so $n$ is a power of $p$.
3. $\mathbb{Z}/6 \times \mathbb{Z}/2$ has $12$ elements and characteristic $\operatorname{lcm}(6, 2) = 6$, by @exr:idom-char-product.
:::

::: solution exr:idom-frac-gaussian
1. The set $\mathbb{Q}(i)$ contains $0$ and $1$, and it is closed under sums, negatives and products. For $r + si \neq 0$ the inverse $(r - si)/(r^2 + s^2)$ is in $\mathbb{Q}(i)$. So it is a subfield of $\mathbb{C}$. Let $m \geq 1$ be a common denominator of $r$ and $s$. Then $r + si = (a + bi)/m$ with integers $a$ and $b$. The inclusion $\mathbb{Z}[i] \to \mathbb{Q}(i)$ is one to one, so $\Phi$ exists and is one to one. It maps $x/y$ to the complex number $x/y$, so it is onto.
2. $\dfrac{3 + 4i}{1 - 2i} = \dfrac{(3 + 4i)(1 + 2i)}{5} = \dfrac{-5 + 10i}{5} = -1 + 2i$. So $1 - 2i$ divides $3 + 4i$, with $3 + 4i = (1 - 2i)(-1 + 2i)$. Also $\dfrac{2 + i}{1 + i} = \dfrac32 - \dfrac12 i$ is not a Gaussian integer, so $1 + i$ does not divide $2 + i$. The norms show this too: $2 \nmid 5$.
:::

::: solution exr:idom-frac-x2
1. $R$ contains $1$. Sums and negatives of even polynomials are even, and $x^{2i}x^{2j} = x^{2(i + j)}$. So $R$ is a subring of the domain $F[x]$, so a domain.
2. Let $x = f/g$ with $f, g \in R$ and $g \neq 0$. Then $f = xg \neq 0$. But $\deg f$ is even and $\deg(xg) = 1 + \deg g$ is odd. This is not possible.
3. If $h = f/g$ with $f, g \in R$, then $h(-x) = f(-x)/g(-x) = f/g = h$. Conversely, let $h = f/g$ with $h(-x) = h(x)$. Put $G = g(x)g(-x)$ and $H = f(x)g(-x)$. Then $G \neq 0$, $h = H/G$, and $G(-x) = G(x)$. Also $H = hG$, so $H(-x) = h(-x)G(-x) = H(x)$. A polynomial with $P(-x) = P(x)$ has $c = -c$ for each coefficient $c$ of an odd power. Since $2 \neq 0$ in $F$, $c = 0$. So $G$ and $H$ lie in $R$, and $h \in L$.

In characteristic $2$ every $h$ has $h(-x) = h(x)$, but $x \notin L$. So the condition on $F$ is necessary.
:::

::: solution exr:idom-zp-ideals
1. Let $I \neq (0)$ be an ideal. By @eq:idom-zp-form each nonzero element of $I$ is $p^k u$ with a unit $u$. Take one with the least $k$. Then $p^k = (p^k u)u^{-1} \in I$, so $p^k\mathbb{Z}_{(p)} \subseteq I$. Every nonzero element $p^j v$ of $I$ has $j \geq k$, so it equals $p^k \cdot p^{j - k}v$. So $I = p^k\mathbb{Z}_{(p)}$. The number $k$ is unique: for $l > k$, $p^k = p^l c$ gives $c = 1/p^{l - k}$, which is not in $\mathbb{Z}_{(p)}$.
2. Each ideal is $(0)$ or $(p^k)$, so it is principal. For $k \leq l$, $(p^l) \subseteq (p^k)$, so any two ideals are comparable.
3. Map $\mathbb{Z}$ to the quotient by $n \mapsto n + M$, with $M = p\mathbb{Z}_{(p)}$. The map is onto. For $a/b$ with $p \nmid b$, take $c$ with $bc \equiv 1 \pmod p$. Then $a/b - ac = a(1 - bc)/b$ lies in $M$. The kernel is the set of the $n$ with $n \in M$, that is, $p\mathbb{Z}$. By @thm:rquo-first-isomorphism the quotient is a copy of $\mathbb{Z}/p$, a field with $p$ elements.
:::

::: solution exr:idom-universal-localization
1. If $\Phi$ exists, then $\Phi(a/s)\varphi(s) = \Phi(a/s)\Phi(s/1) = \Phi(a/1) = \varphi(a)$, so $\Phi(a/s) = \varphi(a)\varphi(s)^{-1}$. This proves uniqueness. For existence, use this formula as the definition. If $a/s = b/t$, then $at = bs$, so $\varphi(a)\varphi(t) = \varphi(b)\varphi(s)$. Multiply by $\varphi(s)^{-1}\varphi(t)^{-1}$ to get the same value. The proof that $\Phi$ keeps sums and products is the computation in the proof of @thm:idom-universal, with $\varphi(s)^{-1}$ in place of $\varphi(b)^{-1}$.
2. For $S = R \setminus \{0\}$, $S^{-1}R = \operatorname{Frac} R$. When $T$ is a field and $\varphi$ is one to one, each $\varphi(s)$ with $s \neq 0$ is a nonzero element of $T$, so a unit.
3. The only homomorphism $\mathbb{Z} \to \mathbb{Z}/5$ is $n \mapsto \bar n$ (@prop:rng-from-z). Since $\bar 2$ has the inverse $\bar 3$, part 1 gives exactly one homomorphism, $m/2^k \mapsto \overline{m \cdot 3^k}$. A homomorphism $\Phi : \mathbb{Z}[\tfrac12] \to \mathbb{Z}/4$ would give $\Phi(\tfrac12) \cdot \bar 2 = \bar 1$. But $\bar 2 \cdot y$ is $\bar 0$ or $\bar 2$ for every $y$.
:::

::: solution exr:idom-frobenius-onto
1. By @prop:idom-frobenius-hom, $\operatorname{Fr}$ is one to one. A one to one map of a finite set to itself is onto. So each $y$ in $F$ is $x^p$ for exactly one $x$. In $\mathbb{F}_9$, $\operatorname{Fr}(a + b\alpha) = a - b\alpha$ equals $\alpha$ for $a = 0$ and $b = -1 = 2$. So the cube root of $\alpha$ is $2\alpha$. Check: $(2\alpha)^3 = 8\alpha^3 = 2 \cdot (-\alpha) = \alpha$.
2. Let $x = (f/g)^p$ with $f, g \in \mathbb{F}_p[x]$ and $g \neq 0$. Then $f^p = xg^p$. The degree of the left side is $p \deg f$, a multiple of $p$. The degree of the right side is $1 + p\deg g$, which leaves the remainder $1$ on division by $p$. This is not possible.
3. $\operatorname{Fr}$ is a ring homomorphism from a field, so it is one to one (@prop:rng-hom-from-field). By part 2, $x$ is not in its image.
:::

::: solution exr:idom-finite-ideals
1. The ideals $(a) \supseteq (a^2) \supseteq (a^3) \supseteq \cdots$ cannot all differ. So $(a^n) = (a^m)$ for some $n < m$. Then $(a^{n+1})$ lies between them, so $(a^n) = (a^{n+1})$.
2. $a^n \in (a^{n+1})$, so $a^n = ra^{n+1}$ for some $r$. Then $a^n(1 - ra) = 0$. Since $a^n \neq 0$ in a domain, $ra = 1$. So every nonzero element is a unit, and $R$ is a field.
3. $\mathbb{Z}/4$ has the three ideals $(0)$, $(2)$ and $\mathbb{Z}/4$, and $2$ is not a unit. It is not a domain, as part 2 requires.
:::

::: solution exr:idom-subrings-q
1. By @thm:bezout there are integers $u$ and $v$ with $ua + vb = 1$. Then $1/b = u \cdot (a/b) + v$, and this lies in $A$.
2. $S$ contains $1$, and a product of two products of primes in $P$ is such a product. So $S$ is a multiplicative set, and $0 \notin S$. If $s = p_1 \cdots p_r$ with each $p_j \in P$, then $1/s = (1/p_1) \cdots (1/p_r) \in A$, so $a/s \in A$. Conversely, let $a/b \in A$ in lowest terms with $b > 0$. By part 1, $1/b \in A$. For each prime $p \mid b$, $1/p = (b/p) \cdot (1/b) \in A$, so $p \in P$. So $b \in S$ and $a/b \in S^{-1}\mathbb{Z}$.
3. Each set $P$ of primes gives the ring $S^{-1}\mathbb{Z}$, and its set of primes is $P$ again. Indeed, if $1/q = a/s$ with $s \in S$, then $s = qa$, so the prime $q$ divides $s$, and $q \in P$ by @thm:euclid-lemma. So $A \mapsto P$ is a one to one correspondence. The empty set gives $\mathbb{Z}$, the set of all primes gives $\mathbb{Q}$, and the set of all primes other than $3$ gives $\mathbb{Z}_{(3)}$.
:::

::: solution exr:idom-gauss-fermat
1. By induction on $k$. The case $k = 1$ is clear. For $k \geq 2$, @eq:idom-freshman with $a = a_1 + \dots + a_{k-1}$ and $b = a_k$ gives $(a_1 + \dots + a_k)^p = (a_1 + \dots + a_{k-1})^p + a_k^p$. Then apply the induction hypothesis.
2. Work in $\mathbb{Z}/p$. With $a$ terms, $\bar a = \bar 1 + \dots + \bar 1$, so $\bar a^p = \bar 1^p + \dots + \bar 1^p = \bar a$ by part 1.
3. Let $c = p!/(e_1! \cdots e_k!)$ with $e_1 + \dots + e_k = p$ and each $e_j < p$. Then $c \cdot e_1! \cdots e_k! = p!$, and $p$ divides $p!$. Each $e_j!$ is a product of positive integers less than $p$, so $p$ does not divide it, by @thm:euclid-lemma. So $p \mid c$. Gauss deduces part 1 from this, without our induction [@gauss1801, Art. 51].
4. There are $a^p$ strings, and $a$ of them use one letter. The cyclic shift $\sigma$ moves the last letter to the front, and $\sigma^p$ is the identity. So the group $\langle \sigma \rangle$ has order $1$ or $p$, and each orbit has $1$ or $p$ elements. A string fixed by $\sigma$ has all letters equal. So the other $a^p - a$ strings fall into orbits of $p$ elements, and $p \mid a^p - a$.
:::

::: solution exr:idom-pell
1. An element of norm $1$ is a unit by @prop:idom-units-norm, and $x^2 - dy^2 = 1$ says exactly that $N(x + y\sqrt d) = 1$. By @prop:idom-norm-multiplicative, $N$ is a homomorphism from the group of units to $\{1, -1\}$. Its kernel, the units of norm $1$, is a subgroup of index $1$ or $2$.
2. One of $\pm u$, $\pm u^{-1}$ is greater than $1$, so there are units greater than $1$. As in @prop:idom-sqrt2-units, a unit $a + b\sqrt d > 1$ has $a, b \geq 1$. Only finitely many such elements lie below a given unit. So there is a least unit $\varepsilon > 1$. The second part of the proof of @prop:idom-sqrt2-units gives the units $\pm \varepsilon^n$.
3. Units greater than $1$ have $a = \sqrt{db^2 \pm 1}$, so a larger $b$ gives a larger unit. So $\varepsilon$ has the least $b \geq 1$ for which $7b^2 + 1$ or $7b^2 - 1$ is a square. For $b = 1, 2$ we get $8, 6, 29, 27$, and none is a square. For $b = 3$, $7 \cdot 9 + 1 = 64 = 8^2$. So $\varepsilon = 8 + 3\sqrt 7$, of norm $1$. Since $a^2 - 7b^2 \equiv a^2 \pmod 7$ and the squares modulo $7$ are $0, 1, 2, 4$, no element has norm $-1 \equiv 6$.
4. $29718^2 = 883159524$ and $61 \cdot 3805^2 = 61 \cdot 14478025 = 883159525$, so $N(\varepsilon) = -1$. Then $N(\varepsilon^n) = (-1)^n$, so the units of norm $1$ that are greater than $1$ are the $\varepsilon^{2m}$ with $m \geq 1$. The least is
$$ \varepsilon^2 = 1766319049 + 226153980\sqrt{61} , $$
so $x = 1766319049$ and $y = 226153980$.
:::

::: solution exr:idom-units-compute
1. `FundamentalUnit(100000)` gives $\varepsilon = 1 + \sqrt 2$, $2 + \sqrt 3$, $2 + \sqrt 5$, $5 + 2\sqrt 6$, $8 + 3\sqrt 7$ and $18 + 5\sqrt{13}$. `Units(100000)` returns $58$, $38$, $38$, $22$, $18$ and $14$ units. For each unit $u$, repeated division by $\varepsilon$ or by $\bar\varepsilon$ with `Div` reaches $\pm 1$, so $u = \pm \varepsilon^n$.
2. The norms of $\varepsilon$ are $-1$, $1$, $-1$, $1$, $1$ and $-1$. So $d = 2, 5, 13$ have units of norm $-1$, and $d = 3, 6, 7$ do not.
3. `Factorizations` gives
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}), \qquad 9 = 3 \cdot 3 = (2 + \sqrt{-5})(2 - \sqrt{-5}), $$
$$ 14 = 2 \cdot 7 = (3 + \sqrt{-5})(3 - \sqrt{-5}), \qquad 21 = 3 \cdot 7 = (4 + \sqrt{-5})(4 - \sqrt{-5}) = (1 + 2\sqrt{-5})(1 - 2\sqrt{-5}) . $$
All four numbers have more than one factorization, and $21$ has three.
:::
