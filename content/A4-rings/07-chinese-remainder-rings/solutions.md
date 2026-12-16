---
title: Solutions
---

## Check yourself

::: answer chk:rcrt-coprime
1. $22 = 15 + 7$ and $15 = 2 \cdot 7 + 1$, so $1 = 15 - 2(22 - 15) = 3 \cdot 15 - 2 \cdot 22$. Take $a = 45$ and $b = -44$.
2. $x^2 + 1 = (x + 1)(x - 1) + 2$, and $2$ is a unit of $\mathbb{Q}$, so $(x^2 + 1)$ and $(x + 1)$ are coprime. Since $x + 1$ divides $x^2 - 1$, the sum $(x^2 - 1) + (x + 1)$ is $(x + 1)$, which is not $\mathbb{Q}[x]$. These two ideals are not coprime.
3. For $10\mathbb{Z}$ and $15\mathbb{Z}$: $IJ = 150\mathbb{Z}$ and $I \cap J = 30\mathbb{Z}$. For $10\mathbb{Z}$ and $21\mathbb{Z}$, which are coprime: $IJ = I \cap J = 210\mathbb{Z}$.
:::

::: answer chk:rcrt-theorem
1. $M = 36$. $M_1 = 9 \equiv 1 \pmod 4$, so $e_1 = 9$. $M_2 = 4$ has the inverse $7$ modulo $9$, so $e_2 = 28$. Then $x = 3 \cdot 9 + 7 \cdot 28 = 223 \equiv 7 \pmod{36}$. Check: $7 \equiv 3 \pmod 4$.
2. $f = 5 e_1 + e_2 = \tfrac52 (x + 1) + \tfrac12 (1 - x) = 2x + 3$. Then $f(1) = 5$ and $f(-1) = 1$.
3. $6 \cdot 10 \cdot 15 = 900 = 30 \cdot 30$. Modulo $2$ the factors $6$ and $10$ are $0$, modulo $3$ the factors $6$ and $15$ are $0$, and modulo $5$ the factors $10$ and $15$ are $0$. So the product lies in $2\mathbb{Z} \cap 3\mathbb{Z} \cap 5\mathbb{Z} = 30\mathbb{Z}$. The numbers $15$, $10$, $6$ are the $e_i$ for the moduli $2$, $3$, $5$, and $e_i e_j = 0$ for $i \neq j$.
:::

::: answer chk:rcrt-products
1. $\mathbb{Z}^\times = \{\pm 1\}$ and $(\mathbb{Z}/4)^\times = \{1, 3\}$, so the units are $(1, 1)$, $(1, 3)$, $(-1, 1)$, $(-1, 3)$. Both factors have only the idempotents $0$ and $1$, so the idempotents are $(0, 0)$, $(1, 0)$, $(0, 1)$, $(1, 1)$.
2. A field has the ideals $0$ and the whole field. So the ideals are $0 \times 0$, $\mathbb{Q} \times 0$, $0 \times \mathbb{Q}$ and $\mathbb{Q} \times \mathbb{Q}$. The maximal ones are $\mathbb{Q} \times 0$ and $0 \times \mathbb{Q}$.
3. $5^2 = 25 \equiv 5$, so $e = 5$ works, and $1 - e = -4 = 6$. Then $5 \cdot \mathbb{Z}/10 = \{0, 5\}$, with identity $5$, is $\mathbb{Z}/2$, and $6 \cdot \mathbb{Z}/10 = \{0, 2, 4, 6, 8\}$, with identity $6$, is $\mathbb{Z}/5$.
:::

::: answer chk:rcrt-interpolation
1. Let $f = ax^2 + bx + c$. Then $c = 1$, $a - b + 1 = 4$ and $a + b + 1 = 0$, so $a = 1$, $b = -2$ and $f = x^2 - 2x + 1 = (x - 1)^2$.
2. $f$ vanishes at $2$ and $3$, so $f = c(x - 2)(x - 3)$. Then $f(1) = 2c = 1$ gives $c = 3$, and $f = 3x^2 - 15x + 18 = 3x^2 + 3$ over $\mathbb{F}_5$.
3. $f \equiv 1 + 2x \pmod{x^2}$, so $f = 1 + 2x + cx^2$. Then $f(1) = 3 + c = 0$, and $f = 1 + 2x - 3x^2$.
:::

::: answer chk:rcrt-computing
1. The remainders are $123 \cdot 45 \equiv 4 \cdot 3 \equiv 5 \pmod 7$, $\equiv 2 \cdot 1 = 2 \pmod{11}$ and $\equiv 6 \cdot 6 \equiv 10 \pmod{13}$. The rebuilt number is $530$. But $123 \cdot 45 = 5535 > 1001$, so $M$ is too small, and $530 = 5535 - 5 \cdot 1001$. A fourth prime $17$ gives $M = 17017$, which is enough.
2. The product has at most $200$ digits. A prime between $9000$ and $10^4$ has more than $3.95$ digits, and $51 \cdot 3.95 > 201$. So $51$ such primes are enough. Fifty primes below $10^4$ are not always enough, since their product is below $10^{200}$, and the product of the two numbers can be larger.
3. $18$ is $3$ modulo $5$ and $4$ modulo $7$. In the range from $-17.5$ to $17.5$ this is $18 - 35 = -17$.
:::

::: answer chk:rcrt-zn
1. $45 = 9 \cdot 5$, so $(\mathbb{Z}/45)^\times \cong (\mathbb{Z}/9)^\times \times (\mathbb{Z}/5)^\times \cong \mathbb{Z}/6 \times \mathbb{Z}/4$, and $\varphi(45) = 24$.
2. $36 = 4 \cdot 9$ has two prime factors, so there are $4$ idempotents: $0$, $1$, $9$ (which is $1$ modulo $4$ and $0$ modulo $9$) and $28$ (which is $0$ modulo $4$ and $1$ modulo $9$).
3. $24 = 8 \cdot 3$, so there are $4 \cdot 2 = 8$. They are $1, 5, 7, 11, 13, 17, 19, 23$, all the units of $\mathbb{Z}/24$.
:::

## Exercises

::: solution exr:rcrt-system
1. $M = 180$. $M_1 = 45 \equiv 1 \pmod 4$, so $e_1 = 45$. $M_2 = 20 \equiv 2 \pmod 9$, with inverse $5$, so $e_2 = 100$. $M_3 = 36 \equiv 1 \pmod 5$, so $e_3 = 36$. Then $x = 45 + 200 + 108 = 353 \equiv 173 \pmod{180}$. Check: $173 = 43 \cdot 4 + 1 = 19 \cdot 9 + 2 = 34 \cdot 5 + 3$.
2. The congruence $x \equiv 5 \pmod 6$ is the pair $x \equiv 1 \pmod 2$ and $x \equiv 2 \pmod 3$. The first one follows from $x \equiv 3 \pmod 4$. So the system is $x \equiv 3 \pmod 4$, $x \equiv 2 \pmod 3$, with coprime moduli, and its solutions are $x \equiv 11 \pmod{12}$.
3. $x \equiv 1 \pmod 4$ makes $x$ odd, and $x \equiv 2 \pmod 6$ makes $x$ even.
:::

::: solution exr:rcrt-idempotents-z12
1. The squares of $0, 1, \dots, 11$ modulo $12$ are $0, 1, 4, 9, 4, 1, 0, 1, 4, 9, 4, 1$. So $x^2 = x$ for $x = 0, 1, 4, 9$.
2. $12 = 4 \cdot 3$ has two prime factors, so there are $2^2 = 4$ idempotents. $4$ is $0$ modulo $4$ and $1$ modulo $3$, and $9$ is $1$ modulo $4$ and $0$ modulo $3$.
3. $4 \cdot \mathbb{Z}/12 = \{0, 4, 8\}$ has identity $4$, since $4 \cdot 4 = 16 = 4$ and $4 \cdot 8 = 32 = 8$. It is $\mathbb{Z}/3$. And $9 \cdot \mathbb{Z}/12 = \{0, 3, 6, 9\}$ has identity $9$, since $9 \cdot 3 = 27 = 3$, $9 \cdot 6 = 54 = 6$ and $9 \cdot 9 = 81 = 9$. It is cyclic of order $4$ under addition, generated by $9$, so it is $\mathbb{Z}/4$. This gives $\mathbb{Z}/12 \cong \mathbb{Z}/3 \times \mathbb{Z}/4$.
:::

::: solution exr:rcrt-three-values
1. For the nodes $-1$, $1$, $2$:
   $$ l_0 = \frac{(x - 1)(x - 2)}{6}, \qquad l_1 = -\frac{(x + 1)(x - 2)}{2}, \qquad l_2 = \frac{(x + 1)(x - 1)}{3} . $$
   So $f = 2 l_0 + 5 l_2 = \frac13 (x^2 - 3x + 2) + \frac53 (x^2 - 1) = 2x^2 - x - 1$. Check: $f(2) = 8 - 2 - 1 = 5$.
2. Let $f = ax^2 + bx + c$. Then $c = 1$, $a + b = 1$ and $4a + 2b = 3$. So $2a = 3 - 2 = 1$, $a = 4$ and $b = -3 = 4$. So $f = 4x^2 + 4x + 1 = (2x + 1)^2$, and $f(2) = 25 = 4$ in $\mathbb{F}_7$.
:::

::: solution exr:rcrt-x-and-x-minus-1
1. $x - (x - 1) = 1$. Their product is $(x(x - 1)) = (x^2 - x)$.
2. Evaluation at $0$ gives $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$, and evaluation at $1$ gives $\mathbb{Z}[x]/(x - 1) \cong \mathbb{Z}$ (@prop:pring-factor-theorem). @thm:rcrt-crt gives the isomorphism.
3. From $1 = x + (1 - x)$ with $x \in (x)$ and $1 - x \in (x - 1)$, the element for the ideal $(x)$ is $e_1 = 1 - x$, with values $(1, 0)$, and the element for $(x - 1)$ is $e_2 = x$, with values $(0, 1)$. Modulo $x^2 - x$ we have $x^2 \equiv x$, and $(1 - x)^2 = 1 - 2x + x^2 \equiv 1 - x$.
4. $f(2) - f(0)$ is a sum of terms $a_j 2^j$ with $j \geq 1$, so it is even. So $(0, 1)$ is not a pair $(f(0), f(2))$. The ideals $(x)$ and $(x - 2)$ are not coprime (@ex:rcrt-coprime-poly).
:::

::: solution exr:rcrt-product-intersection
1. $(I \cap J)(I + J)$ is generated by the products $c(a + b)$ with $c \in I \cap J$, $a \in I$ and $b \in J$. Here $ca = ac$ lies in $IJ$, since $c \in J$, and $cb$ lies in $IJ$, since $c \in I$.
2. If $I + J = R$, then $I \cap J = (I \cap J)R \subseteq IJ \subseteq I \cap J$.
3. $IJ = (x^2, xy)$ and $I \cap J = (x)$, since $(x) \subseteq (x, y)$. Every term of an element of $(x^2, xy)$ has total degree at least $2$, so $x \notin IJ$. Here $I + J = (x, y)$ is not the whole ring.
:::

::: solution exr:rcrt-gaussian-5
1. By @prop:ufd-gaussian-mod-p, $\mathbb{Z}[i]/(5) \cong \mathbb{F}_5[x]/(x^2 + 1)$. In $\mathbb{F}_5$, $x^2 + 1 = x^2 - 4 = (x - 2)(x + 2)$. The two factors are coprime, since $(x + 2) - (x - 2) = 4$ is a unit. So $\mathbb{F}_5[x]/(x^2 + 1) \cong \mathbb{F}_5 \times \mathbb{F}_5$, by $f \mapsto (f(2), f(-2))$, with $i$ sent to $(2, -2)$.
2. The element with values $(1, 0)$ is $(x + 2)/4 = 4(x + 2) = 4x + 3$, that is $3 + 4i$. Indeed $(3 + 4i)^2 = -7 + 24i \equiv 3 + 4i \pmod 5$. The other one is $1 - (3 + 4i) \equiv 3 + i$, and $(3 + i)^2 = 8 + 6i \equiv 3 + i$.
3. $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$. The polynomial $x^2 + 1$ has the values $1, 2, 2$ at $0, 1, 2$, so it has no root and is irreducible over $\mathbb{F}_3$. The quotient is a field with $9$ elements. A field has only the idempotents $0$ and $1$, so by @prop:rcrt-idempotent-split it is not a product of two nonzero rings.
:::

::: solution exr:rcrt-hermite-one
1. $f = 2 - (x - 1) + 2(x - 1)^2 = 2x^2 - 5x + 5$, since $c_2 = f''(1)/2 = 2$.
2. $f \equiv 1 \pmod{x^2}$ means $f(0) = 1$ and $f'(0) = 0$, so $f = 1 + cx^2$. Then $f(1) = 1 + c = 0$, and $f = 1 - x^2$.
3. For one point $a$ with multiplicity $m$, the unique $f$ of degree less than $m$ is the class of $f$ modulo $(x - a)^m$, which is $\sum_{j < m} \frac{f^{(j)}(a)}{j!} (x - a)^j$. This is Taylor's formula at $a$, cut after the term of degree $m - 1$.
:::

::: solution exr:rcrt-roots-105
1. $e_1 = 70$, $e_2 = 21$, $e_3 = 15$, as in @ex:rcrt-sunzi.
2. The sums $\pm 70 \pm 21 \pm 15$ modulo $105$ are
   $$ 1, \ 76, \ 64, \ 34, \ 71, \ 41, \ 29, \ 104 $$
   for the signs $+++$, $++-$, $+-+$, $+--$, $-++$, $-+-$, $--+$, $---$. For example $29^2 = 841 = 8 \cdot 105 + 1$.
3. $\gcd(28, 105) = 7$, $\gcd(33, 105) = 3$, $\gcd(40, 105) = 5$, $\gcd(63, 105) = 21$, $\gcd(70, 105) = 35$, $\gcd(75, 105) = 15$, for $u = 29, 34, 41, 64, 71, 76$. Each is the product of the primes $p$ with $u \equiv 1 \pmod p$.
:::

::: solution exr:rcrt-crt-induction
1. Let $a + b = 1$ with $a \in I$, $b \in J$. The pair $(r + I, s + J)$ is the image of $rb + sa$, since $b \equiv 1$ and $a \equiv 0$ modulo $I$, and $b \equiv 0$ and $a \equiv 1$ modulo $J$. The kernel is $I \cap J = IJ$ by @prop:rcrt-product-inter.
2. $I_k$ is coprime to each of $I_1, \dots, I_{k-1}$, so it is coprime to their product $J$ by @lem:rcrt-coprime-product. The case $k = 2$ gives $R/JI_k \cong R/J \times R/I_k$.
3. By induction $R/J \cong R/I_1 \times \dots \times R/I_{k-1}$. Combine the two isomorphisms. Both send the class of $r$ to the classes of $r$ in each place, so the result is the map of @eq:rcrt-map.
:::

::: solution exr:rcrt-split-direct
1. $re + se = (r + s)e$ and $(re)(se) = (rs)e^2 = (rs)e$, so $Re$ is closed. It contains $0 = 0e$ and $-re = (-r)e$. For every $re$, $e \cdot re = re^2 = re$, so $e$ is its identity. The ring axioms hold since they hold in $R$.
2. The map respects sums. It respects products, since $(rs)e = (re)(se)$ and $(rs)(1 - e) = (r(1 - e))(s(1 - e))$, and it sends $1$ to $(e, 1 - e)$, the identity. If $re = 0$ and $r(1 - e) = 0$, then $r = re + r(1 - e) = 0$. For onto, $ae + b(1 - e)$ maps to $(ae, b(1 - e))$, since $e(1 - e) = 0$.
3. In a domain $e(1 - e) = 0$ gives $e = 0$ or $e = 1$. A product $R \times S$ of two nonzero rings has the idempotent $(1, 0)$, which is neither $0$ nor $1$.
4. $(e + f)^2 = e^2 + 2ef + f^2 = e + f$.
:::

::: solution exr:rcrt-x4-minus-1
1. $x^4 - 1 = (x - 1)(x + 1)(x - i)(x + i)$, four coprime linear factors, so the ring is $\mathbb{C}^4$, with $16$ idempotents.
2. $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, and $x^2 + 1$ is irreducible over $\mathbb{R}$. The three factors are pairwise coprime, so the ring is $\mathbb{R} \times \mathbb{R} \times \mathbb{C}$, with $8$ idempotents.
3. Over $\mathbb{F}_5$ the elements $1, 2, 3, 4$ are roots, so $x^4 - 1 = (x - 1)(x - 2)(x - 3)(x - 4)$ and the ring is $\mathbb{F}_5^4$, with $16$ idempotents. Over $\mathbb{F}_3$, $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$ with $x^2 + 1$ irreducible, so the ring is $\mathbb{F}_3 \times \mathbb{F}_3 \times \mathbb{F}_3[x]/(x^2 + 1)$, a product of fields with $3$, $3$ and $9$ elements, with $8$ idempotents.
:::

::: solution exr:rcrt-needs-coprime
1. If $r$ maps to $(1, 0)$, then $1 - r \in I$ and $r \in J$, so $1 = (1 - r) + r \in I + J$. Conversely, if $I + J = R$ the map is onto by @thm:rcrt-crt.
2. If $\gcd(m, n) = 1$ this is @cor:rcrt-f1. If $\gcd(m, n) = d > 1$, then $\operatorname{lcm}(m, n) = mn/d < mn$ maps to $(0, 0)$ but is not $0$ in $\mathbb{Z}/mn$. So the map is not one-to-one, and since both sides have $mn$ elements, it is not onto either.
3. An element with image $(1, 0)$ would be a multiple $xg$ of $x$ that is $1$ modulo $2$. Its constant term is $0$, while a polynomial that is $1$ modulo $2$ has an odd constant term.
:::

::: solution exr:rcrt-sunzi
1. $70 = 2 \cdot 35$ with $2 \cdot 35 \equiv 1 \pmod 3$, $21 = 1 \cdot 21$ with $21 \equiv 1 \pmod 5$, and $15 = 1 \cdot 15$ with $15 \equiv 1 \pmod 7$. Each is $0$ modulo the other two moduli. Modulo $105$: $70^2 = 4900 = 46 \cdot 105 + 70$, $21^2 = 441 = 4 \cdot 105 + 21$ and $15^2 = 225 = 2 \cdot 105 + 15$.
2. $2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 233$, and $233 - 2 \cdot 105 = 23$. Check: $23 = 7 \cdot 3 + 2 = 4 \cdot 5 + 3 = 3 \cdot 7 + 2$.
3. $M = 180$. The numbers are $45$ for the modulus $4$ (since $45 \equiv 1 \pmod 4$), $36$ for $5$ (since $36 \equiv 1 \pmod 5$) and $100$ for $9$ (since $100 \equiv 1 \pmod 9$). Each is $0$ modulo the other two.
:::

::: solution exr:rcrt-qin
1. A solution satisfies $x \equiv a$ and $x \equiv b$ modulo $\gcd(12, 18) = 6$, so $a \equiv b \pmod 6$. Conversely, let $a \equiv b \pmod 6$, and let $x$ solve $x \equiv a \pmod 4$, $x \equiv b \pmod 9$, which has a solution by @cor:rcrt-f1. Then $x \equiv b \equiv a \pmod 3$, so $x \equiv a \pmod{12}$. And $x \equiv a \equiv b \pmod 2$, so $x \equiv b \pmod{18}$.
2. A solution of the first system satisfies $x \equiv a \pmod 4$ and $x \equiv b \pmod 9$, and part 1 gives the converse. For $a = 5$, $b = 11$: $x \equiv 1 \pmod 4$ and $x \equiv 2 \pmod 9$ give $x \equiv 29 \pmod{36}$. Check: $29 \equiv 5 \pmod{12}$ and $29 \equiv 11 \pmod{18}$.
3. For each prime $p$ that divides some $m_i$, let $p^e$ be the largest power of $p$ that divides one of them, and choose one $i$ with $p^e \mid m_i$. Let $n_i$ be the product of the prime powers given to $i$. Then $n_i \mid m_i$, the $n_i$ are pairwise coprime, and their product is $\operatorname{lcm}(m_1, \dots, m_k)$. If the system is solvable, it has the same solutions as $x \equiv a_i \pmod{n_i}$, by the argument of part 1 for each prime.
:::

::: solution exr:rcrt-garner
1. Modulo $m_1$ every term but $v_1$ is $0$, so $v_1 = a_1 \bmod m_1$. Modulo $m_2$ only $v_1 + v_2 m_1$ is left, so $v_2 m_1 \equiv a_2 - v_1$, and $v_2 = (a_2 - v_1) c \bmod m_2$.
2. $v_i = (a_i - s_i) c_i \bmod m_i$, where $s_i = v_1 + v_2 m_1 + \dots + v_{i-1} m_1 \cdots m_{i-2}$ and $c_i$ is the inverse of $m_1 \cdots m_{i-1}$ modulo $m_i$. Compute $s_i \bmod m_i$ by Horner's rule, $s = v_{i-1}$, then $s = s \cdot m_{i-2} + v_{i-2}$, and so on, with every step modulo $m_i$. Every number in it is below $m_i$, or a product of two such numbers. The constants $c_i$ depend only on the moduli and can be computed once.
3. $v_1 = 2$. $v_2 = (3 - 2) \cdot 2 \bmod 5 = 2$, since $3^{-1} = 2$ modulo $5$, so $x \equiv 2 + 2 \cdot 3 = 8 \pmod{15}$. $v_3 = (2 - 8) \cdot 1 \bmod 7 = 1$, since $15 \equiv 1 \pmod 7$. So $x = 8 + 1 \cdot 15 = 23$.
4. The digits cost about $k^2/2$ operations on single words. The final sum costs about $k^2/2$ word operations, with products of a long number by a single word. @alg:rcrt-integers also needs a multiple of $k^2$ word operations, but with long divisions $M / m_i$ and long products $u_i M_i$. So the counts are of the same order, and Garner's method has the smaller constant and needs no long division.
:::

::: solution exr:rcrt-multiply-go
1. The product is below $10^{2000}$, so $M$ must have more than $2000$ digits. The $214$ largest primes below $2^{31}$ have a product of $1998$ digits, which is too small, and the $215$ largest have a product of $2007$ digits. So $215$ primes are needed. `Primes(215, 1<<31)` finds them.
2. In a run with $50$ random pairs, every result agreed with the product of `math/big`. The test `TestMulModular` of the package does the same for $5$ pairs with $220$ primes.
3. With $100$ primes, the result equals $ab \bmod M$, which `Mod` of `math/big` confirms.
4. In one run on a server, `MulModular` took about $5$ milliseconds for each pair, and the product of `math/big` about $5$ microseconds. The method is about $1000$ times slower for one product. Each of its $215$ steps of reconstruction works with numbers of about $215$ words, while `math/big` multiplies two numbers of about $52$ words directly. As @sec:rcrt-computing says, the method pays off when much work is done on the remainders before one reconstruction.
:::
