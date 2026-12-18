---
title: Solutions
---

## Check yourself

::: answer chk:ffld-order
1. No field has 15 elements, since 15 is not a power of a prime. Fields with $25 = 5^2$ and $27 = 3^3$ elements exist, as @sec:ffld-exist shows.
2. With the table of @ex:ffld-f8, $(\alpha^2 + \alpha)(\alpha^2 + \alpha + 1) = \alpha^4\alpha^5 = \alpha^9 = \alpha^2$. Next, $\alpha^2 + 1 = \alpha^6$, so its inverse is $\alpha^{-6} = \alpha$. Indeed $\alpha(\alpha^2 + 1) = \alpha^3 + \alpha = 1$.
3. Over $\mathbb{F}_5$, $2^2 = 4 = -1$, so $x^2 + 1 = (x - 2)(x - 3)$. The quotient has zero divisors: the classes of $x - 2$ and $x - 3$ are nonzero and their product is 0.
:::

::: answer chk:ffld-exist
1. Since $\alpha^2 = \alpha + 1$, $(x + \alpha)(x + \alpha + 1) = x^2 + x + \alpha^2 + \alpha = x^2 + x + 1$. Then $x(x + 1)(x^2 + x + 1) = x(x^3 + 1) = x^4 + x$, and $x^4 + x = x^4 - x$ in characteristic 2.
2. The derivative of $x^q - x$ is $qx^{q-1} - 1 = -1$, which has no root, so there is no multiple root. But $x^q - 1 = (x - 1)^q$ by the Frobenius map, so 1 is a root of multiplicity $q$.
3. Elements of a subfield with 4 elements satisfy $a^4 = a$, and elements of the big field satisfy $a^8 = a$. Then $a^8 = (a^4)^2 = a^2$, so $a^2 = a$ and $a \in \{0, 1\}$. That leaves 2 elements, not 4. (The tower law gives the same: $[\mathbb{F}_8 : \mathbb{F}_2] = 3$ is not a multiple of 2.)
:::

::: answer chk:ffld-cyclic
1. There are $\varphi(8) = 4$ generators. With $g = 1 + i$ they are $g, g^3, g^5, g^7$, that is $1 + i$, $1 + 2i$, $2 + 2i$, $2 + i$.
2. The table gives $\alpha^3 + \alpha^2 + 1 = \alpha^{13}$, so the index is 13. Next $\alpha^3 + 1 = \alpha^{14}$, so its inverse is $\alpha^{-14} = \alpha$. Check: $\alpha(\alpha^3 + 1) = \alpha^4 + \alpha = 1$.
3. No. $\alpha^6$ has order $15/\gcd(6, 15) = 5$.
:::

::: answer chk:ffld-subfields
1. The divisors of 6 are 1, 2, 3, 6, so the subfields are $\mathbb{F}_3$, $\mathbb{F}_9$, $\mathbb{F}_{27}$ and $\mathbb{F}_{729}$. The lattice is a diamond: $\mathbb{F}_9$ and $\mathbb{F}_{27}$ lie between the bottom and the top, and neither contains the other.
2. $\mathbb{F}_8 \subset \mathbb{F}_{64}$, since 3 divides 6, so the intersection is $\mathbb{F}_8$. The compositum of $\mathbb{F}_4$ and $\mathbb{F}_8$ has $2^c$ elements with $2 \mid c$ and $3 \mid c$, and $\mathbb{F}_{64}$ contains both, so it is $\mathbb{F}_{64}$.
3. From the table, $\alpha^{10} = \alpha^2 + \alpha + 1$ and $\alpha^5 = \alpha^2 + \alpha$. So $\alpha^5 + \alpha^{10} = 1$ and $\alpha^5\alpha^{10} = \alpha^{15} = 1$. These are the sum and product of the roots of $x^2 + x + 1$, and $\alpha^5$ is one root.
:::

::: answer chk:ffld-frobenius
1. The orbits are $\{0\}$, $\{1\}$, $\{\alpha, \alpha^2, \alpha^4\}$ and $\{\alpha^3, \alpha^6, \alpha^5\}$, since $\alpha^{12} = \alpha^5$. The minimal polynomials are $x$, $x + 1$, $x^3 + x + 1$ and $x^3 + x^2 + 1$. Their product is $x^8 - x$.
2. $\operatorname{Fr}$ fixes exactly the roots of $x^3 - x$, which are $0, 1, 2$. Since $\operatorname{Fr}(1 + i) = 1 + i^3 = 1 - i$, the minimal polynomial is $(x - 1 - i)(x - 1 + i) = x^2 - 2x + 2 = x^2 + x + 2$.
3. $\operatorname{Fr}$ has order 4 on $\mathbb{F}_{81}$. The fixed points of $\operatorname{Fr}^2$ are the roots of $x^9 - x$, the subfield $\mathbb{F}_9$.
:::

::: answer chk:ffld-irreducible
1. $N_2(6) = (2^6 - 2^3 - 2^2 + 2)/6 = 54/6 = 9$ and $N_3(4) = (3^4 - 3^2)/4 = 72/4 = 18$.
2. The degree 3 factors are $x^3 + x + 1$ and $x^3 + x^2 + 1$. By degree 1, 2, 3, 6 there are 2, 1, 2, 9 factors, and $2 \cdot 1 + 1 \cdot 2 + 2 \cdot 3 + 9 \cdot 6 = 64$.
3. Every proper divisor $m$ of $n$ divides $n/\ell$ for some prime $\ell$ dividing $n$. A factor of degree $m$ then divides $x^{p^{n/\ell}} - x$ too, so the gcd with $x^{p^{n/\ell}} - x$ already detects it.
:::

::: answer chk:ffld-lfsr
1. The states are $1000, 0100, 0010, 0001, 1100, 0110$. The last is $x + x^2$, which is $x^5$ modulo $x^4 + x + 1$.
2. $x^3 + x + 1$ is irreducible and $x$ generates $\mathbb{F}_8^\times$, so the period is 7. Next $x^3 + x^2 + x + 1 = (x + 1)^3$, and $x^4 + 1 = (x + 1)^4$ is the first $x^k + 1$ that it divides, so the period is 4.
3. $\texttt{80} = x^7$, and $x \cdot x^7 = x^8 = x^4 + x^3 + x + 1$, the byte $\texttt{1B}$. Next $\texttt{03} \cdot \texttt{03} = (x + 1)^2 = x^2 + 1$, the byte $\texttt{05}$.
:::

## Exercises

::: solution exr:ffld-f8-inverse
$\alpha^2 + \alpha + 1 = \alpha^5$, so its inverse is $\alpha^2$. As $100 = 14 \cdot 7 + 2$, $\alpha^{100} = \alpha^2$. For the square root, $b = \alpha^k$ needs $2k \equiv 1 \pmod 7$, so $k = 4$ and $b = \alpha^4 = \alpha^2 + \alpha$. Check: $(\alpha^2 + \alpha)^2 = \alpha^4 + \alpha^2 = \alpha$. There is only one square root, since squaring is the Frobenius map and is one-to-one.
:::

::: solution exr:ffld-f13-generator
Here $q - 1 = 12 = 2^2 \cdot 3$. By @prop:ffld-generators, test $2^6 = 64 = 12 \neq 1$ and $2^4 = 16 = 3 \neq 1$, so 2 is a generator. But $3^3 = 27 = 1$, so 3 has order 3. The generators are $2^k$ with $\gcd(k, 12) = 1$: $2^1 = 2$, $2^5 = 6$, $2^7 = 11$ and $2^{11} = 7$.
:::

::: solution exr:ffld-f64-subfields
The subfields of $\mathbb{F}_{64}$ are $\mathbb{F}_2, \mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{64}$, the diamond $\mathbb{F}_2, \mathbb{F}_4, \mathbb{F}_8, \mathbb{F}_{64}$ inside @fig:ffld-lattices. The subfields of $\mathbb{F}_{4096}$ are $\mathbb{F}_{2^m}$ for $m = 1, 2, 3, 4, 6, 12$, with inclusions $1 \to 2 \to 4 \to 12$, $1 \to 3 \to 6 \to 12$ and $2 \to 6$. An element of order $d$ lies in $\mathbb{F}_{2^m}$ exactly when $d$ divides $2^m - 1$. Since $7 \mid 2^m - 1$ exactly when $3 \mid m$, the elements of order 7 lie in $\mathbb{F}_8$ and $\mathbb{F}_{64}$. Since 2 has order 6 modulo 9, the elements of order 9 lie in $\mathbb{F}_{64}$ only.
:::

::: solution exr:ffld-frobenius-f27
The values at $0, 1, 2$ are $-1, -1, 5 = 2$, so there is no root, and a cubic with no root is irreducible. Then $\operatorname{Fr}(\beta) = \beta^3 = \beta + 1$ and $\operatorname{Fr}^2(\beta) = (\beta + 1)^3 = \beta^3 + 1 = \beta + 2$. The sum is $3\beta + 3 = 0$. This is no accident: by @prop:ffld-conjugates the three are the roots of $x^3 - x - 1$, and their sum is minus the coefficient of $x^2$.
:::

::: solution exr:ffld-f32-generators
The group $\mathbb{F}_{32}^\times$ has prime order 31. The order of an element divides 31, so every element other than 1 has order 31. That gives 30 generators. Since 5 is prime, the only proper subfield is $\mathbb{F}_2$. So each of the 30 elements outside $\mathbb{F}_2$ has degree 5 over $\mathbb{F}_2$, and by @prop:ffld-conjugates its orbit under $\operatorname{Fr}$ has 5 elements. The 30 elements fall into 6 orbits, one for each irreducible quintic, which agrees with $N_2(5) = (32 - 2)/5 = 6$. For any of them, the class of $x$ in $\mathbb{F}_2[x]/(f) \cong \mathbb{F}_{32}$ is not 0 or 1, so it is a generator, and $f$ is primitive. The test `TestExercises` counts the 30 generators.
:::

::: solution exr:ffld-discrete-log
The logarithms are $\operatorname{ind}_\alpha(\alpha^3 + \alpha + 1) = 7$, $\operatorname{ind}_\alpha(\alpha^3 + \alpha^2 + \alpha) = 11$ and $\operatorname{ind}_\alpha(\alpha^2 + 1) = 8$. So the quotient is $\alpha^{7 + 11 - 8} = \alpha^{10} = \alpha^2 + \alpha + 1$. Next $\alpha^3 + \alpha = \alpha^9$, and $b = \alpha^k$ needs $2k \equiv 9 \pmod{15}$, so $k = 12$ and $b = \alpha^3 + \alpha^2 + \alpha + 1$. Last, $(\alpha^7)^j = \alpha^9$ needs $7j \equiv 9 \pmod{15}$. Since $7 \cdot 13 = 91 \equiv 1$, $j = 9 \cdot 13 = 117 \equiv 12$. Check: $7 \cdot 12 = 84 \equiv 9 \pmod{15}$.
:::

::: solution exr:ffld-count-degree-six
By the Möbius formula, with $\mu(1) = 1$, $\mu(2) = \mu(3) = -1$, $\mu(6) = 1$ and $\mu(4) = \mu(12) = 0$,
$$ N_3(6) = \frac{3^6 - 3^3 - 3^2 + 3}{6} = \frac{696}{6} = 116 , \qquad N_2(12) = \frac{2^{12} - 2^6 - 2^4 + 2^2}{12} = \frac{4020}{12} = 335 . $$
The terms for $d = 4$ and $d = 12$ in the second sum drop out, since $\mu(4) = \mu(12) = 0$. They would carry $2^3$ and $2^1$.
:::

::: solution exr:ffld-sum-two-squares
If $q$ is even, the Frobenius map $a \mapsto a^2$ is onto, so $c = b^2 + 0^2$ for some $b$. If $q$ is odd, then $a^2 = b^2$ exactly when $b = \pm a$, and $a \neq -a$ for $a \neq 0$. So the squares $S$, including 0, number $1 + (q - 1)/2 = (q + 1)/2$. The set $c - S = \{c - b^2\}$ has $(q + 1)/2$ elements too. Together they have $q + 1 > q$ elements, so they meet: $a^2 = c - b^2$ for some $a, b$. The test `TestExercises` checks every element of $\mathbb{F}_9$.
:::

::: solution exr:ffld-x4-plus-1
For $p = 2$, $x^4 + 1 = (x + 1)^4$. Let $p$ be odd. Then $p^2 - 1 = (p - 1)(p + 1)$ is a product of two consecutive even numbers, one of them divisible by 4, so $8 \mid p^2 - 1$. The cyclic group $\mathbb{F}_{p^2}^\times$ then has an element $\zeta$ of order 8. Its power $\zeta^4$ has order 2, and $-1$ is the only element of order 2, so $\zeta^4 = -1$. So $\zeta$ is a root of $x^4 + 1$ that lies in $\mathbb{F}_{p^2}$, and its minimal polynomial over $\mathbb{F}_p$ has degree 1 or 2. It is a proper factor of $x^4 + 1$. The test `TestExercises` confirms this for $p \leq 23$.
:::

::: solution exr:ffld-lfsr-cycles
The step is $(s_0, s_1, s_2, s_3) \mapsto (s_3, s_0 + s_3, s_1 + s_3, s_2 + s_3)$. From $1000$ the states are $1000, 0100, 0010, 0001, 1111$, and then $1000$ again. So the period is 5, as $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$. The polynomial is irreducible, so by @prop:ffld-lfsr-period every nonzero state has period 5. The fifteen states fall into three cycles. The cycle of $1100$ is $1100, 0110, 0011, 1110, 0111$, and the third cycle is $1010, 0101, 1101, 1001, 1011$.
:::

::: solution exr:ffld-primitive-table
The test `TestPrimitiveTable` finds 1, 1, 2, 2, 6, 6, 18, 16 primitive polynomials for $n = 1, \dots, 8$, out of 2, 1, 2, 3, 6, 9, 18, 30 irreducible ones. These equal $\varphi(2^n - 1)/n$: for instance $\varphi(255)/8 = 128/8 = 16$ and $\varphi(63)/6 = 36/6 = 6$. The reason: a generator of $\mathbb{F}_{2^n}^\times$ lies in no proper subfield, so its minimal polynomial has degree $n$ and is primitive. Its $n$ conjugates have the same order, so each primitive polynomial accounts for $n$ of the $\varphi(2^n - 1)$ generators.
:::

::: solution exr:ffld-lean-generator
```lean
example : (3 : ZMod 7) ^ 6 = 1 ∧ (3 : ZMod 7) ^ 2 ≠ 1 ∧ (3 : ZMod 7) ^ 3 ≠ 1 := by
  decide
```
In `ZMod 7` the powers are $3^2 = 2$, $3^3 = 6$ and $3^6 = 1$, and `decide` evaluates them. Here $6 = 2 \cdot 3$, so $6/3 = 2$ and $6/2 = 3$ are the two exponents that part 3 of @prop:ffld-generators asks for.
:::

::: solution exr:ffld-wilson
Let $g$ be a generator. The product of the nonzero elements is $g^{0 + 1 + \dots + (q-2)} = g^{(q-1)(q-2)/2}$. If $q$ is odd, $h = g^{(q-1)/2}$ has $h^2 = 1$ and $h \neq 1$, so $h = -1$, and the product is $h^{q-2} = -1$, as $q - 2$ is odd. If $q$ is even, the product is $(g^{q-1})^{(q-2)/2} = 1 = -1$. For the sum, $0^k = 0$, and the other terms are the powers $(g^k)^j$ for $0 \leq j \leq q - 2$. Since $g^k \neq 1$, the geometric sum is $\bigl((g^k)^{q-1} - 1\bigr)/(g^k - 1) = 0$.
:::

::: solution exr:ffld-euler-criterion
Let $g$ be a generator and $a = g^j$. If $j$ is even, $a = (g^{j/2})^2$. If $a = (g^i)^2$, then $j \equiv 2i \pmod{q - 1}$, and $q - 1$ is even, so $j$ is even. So $a$ is a square exactly when $j$ is even, which holds for $(q - 1)/2$ of the exponents $0 \leq j < q - 1$. Next, $a^{(q-1)/2} = g^{j(q-1)/2}$ is 1 exactly when $q - 1$ divides $j(q-1)/2$, that is when $j$ is even. Last, $-1 = g^{(q-1)/2}$, as in @exr:ffld-wilson, so $-1$ is a square exactly when $(q - 1)/2$ is even, that is when $q \equiv 1 \pmod 4$.
:::

::: solution exr:ffld-intersection
Let $d = \gcd(m, n)$. The intersection $E$ is a subfield of $\mathbb{F}_{p^m}$ and of $\mathbb{F}_{p^n}$. By @thm:ffld-subfields it has $p^k$ elements with $k \mid m$ and $k \mid n$, so $k \mid d$. Conversely, if $a^{p^d} = a$, then applying this $m/d$ times gives $a^{p^m} = a$, and likewise $a^{p^n} = a$. So $\mathbb{F}_{p^d} = \{a : a^{p^d} = a\}$ lies in both, and $E = \mathbb{F}_{p^d}$. For the compositum $C$, let it have $p^c$ elements. It contains $\mathbb{F}_{p^m}$ and $\mathbb{F}_{p^n}$ as subfields, so $m \mid c$ and $n \mid c$, and then $e = \operatorname{lcm}(m, n)$ divides $c$. Since $e \mid N$, the subfield $\mathbb{F}_{p^e}$ exists and contains both, by the argument above. So $C = \mathbb{F}_{p^e}$.
:::

::: solution exr:ffld-trace
Each map $a \mapsto a^{q^i}$ is a power of $\operatorname{Fr}$, so it is additive. For $c \in \mathbb{F}_q$, $(ca)^{q^i} = c^{q^i}a^{q^i} = ca^{q^i}$. So $\operatorname{Tr}$ is $\mathbb{F}_q$-linear. Next,
$$ \operatorname{Tr}(a)^q = a^q + a^{q^2} + \dots + a^{q^n} = \operatorname{Tr}(a) , $$
since $a^{q^n} = a$. So $\operatorname{Tr}(a)$ is a root of $x^q - x$, and lies in $\mathbb{F}_q$. Last, $\operatorname{Tr}(a)$ is a polynomial in $a$ of degree $q^{n-1}$, so it has at most $q^{n-1} < q^n$ roots. The image is then a nonzero $\mathbb{F}_q$-subspace of $\mathbb{F}_q$, which is all of $\mathbb{F}_q$.
:::

::: solution exr:ffld-closure
If $K$ is finite, $g = 1 + \prod_{a \in K}(x - a)$ has degree $\lvert K\rvert \geq 2$ and $g(a) = 1$ for every $a \in K$. So $K$ is not algebraically closed.

Let $f$ be a nonconstant polynomial over $\Omega$. Its coefficients lie in some $\mathbb{F}_{Q}$ with $Q = p^{n!}$. Let $g$ be an irreducible factor of $f$ over $\mathbb{F}_Q$, of degree $d$. In the field $\mathbb{F}_Q[x]/(g)$, with $Q^d$ elements, the class of $x$ is a root of $x^{Q^d} - x$ by @prop:ffld-roots-xq. So $g$ divides $x^{Q^d} - x$. Let $m = n + d$. The product $(n + 1)(n + 2)\cdots(n + d)$ contains a multiple of $d$, so $n!\,d$ divides $m!$. By @thm:ffld-subfields, $\mathbb{F}_{p^{m!}}$ contains $Q^d = p^{n!d}$ roots of $x^{Q^d} - x$, so this polynomial splits there. Its factor $g$ then has a root in $\mathbb{F}_{p^{m!}} \subset \Omega$, and so does $f$.
:::

::: solution exr:ffld-galois-imaginaries
Since $F$ is irreducible, $\mathbb{F}_p[x]/(F)$ is a field, and the expressions are its elements, each written once. Its group of units has $N = p^\nu - 1$ elements, so $a^N = 1$ for $a \neq 0$ by Lagrange's theorem. For each $d \mid N$, let $\psi(d)$ be the number of elements of order $d$. If $\psi(d) > 0$, pick $a$ of order $d$. Its powers are $d$ distinct roots of $x^d - 1$, which has at most $d$ roots. So every element of order $d$ is a power of $a$, and $\psi(d) = \varphi(d)$. Hence $\psi(d) \leq \varphi(d)$ for all $d$. The cyclic group of order $N$ shows that $\sum_{d \mid N}\varphi(d) = N$, and $\sum_{d \mid N}\psi(d) = N$ too. So $\psi(d) = \varphi(d)$ for every $d$, and $\psi(N) = \varphi(N) \geq 1$.
:::

::: solution exr:ffld-moore
The field $K$ contains $\mathbb{F}_p$, and every nonzero element is a power of $g$, so $K = \mathbb{F}_p(g)$. Evaluation at $g$ gives $\mathbb{F}_p[x]/(m) \cong \mathbb{F}_p(g) = K$, and $\deg m = n$. Since $g^{p^n} = g$, the polynomial $m$ divides $x^{p^n} - x$. In $K'$, @prop:ffld-roots-xq gives $x^{p^n} - x = \prod_{b \in K'}(x - b)$. By unique factorization in $K'[x]$, the monic factor $m$ is a product of some of the $x - b$, so it has a root $b \in K'$. Then $x \mapsto b$ defines a ring map $\mathbb{F}_p[x]/(m) \to K'$. It is one-to-one, since its source is a field, and both sides have $p^n$ elements. So $K \cong \mathbb{F}_p[x]/(m) \cong K'$.
:::
