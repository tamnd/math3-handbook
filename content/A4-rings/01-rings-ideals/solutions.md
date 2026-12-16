---
title: Solutions
---

## Check yourself

::: answer chk:rng-rings
1. The odd integers are not a ring: $1 + 1 = 2$ is not odd. The integers with $a * b = 0$ are not a ring either: an identity $e$ would give $a = e * a = 0$ for every $a$.
2. $(a - b)(a + b) = a^2 + ab - ba - b^2$ by the distributive laws and @prop:rng-basic-rules. The terms $ab - ba$ cancel because $ab = ba$.
3. By part 3, $(-2)(-3) = 2 \cdot 3 = 6 = 0$. Directly, $-2 = 4$ and $-3 = 3$, and $4 \cdot 3 = 12 = 0$.
:::

::: answer chk:rng-examples
1. $(1 + 2i)(3 - i) = 3 - i + 6i - 2i^2 = 5 + 5i$, and $(1 + \sqrt{2})^2 = 3 + 2\sqrt{2}$.
2. $(1 + i)(1 + j) = 1 + i + j + k$ and $(1 + j)(1 + i) = 1 + i + j - k$, since $ij = k$ and $ji = -k$.
3. $\{1, 2\} + \{2, 3\} = \{1, 3\}$ and $\{1, 2\}\{2, 3\} = \{2\}$. Add $\{1, 2\}$ to both sides, using $A + A = \emptyset$: $X = \{3\} + \{1, 2\} = \{1, 2, 3\}$.
4. $A = E_{12}$ and $B = E_{11}$: by @eq:rng-matrix-units, $AB = 0$ and $BA = E_{12} \neq 0$.
:::

::: answer chk:rng-units
1. The units are $1, 2, 4, 7, 8, 11, 13, 14$, with $2^{-1} = 8$, $7^{-1} = 13$, and $1, 4, 11, 14$ their own inverses. The zero divisors are $3, 5, 6, 9, 10, 12$.
2. $17 = 3 \cdot 5 + 2$ and $5 = 2 \cdot 2 + 1$. So $1 = 5 - 2 \cdot 2 = 5 - 2(17 - 3 \cdot 5) = 7 \cdot 5 - 2 \cdot 17$, and $5^{-1} = 7$. Indeed $35 = 2 \cdot 17 + 1$.
3. In $\mathbb{Z}/8$ the nilpotents are $0, 2, 4, 6$, and the idempotents are $0, 1$. In $\mathbb{Z}/10$ the only nilpotent is $0$, and the idempotents are $0, 1, 5, 6$.
4. $(1, 1)$ is the identity, so it is a unit. $(2, 1)$ is not a unit, since $2$ is not a unit of $\mathbb{Z}$. $(2, 0)$ is a zero divisor: $(2, 0)(0, 1) = (0, 0)$.
:::

::: answer chk:rng-subrings
1. The first set is a subring: it contains $1$, it is closed under differences, and $(a + 2bi)(c + 2di) = (ac - 4bd) + 2(ad + bc)i$. The second set does not contain $1$, so it is not a subring.
2. No. It does not contain $0$, and $I_2 + I_2$ has determinant $4$.
3. Yes. It contains $I_2$, it is closed under differences, and $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix} \begin{bmatrix} c & d \\ 0 & c \end{bmatrix} = \begin{bmatrix} ac & ad + bc \\ 0 & ac \end{bmatrix}$. This product is symmetric in the two factors, so the subring is commutative.
4. $qi = -b + ai + dj - ck$ and $iq = -b + ai - dj + ck$. They agree exactly when $c = d = 0$.
:::

::: answer chk:rng-homomorphisms
1. $a \mapsto 2a$ is not: it sends $1$ to $2$. The reduction $\mathbb{Z}/6 \to \mathbb{Z}/3$ is well defined since $3$ divides $6$, and it is a ring homomorphism.
2. The kernel is the ideal of polynomials with constant term $0$, and the image is $\mathbb{Z}$.
3. No. In $\mathbb{Z}/6$, $6 \cdot 1 = 0$, so the image of $1$ would satisfy $6 \cdot 1 = 0$ in $\mathbb{Z}$.
4. The computation of @ex:rng-homomorphisms works with $3$ in place of $2$, since $3^2 = 9 = -1$ in $\mathbb{Z}/5$.
:::

::: answer chk:rng-ideals
1. $\{0, 3, 6, 9\} = (3)$ is an ideal. $\{0, 4, 8, 1\}$ is not: it contains the unit $1$ but is not the whole ring.
2. $6\mathbb{Z} + 15\mathbb{Z} = 3\mathbb{Z}$, $6\mathbb{Z} \cap 15\mathbb{Z} = 30\mathbb{Z}$ and $(6\mathbb{Z})(15\mathbb{Z}) = 90\mathbb{Z}$.
3. No. The polynomials $2x$ and $-2x + 1$ are in the set, but their sum $1$ is not.
4. $(1) = \mathbb{Z}/18$ with $18$ elements, $(2)$ with $9$, $(3)$ with $6$, $(6)$ with $3$, $(9)$ with $2$, and $(18) = 0$ with $1$.
:::

::: answer chk:rng-simple
1. $\mathbb{Z}/7$ and $\mathbb{R}$, the fields. $\mathbb{Z}/8$ has the ideal $(2)$, and $\mathbb{Z}[i]$ has the ideal $(2)$.
2. No to both. A homomorphism $\mathbb{R} \to \mathbb{Z}$ would send $\tfrac12$ to an integer $y$ with $2y = 1$. A homomorphism $\mathbb{Z}/5 \to \mathbb{Z}/10$ would send $0 = 5 \cdot 1$ to $5 \cdot 1 = 5 \neq 0$.
3. $E_{11} \cdot E_{11} \cdot E_{11} + E_{21} E_{11} E_{12} = E_{11} + E_{22} = I_2$.
:::

## Exercises

::: solution exr:rng-z18
1. The units are the numbers prime to $18$: $1, 5, 7, 11, 13, 17$. The inverses are $1^{-1} = 1$, $5^{-1} = 11$, $7^{-1} = 13$ and $17^{-1} = 17$, since $55 = 3 \cdot 18 + 1$, $91 = 5 \cdot 18 + 1$ and $17 = -1$.
2. The zero divisors are the other nonzero elements: $2, 4, 8, 10, 14, 16$, each with $a \cdot 9 = 0$; $3, 15$, each with $a \cdot 6 = 0$; and $6, 12$, each with $a \cdot 3 = 0$; and $9$, with $9 \cdot 2 = 0$. That makes $11 = 18 - 1 - \varphi(18)$ zero divisors.
3. The nilpotents are the multiples of $6$: $0, 6, 12$. The idempotents are $0, 1, 9, 10$, since $81 = 4 \cdot 18 + 9$ and $100 = 5 \cdot 18 + 10$.
:::

::: solution exr:rng-subring-sets
1. Yes. It contains $1$, and it is closed under differences and under products, by the formula of @sec:rng-examples with rational $a, b, c, d$.
2. Yes. It contains $1 = 1/1$. For $a/b$ and $c/d$ with $b$ and $d$ odd, the difference $(ad - bc)/(bd)$ and the product $ac/(bd)$ have the odd denominator $bd$.
3. No. It does not contain the constant $1$. It is an ideal, the ideal $(x)$.
4. Yes. It contains $1$, and $(f - g)'(0) = 0$ and $(fg)'(0) = f'(0)g(0) + f(0)g'(0) = 0$.
5. Yes. It contains $I_2$, it is closed under differences, and the product of two such matrices is $\begin{bmatrix} aa' + 4bc' & 2(ab' + bd') \\ 2(ca' + dc') & 4cb' + dd' \end{bmatrix}$.
:::

::: solution exr:rng-kernel-product
Each coordinate is a reduction, which respects sums and products, and $\varphi(1) = (1, 1)$. So $\varphi$ is a ring homomorphism. The kernel is the set of integers divisible by $6$ and by $4$, which is $\operatorname{lcm}(4, 6)\mathbb{Z} = 12\mathbb{Z}$. As a map of additive groups, $\varphi$ glues the cosets of $12\mathbb{Z}$, so its image has $12$ elements by A3. The target has $24$ elements, so $\varphi$ is not onto. For example, $(1, 0)$ is not in the image, since $a \equiv 1 \pmod 6$ makes $a$ odd and $a \equiv 0 \pmod 4$ makes $a$ even.
:::

::: solution exr:rng-square-of-sum
Take $A = E_{12}$ and $B = E_{21}$. Then $A^2 = B^2 = 0$ and $AB = E_{11}$, so $A^2 + 2AB + B^2 = 2E_{11}$. But $A + B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, and $(A + B)^2 = I_2$. In every ring, $(a + b)^2 = a^2 + ab + ba + b^2$, so $(a + b)^2 = a^2 + 2ab + b^2$ exactly when $ab + ba = ab + ab$, that is, when $ba = ab$.
:::

::: solution exr:rng-nilpotents-zn
1. If $a^m = 0$ in $\mathbb{Z}/n$, then each $p_i$ divides $a^m$, so it divides $a$ by Euclid's lemma (@thm:euclid-lemma). Since the $p_i$ are distinct primes, their product divides $a$. Conversely, if $p_1 \cdots p_r$ divides $a$ and $e$ is the largest $e_i$, then $p_i^{e_i}$ divides $a^e$ for each $i$, so $n$ divides $a^e$.
2. The multiples of $p_1 \cdots p_r$ among $0, 1, \dots, n - 1$ number $n/(p_1 \cdots p_r)$. For $12$, $36$ and $72$ the product of the primes is $6$, and the counts are $2$, $6$ and $12$.
3. Part 1 gives $a^e = 0$. Since $n \geq p_i^{e_i} \geq 2^{e_i}$, each $e_i$ is at most $\log_2 n \leq n$. This is why step 5 of @alg:rng-classify may test $a^n$.
:::

::: solution exr:rng-complement-idempotent
1. $(1 - e)^2 = 1 - 2e + e^2 = 1 - 2e + e = 1 - e$, and $e(1 - e) = e - e^2 = 0$, and in the same way $(1 - e)e = 0$.
2. In $\mathbb{Z}/12$: $0 \leftrightarrow 1$ and $4 \leftrightarrow 9$, since $1 - 4 = -3 = 9$. In $\mathbb{Z}/36$: $0 \leftrightarrow 1$ and $9 \leftrightarrow 28$. In $\mathbb{Z}/72$: $0 \leftrightarrow 1$ and $9 \leftrightarrow 64$.
3. The map respects sums and products, since $(ab)e = (ae)(be)$ by $e^2 = e$ and commutativity, and the same holds for $1 - e$. If $ae = 0$ and $a(1 - e) = 0$, then $a = ae + a(1 - e) = 0$, so the map is one to one. It is also onto: $(xe, y(1 - e))$ is the image of $xe + y(1 - e)$. So $R \cong Re \times R(1 - e)$. For $\mathbb{Z}/12$ and $e = 4$ this gives $\mathbb{Z}/12 \cong \mathbb{Z}/3 \times \mathbb{Z}/4$.
:::

::: solution exr:rng-gaussian-units
1. $N(zw) = zw\overline{zw} = z\bar z w \bar w = N(z)N(w)$, since conjugation respects products and $\mathbb{C}$ is commutative.
2. If $zw = 1$, then $N(z)N(w) = N(1) = 1$ with positive integers $N(z)$ and $N(w)$, so $N(z) = 1$. Conversely, if $N(z) = 1$, then $z\bar z = 1$ with $\bar z \in \mathbb{Z}[i]$.
3. $a^2 + b^2 = 1$ with integers $a, b$ gives $(a, b) = (\pm 1, 0)$ or $(0, \pm 1)$. So the units are $\pm 1$ and $\pm i$. The powers of $i$ are $i, -1, -i, 1$, so the group is cyclic of order $4$, generated by $i$.
:::

::: solution exr:rng-finite-domain
Let $a \neq 0$. If $ax = ay$, then $a(x - y) = 0$, so $x - y = 0$, since $R$ has no zero divisors. So $x \mapsto ax$ is one to one. A one to one map from a finite set to itself is onto, so $ab = 1$ for some $b$. Since $R$ is commutative, $a$ is a unit. The ring $\mathbb{Z}$ shows that "finite" is needed: it has no zero divisors, but $2$ is not a unit.
:::

::: solution exr:rng-ideals-zn
1. If $\pi(a), \pi(b) \in I$, then $\pi(a - b) = \pi(a) - \pi(b) \in I$ and $\pi(ra) = \pi(r)\pi(a) \in I$. It contains $n\mathbb{Z}$, since $\pi(n) = 0 \in I$.
2. By @thm:rng-ideals-of-z, $J = d\mathbb{Z}$ for some $d \geq 0$. Since $n \in J$, $d$ divides $n$, so $d \geq 1$. Then $I = \pi(J)$ is the set of multiples of $d$ in $\mathbb{Z}/n$, that is, $(d)$. The ideal $(d)$ has $n/d$ elements, so distinct divisors give distinct ideals.
3. The divisors of $30$ are $1, 2, 3, 5, 6, 10, 15, 30$, so there are eight ideals. The ideal $(d)$ lies in $(e)$ exactly when $e$ divides $d$. Since $30 = 2 \cdot 3 \cdot 5$, the picture is the cube of the subsets of $\{2, 3, 5\}$, as in the left panel of @fig:rng-subset-ring.
:::

::: solution exr:rng-nilpotent-unit
1. Let $a^m = 0$. Then $(1 + a)(1 - a + a^2 - \dots + (-1)^{m-1}a^{m-1}) = 1 + (-1)^{m-1}a^m = 1$, and the product in the other order is the same. So $1 + a$ is a unit. Apply this to $-a$, which is nilpotent too, to see that $1 - a$ is a unit.
2. $u + a = u(1 + u^{-1}a)$. Since $R$ is commutative, $(u^{-1}a)^m = u^{-m}a^m = 0$, so $1 + u^{-1}a$ is a unit by part 1, and so is the product.
3. In $\mathbb{Z}/72$, $6^3 = 216 = 0$, so $7^{-1} = 1 - 6 + 36 = 31$. Indeed $7 \cdot 31 = 217 = 3 \cdot 72 + 1$. For the matrix, $N^2 = E_{13}$ and $N^3 = 0$, so $(I_3 + N)^{-1} = I_3 - N + N^2 = \begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$.
4. $u = E_{12} + E_{21}$ is a unit, since $u^2 = I_2$, and $a = -E_{12}$ is nilpotent. But $u + a = E_{21}$ is not a unit.
:::

::: solution exr:rng-matrix-ideals
Let $I$ be a nonzero two-sided ideal of $M_n(F)$, and let $A \in I$ have $A_{kl} = c \neq 0$. By @eq:rng-matrix-units, $E_{ik} A E_{lj} = cE_{ij}$ for all $i, j$, and this lies in $I$. Multiply by $c^{-1}I_n$ to get $E_{ij} \in I$. Then $I_n = E_{11} + \dots + E_{nn} \in I$, so $I = M_n(F)$.

For a commutative ring $R$ and an ideal $J$ of $M_n(R)$, let $I$ be the set of entries in place $(1, 1)$ of the matrices of $J$. It is an ideal of $R$: sums and multiples by $rI_n$ stay in $J$. For $A \in J$, $E_{1k}AE_{l1} = A_{kl}E_{11}$ lies in $J$, so every entry of $A$ lies in $I$, and $J \subseteq M_n(I)$. Conversely, for $c \in I$ some $A \in J$ has $A_{11} = c$, and then $E_{i1}AE_{1j} = cE_{ij} \in J$. So every matrix with entries in $I$, a sum of such terms, lies in $J$. Thus $J = M_n(I)$. Since an ideal $M_n(I)$ satisfies the ideal test, these are all the ideals. For $R = \mathbb{Z}$, the two-sided ideals of $M_2(\mathbb{Z})$ are the sets $M_2(m\mathbb{Z})$, for $m \geq 0$.
:::

::: solution exr:rng-boolean
1. $a + a = (a + a)^2 = a^2 + a^2 + a^2 + a^2 = a + a + a + a$, so $a + a = 0$.
2. $a + b = (a + b)^2 = a^2 + ab + ba + b^2 = a + ab + ba + b$, so $ab + ba = 0$. By part 1, $ba = -ba$, so $ab = -ba = ba$.
3. For every $a$, $a(a - 1) = a^2 - a = 0$. With no zero divisors, $a = 0$ or $a = 1$. So the ring is $\{0, 1\}$ with $1 + 1 = 0$, which is $\mathbb{Z}/2$.
:::

::: solution exr:rng-gaussian-to-z5
1. A ring homomorphism sends $a + bi$ to $a\varphi(1) + b\varphi(i) = a + bx$, so it is fixed by $x$. Also $x^2 = \varphi(i^2) = \varphi(-1) = -1$.
2. The map respects sums. For products, $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$ goes to $ac - bd + (ad + bc)x$, and $(a + bx)(c + dx) = ac + (ad + bc)x + bdx^2$. These agree since $x^2 = -1$. It sends $1$ to $1$.
3. In $\mathbb{Z}/5$, $x^2 = 4$ has the roots $2$ and $3$, so there are two homomorphisms. In $\mathbb{Z}/3$ the squares are $0$ and $1$, so $x^2 = 2$ has no root, and there is none. In $\mathbb{Z}/13$, $x^2 = 12$ has the roots $5$ and $8$, since $25 = 26 - 1$, so there are two.
:::

::: solution exr:rng-quaternions-division
Both sides of $\overline{pq} = \bar q \bar p$ are additive in $p$ and in $q$, so it is enough to check it for $p, q \in \{1, i, j, k\}$. For example, $\overline{ij} = \bar k = -k$ and $\bar j \bar i = (-j)(-i) = ji = -k$. For $q = a + v$ with $v = bi + cj + dk$, $\bar q = a - v$, so $q\bar q = a^2 - v^2 = a^2 + b^2 + c^2 + d^2$ by part 2 of @exr:rng-hamilton, and $\bar q q$ is the same. Then $N(pq) = pq\overline{pq} = p q \bar q \bar p = p N(q) \bar p = N(p)N(q)$, since the real number $N(q)$ commutes with $p$. For $q \neq 0$, $N(q) > 0$, and $q^{-1} = \bar q / N(q)$. So every nonzero quaternion is a unit, and $\mathbb{H}$ is a division ring. For $q = 1 + i + j + k$, $N(q) = 4$ and $q^{-1} = (1 - i - j - k)/4$.
:::

::: solution exr:rng-hamilton
1. Since $i^2 = -1$, the inverse of $i$ is $-i$, and in the same way $j^{-1} = -j$ and $k^{-1} = -k$. Multiply $ijk = -1$ on the right by $k$: $ij k^2 = -k$, so $ij = k$. Multiply $ijk = -1$ on the left by $i^{-1} = -i$: $jk = i$. Multiply $ij = k$ on the left by $i$: $-j = ik$. Multiply it on the right by $j$: $-i = kj$. Multiply $jk = i$ on the left by $j$: $-k = ji$. Finally, $ki = k(jk) = (kj)k = -ik = j$.
2. $v = bi + cj + dk$ has $v^2 = -(b^2 + c^2 + d^2) + bc(ij + ji) + bd(ik + ki) + cd(jk + kj)$, and each bracket is $0$ by part 1. So every $v$ with $b^2 + c^2 + d^2 = 1$ is a root of $x^2 + 1$, and there are infinitely many. In a field, a polynomial of degree $2$ has at most $2$ roots, since $x^2 + 1 = (x - r)(x + r)$ for a root $r$, and a product of nonzero elements of a field is nonzero.
3. For integers, $N(p)N(q) = N(pq)$, and $pq$ has integer coefficients when $p$ and $q$ do. Written out, this is Euler's identity of four squares: $(a^2 + b^2 + c^2 + d^2)(e^2 + f^2 + g^2 + h^2)$ is the sum of the squares of the four coefficients of $pq$.
4. Write $ij = x + yi + zj$ with real $x, y, z$. Multiply on the left by $i$. The left side is $i^2 j = -j$. The right side is $xi - y + z\,ij = (zx - y) + (x + zy)i + z^2 j$. Compare the coefficients of $j$: $z^2 = -1$, which no real $z$ satisfies.
:::

::: solution exr:rng-wedderburn
1. The center is a subring by @sec:rng-subrings, it is commutative, and the inverse of a central $a \neq 0$ is central, since $xa = ax$ gives $a^{-1}x = xa^{-1}$. So $Z$ is a finite field, with $q \geq 2$ elements. The ring $D$ is a vector space over $Z$ with the product as scalar multiplication. If it has dimension $n$, then $|D| = q^n$.
2. $C(a)$ contains $1$ and $Z$, and it is closed under differences, products and inverses of nonzero elements, by the same computation as in part 1. So it is a division ring and a vector space over $Z$, with $q^d$ elements. Multiplication on the left makes $D$ a vector space over $C(a)$, of some dimension $m$. So $q^n = q^{dm}$, and $d$ divides $n$.
3. The center of the group $D^{\times}$ is $Z^{\times}$, of order $q - 1$. The centralizer of $a$ in $D^{\times}$ is $C(a)^{\times}$, of order $q^{d_a} - 1$, so the class of $a$ has $(q^n - 1)/(q^{d_a} - 1)$ elements by @prop:act-class-size. A class has more than one element exactly when $a \notin Z$, that is, when $d_a < n$. The class equation (@thm:act-class-equation) is the stated formula.
4. For a divisor $d < n$ of $n$, $x^n - 1 = \Phi_n(x) \cdot \prod_{e \mid n, e < n} \Phi_e(x)$, and $x^d - 1$ is the product of the $\Phi_e$ with $e \mid d$, each of which occurs in the second factor. So $(x^n - 1)/(x^d - 1) = \Phi_n(x) g(x)$ with $g$ a product of integer polynomials. At $x = q$, $\Phi_n(q)$ divides each term of the sum and $q^n - 1$, so it divides $q - 1$.
5. For $\zeta \neq 1$ on the unit circle, $|q - \zeta| > q - 1$, since $1$ is the point of the unit circle nearest to $q$. For $n \geq 2$ all roots $\zeta$ of $\Phi_n$ differ from $1$, so $|\Phi_n(q)| = \prod |q - \zeta| > (q - 1)^{\varphi(n)} \geq q - 1$. This contradicts part 4, so $n = 1$, and $D = Z$ is commutative.
:::

::: solution exr:rng-classify-compute
1. For every $n \leq 100$ the program finds $\varphi(n)$ units, $n - 1 - \varphi(n)$ zero divisors, $n/(p_1 \cdots p_r)$ nilpotents and $2^r$ idempotents, where $p_1, \dots, p_r$ are the distinct primes of $n$.
2. The most nilpotents: $n = 64$, with $32$. The most idempotents: $8 = 2^3$, for the eight numbers $30, 42, 60, 66, 70, 78, 84, 90$ with three prime factors. No $n \leq 100$ has four, since $2 \cdot 3 \cdot 5 \cdot 7 = 210$.
3. There are $44$ such $n$: the even numbers from $6$ to $100$ that are not powers of $2$. Proof: more zero divisors than units means $\varphi(n) < (n - 1)/2$. If $n = 2^k$, then $\varphi(n) = n/2$, which is too large. If $n$ is even with an odd prime factor $p$, then $\varphi(n) \leq n \cdot \tfrac12 \cdot \tfrac23 = n/3 < (n - 1)/2$ for $n \geq 6$. If $n \leq 100$ is odd, it has at most two prime factors, since $3 \cdot 5 \cdot 7 = 105$. Then $\varphi(n) \geq n \cdot \tfrac23 \cdot \tfrac45 > n/2$.

A short program in Go:

```text
for n := 2; n <= 100; n++ {
    c := zn.New(n).Count()
    fmt.Println(n, c.Units, c.ZeroDivisors, c.Nilpotents, c.Idempotents)
}
```
:::
