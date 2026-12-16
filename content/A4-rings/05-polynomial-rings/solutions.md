---
title: Solutions
---

## Check yourself

::: answer chk:pring-polynomials
1. In $\mathbb{Z}[x]$ the product is $2 + 9x + 7x^2 + 12x^3$, of degree $3$. In $(\mathbb{Z}/6)[x]$ it is $2 + 3x + x^2$, of degree $2$, since $12 = 0$ and $9 = 3$. In $(\mathbb{Z}/3)[x]$ it is $2 + x^2$, of degree $2$.
2. $1 + 3x$ is a unit: $(1 + 3x)(1 - 3x) = 1 - 9x^2 = 1$ in $(\mathbb{Z}/9)[x]$.
3. $x^2 - 2$ is in the kernel, since $(\sqrt 2)^2 - 2 = 0$. $x - 2$ is not, since $\sqrt 2 - 2 \neq 0$.
:::

::: answer chk:pring-division
1. $x^3 + 2x + 5 = (x - 2)(x^2 + 2x + 6) + 17$. The remainder is $f(2) = 8 + 4 + 5 = 17$, as @prop:pring-factor-theorem says.
2. $3x^3 + x = 3x(x^2 + 1) - 2x = 3x(x^2 + 1) + 2x$, so $q = 3x$ and $r = 2x$.
3. The roots are $2$, $4$, $8$ and $10$, since $4$, $16$, $64$ and $100$ are all $4$ modulo $12$. Then $x^2 - 4 = (x - 2)(x - 10) = (x - 4)(x - 8)$, since both products are $x^2 - 12x + 20 = x^2 + 8$ and $x^2 - 12x + 32 = x^2 + 8$ in $(\mathbb{Z}/12)[x]$, and $8 = -4$.
:::

::: answer chk:pring-several
1. $(x + y)^3 - (x - y)^3 = 6x^2 y + 2y^3$, of total degree $3$.
2. There are $10$: $x^3, y^3, z^3$, the six monomials $x^2 y, x^2 z, y^2 x, y^2 z, z^2 x, z^2 y$, and $xyz$.
3. $x^2 + xy = x(x + y)$ is in $(x, y)$. $1 + xy$ is not, since every element of $(x, y)$ has constant term $0$.
:::

::: answer chk:pring-content
1. $15x^3 - 25x + 10 = 5(3x^3 - 5x + 2)$, and $-8x^2 - 12 = -4(2x^2 + 3)$.
2. Multiply by $9$ to get $6x^2 + 4x - 18 = 2(3x^2 + 2x - 9)$. So $\tfrac23 x^2 + \tfrac49 x - 2 = \tfrac29 (3x^2 + 2x - 9)$.
3. In $\mathbb{Q}[x]$ every nonzero polynomial is primitive, since $2$ is a unit. In $\mathbb{Z}[x]$ it is not, since its content is $2$.
:::

::: answer chk:pring-gauss-lemma
1. The contents are $2$ and $5$, so the content of the product is $10$ by @prop:pring-content-product.
2. The roots of $8x^2 + 2x - 3$ are $\tfrac12$ and $-\tfrac34$, so $\tfrac14(8x^2 + 2x - 3) = (2x - 1)(x + \tfrac34)$. Multiply the second factor by $4$ to cancel the $\tfrac14$: $8x^2 + 2x - 3 = (2x - 1)(4x + 3)$.
3. In $\mathbb{Z}[x]$, $3x + 6 = 3(x + 2)$, and neither factor is a unit, so it is not irreducible. In $\mathbb{Q}[x]$ it has degree $1$, so it is irreducible.
:::

::: answer chk:pring-ufd
1. $6x^2 - 6 = 2 \cdot 3 \cdot (x - 1)(x + 1)$.
2. $3$ is irreducible (kind 1 of @prop:pring-irreducibles), and so is $3x + 1$ (kind 2). $3x = 3 \cdot x$ and $3x + 3 = 3(x + 1)$ are not.
3. As a polynomial in $y$ over $\mathbb{Q}[x]$, $x - y$ has the coefficients $x$ and $-1$, so it is primitive. It has degree $1$, so it is irreducible over $\mathbb{Q}(x)$, and so in $\mathbb{Q}[x][y]$ by @prop:pring-irreducible-over-fraction-field.
:::

::: answer chk:pring-rational-roots
1. The candidates are $\pm 1$ and $\pm \tfrac12$. Since $2x^3 + x^2 - 2x - 1 = (2x + 1)(x^2 - 1)$, the roots are $1$, $-1$ and $-\tfrac12$.
2. The polynomial is monic, so a rational root is an integer that divides $1$. The values at $1$ and $-1$ are $3$ and $-1$, so there is no rational root.
3. $\sqrt[3]{5}$ is a root of the monic polynomial $x^3 - 5$. A rational root would be an integer dividing $5$, and none of $\pm 1$, $\pm 5$ has cube $5$.
:::

## Exercises

::: solution exr:pring-degree-z6
1. $(2x + 1)(3x + 2) = 6x^2 + 7x + 2 = x + 2$, of degree $1 < 1 + 1$. $(3x^2 + 1)(2x + 3) = 6x^3 + 9x^2 + 2x + 3 = 3x^2 + 2x + 3$, of degree $2 < 2 + 1$.
2. $(2x)(3x) = 6x^2 = 0$. Also $(2x + 2)(3x + 3) = 6(x + 1)^2 = 0$.
3. The formula $\deg fg = \deg f + \deg g$ needs the product of the leading coefficients to be nonzero, so it needs a domain. In $\mathbb{Z}/6$, $2 \cdot 3 = 0$.
:::

::: solution exr:pring-divide-monic
1. $x^5 - 3x^3 + 2x + 7 = (x^2 + 2x - 1)(x^3 - 2x^2 + 2x - 6) + 16x + 1$. The product is $x^5 - 3x^3 - 14x + 6$, and adding $16x + 1$ gives the dividend.
2. $x^4 + 1 = (x^2 + 2)(x^2 + 3)$ in $(\mathbb{Z}/5)[x]$, with remainder $0$. So $x^4 + 1$ is reducible over $\mathbb{F}_5$, although it has no root there: $a^4 = 1$ for each $a \neq 0$ by Fermat's little theorem, so $a^4 + 1 = 2$, and $0^4 + 1 = 1$.
:::

::: solution exr:pring-content-compute
1. $18x^4 - 12x^2 + 30 = 6(3x^4 - 2x^2 + 5)$. $-14x^3 + 21x - 35 = -7(2x^3 - 3x + 5)$, with the sign chosen so that the primitive part has a positive leading coefficient. $20x^3 - 30x^2 + 45x = 5(4x^3 - 6x^2 + 9x)$.
2. Multiply by $12$ to get $9x^2 - 6x + 10$, which is primitive. So $\tfrac34 x^2 - \tfrac12 x + \tfrac56 = \tfrac1{12}(9x^2 - 6x + 10)$.
:::

::: solution exr:pring-rational-roots-find
For $2x^4 - x^3 - 8x^2 + x + 6$ the candidates are $\pm 1, \pm 2, \pm 3, \pm 6, \pm \tfrac12, \pm \tfrac32$. The roots are $1$, $-1$, $2$ and $-\tfrac32$, and
$$ 2x^4 - x^3 - 8x^2 + x + 6 = (x - 1)(x + 1)(x - 2)(2x + 3) . $$
For $3x^3 - x^2 + 3x - 1$ the candidates are $\pm 1, \pm \tfrac13$, and the only root is $\tfrac13$. Grouping gives $3x^3 - x^2 + 3x - 1 = (3x - 1)(x^2 + 1)$. The factor $x^2 + 1$ is primitive of degree $2$ with no rational root, so it is irreducible. All factors are primitive of degree $1$ or irreducible over $\mathbb{Q}$, so both factorizations are into irreducibles by @prop:pring-irreducibles.
:::

::: solution exr:pring-units-z4
1. $(1 + 2x)^2 = 1 + 4x + 4x^2 = 1$, so $1 + 2x$ is its own inverse.
2. Write $f = a_0 + n$ with $n = a_1 x + a_2 x^2$. All coefficients of $n^2$ are multiples of $4$, so $n^2 = 0$. Since $a_0^2 = 1$, $f = a_0(1 + m)$ with $m = a_0 n$ and $m^2 = 0$. Then $(1 + m)(1 - m) = 1$, so $f$ is a unit. There are $2 \cdot 2 \cdot 2 = 8$ such polynomials.
3. @prop:pring-units assumes that $R$ is a domain, and $\mathbb{Z}/4$ is not one, since $2 \cdot 2 = 0$.
:::

::: solution exr:pring-roots-z15
1. The roots are $1$, $4$, $11$ and $14$, since $1$, $16$, $121$ and $196$ are all $1$ modulo $15$. Then $x^2 - 1 = (x - 1)(x - 14) = (x - 4)(x - 11)$, since $x^2 - 15x + 44 = x^2 - 1$ in $(\mathbb{Z}/15)[x]$.
2. $15 \mid a^2 - 1$ exactly when $3 \mid a^2 - 1$ and $5 \mid a^2 - 1$, that is, when $a \equiv \pm 1 \pmod 3$ and $a \equiv \pm 1 \pmod 5$. The four choices of signs give the four roots: $1$ is $(1, 1)$, $4$ is $(1, -1)$, $11$ is $(-1, 1)$ and $14$ is $(-1, -1)$.
3. $\mathbb{Z}/15$ is not a domain, since $3 \cdot 5 = 0$.
:::

::: solution exr:pring-content-product
1. $fg = 36x^3 + 78x^2 + 54x + 12$, with content $6 = 2 \cdot 3 = \operatorname{cont}(f) \operatorname{cont}(g)$.
2. By @prop:pring-content-product, $\operatorname{cont}(f) \operatorname{cont}(g) \sim \operatorname{cont}(fg)$, which is a unit. A divisor of a unit is a unit, so both contents are units.
3. Let $p$ be a prime, let $m = \deg g$, and let $i$ be the least index with $p \nmid a_i$. The coefficient of $x^{i + m}$ in $fg$ is $\sum_k a_k b_{i + m - k}$. The terms with $k < i$ are divisible by $p$, the terms with $k > i$ are $0$, since $b_j = 0$ for $j > m$, and the term with $k = i$ is $a_i b_m = a_i$. So $p$ does not divide this coefficient.
:::

::: solution exr:pring-x4-plus-1
1. The polynomial is monic, so a rational root is $\pm 1$, and $(\pm 1)^4 + 1 = 2$.
2. By part 1, there is no factor of degree $1$ or $3$. If $x^4 + 1 = GH$ in $\mathbb{Q}[x]$ with two factors of degree $2$, part 1 of @prop:pring-irreducible-over-fraction-field gives $x^4 + 1 = gh$ in $\mathbb{Z}[x]$ with $\deg g = \deg h = 2$. The leading coefficients multiply to $1$, so they are both $1$ or both $-1$. In the second case replace $g$ and $h$ by $-g$ and $-h$.
3. Then $bd = 1$, $a + c = 0$, $b + d + ac = 0$ and $ad + bc = 0$. So $b = d = \pm 1$, $c = -a$, and $a^2 = b + d = \pm 2$. No integer has square $2$ or $-2$. So $x^4 + 1$ is irreducible in $\mathbb{Q}[x]$, and, being primitive, in $\mathbb{Z}[x]$ too.
:::

::: solution exr:pring-two-x
1. An element $2g + xh$ has the constant term $2g(0)$, which is even. Conversely, if $f$ has constant term $2c$, then $f = 2c + x \cdot \tfrac{f - 2c}{x}$, and $\tfrac{f - 2c}{x}$ lies in $\mathbb{Z}[x]$.
2. Let $(2, x) = (d)$. Then $d \mid 2$, so $\deg d = 0$ and $d \in \{\pm 1, \pm 2\}$. If $d = \pm 1$, then $1 \in (2, x)$, against part 1. If $d = \pm 2$, then $2 \mid x$, which is false.
3. The map $f \mapsto f(0) \bmod 2$ is a homomorphism of $\mathbb{Z}[x]$ onto $\mathbb{F}_2$, and by part 1 its kernel is $(2, x)$. By @thm:rquo-first-isomorphism, $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$, a field, so $(2, x)$ is maximal (@thm:rquo-prime-maximal).
:::

::: solution exr:pring-evaluation-kernel
1. Divide by the monic $x - 3$: $f = (x - 3)q + f(3)$. So $f(3) = 0$ exactly when $x - 3$ divides $f$, and the kernel is $(x - 3)$. The image is $\mathbb{Z}$, not a field.
2. Divide by $x^2 + 1$: $f = (x^2 + 1)q + a + bx$ with $a, b \in \mathbb{Z}$, and $f(i) = a + bi$. This is $0$ exactly when $a = b = 0$, so the kernel is $(x^2 + 1)$. The image is $\mathbb{Z}[i]$, not a field, since $2$ has no inverse.
3. Divide by $x^2 - 2$: $f(\sqrt 2) = a + b\sqrt 2$ with $a, b \in \mathbb{Q}$. If $b \neq 0$, then $\sqrt 2 = -a/b$ is rational, which is false. So $f(\sqrt 2) = 0$ exactly when $a = b = 0$, and the kernel is $(x^2 - 2)$. The image $\{a + b\sqrt 2\}$ is a field, since $x^2 - 2$ is irreducible over $\mathbb{Q}$, so the kernel is maximal (@cor:ufd-polynomial-field).
:::

::: solution exr:pring-gauss-proof
The coefficient of $x^{i + j}$ in $fg$ is $\sum_k a_k b_{i + j - k}$. For $k < i$, $p \mid a_k$. For $k > i$, the index $i + j - k$ is less than $j$, so $p \mid b_{i + j - k}$. The remaining term is $a_i b_j$, and $p \nmid a_i b_j$ by Euclid's lemma, since $p$ is prime. So $p$ does not divide the sum. The proof uses that $p$ is a prime element. The proof in @sec:pring-gauss-lemma uses the same property in the form that $\mathbb{Z}/(p)$ is a domain. The argument above is the proof that $(\mathbb{Z}/(p))[x]$ is a domain, read with the lowest terms in place of the leading terms.
:::

::: solution exr:pring-ufd-proof
1. Gauss's lemma enters in three places. @prop:pring-content-product shows that a prime constant is prime in $\mathbb{Z}[x]$. @lem:pring-divides-primitive brings a division in $\mathbb{Q}[x]$ down to $\mathbb{Z}[x]$. @prop:pring-irreducible-over-fraction-field matches the irreducible elements of $\mathbb{Z}[x]$ of positive degree with those of $\mathbb{Q}[x]$. The existence of factorizations uses only the degree and the content.
2. As a polynomial in $y$ over $R = F[x]$, $y^2 - x^3$ is monic, so primitive. It has degree $2$ in $y$, so it is reducible over $K = F(x)$ only if it has a root $r$ in $K$. By @cor:pring-rational-roots, $r \in F[x]$, and $r^2 = x^3$ gives $2 \deg r = 3$, which is impossible. So $y^2 - x^3$ is irreducible over $K$, and in $F[x][y]$ by @prop:pring-irreducible-over-fraction-field.
3. $x^3 y - x y^3 = xy(x^2 - y^2) = x \cdot y \cdot (x - y)(x + y)$. Each factor has total degree $1$, so in a factorization one factor has total degree $0$, a nonzero constant, which is a unit. So each factor is irreducible.
:::

::: solution exr:pring-pid-field
1. The map $f \mapsto f(0)$ is a homomorphism of $R[x]$ onto $R$. Division by the monic $x$ gives $f = xq + f(0)$, so its kernel is $(x)$, and @thm:rquo-first-isomorphism gives $R[x]/(x) \cong R$.
2. Since $R$ is a domain, $(x)$ is a prime ideal (@thm:rquo-prime-maximal), so $x$ is a prime element (@prop:ufd-prime-ideal), and so irreducible. In a PID, @prop:ufd-pid-irreducible-maximal says that $(x)$ is maximal. So $R \cong R[x]/(x)$ is a field.
3. If $R$ is a field, $R[x]$ is a PID by @cor:ufd-polynomial-field. Part 2 gives the converse.
4. Take $(a, x)$. Let $(a, x) = (d)$. Then $d \mid a$, so $\deg d = 0$ and $d \in R$. Also $d \mid x$, so $x = d h$, and comparing leading coefficients shows that $d$ is a unit. So $1 \in (a, x)$, say $1 = ag + xh$. The constant terms give $1 = a g(0)$, so $a$ is a unit, against the choice of $a$.
:::

::: solution exr:pring-nilpotent-units
1. Let $a^N = 0$. Then $(1 + a)(1 - a + a^2 - \cdots + (-a)^{N - 1}) = 1 - (-a)^N = 1$.
2. In a commutative ring, a sum of nilpotent elements is nilpotent: if $u^s = 0$ and $v^t = 0$, every term of $(u + v)^{s + t}$ by the binomial theorem contains $u^s$ or $v^t$. So $h = a_1 x + \dots + a_n x^n$ is nilpotent in $R[x]$. Then $f = a_0(1 + a_0^{-1} h)$, and $a_0^{-1} h$ is nilpotent, so $f$ is a unit by part 1.
3. Let $g = b_0 + \dots + b_m x^m$ with $fg = 1$, and let $n \geq 1$. The constant terms give $a_0 b_0 = 1$. For $0 \leq r \leq m$, the coefficient of $x^{n + m - r}$ in $fg$ is $0$, since $n + m - r \geq n \geq 1$:
$$ a_n b_{m - r} + a_{n - 1} b_{m - r + 1} + \dots + a_{n - r} b_m = 0 , $$
with $a_k = 0$ for $k < 0$. Multiply by $a_n^r$. By induction each term $a_n^r b_{m - s}$ with $s < r$ is $a_n^{r - s - 1} (a_n^{s + 1} b_{m - s}) = 0$. So $a_n^{r + 1} b_{m - r} = 0$. For $r = m$ this is $a_n^{m + 1} b_0 = 0$, and $b_0$ is a unit, so $a_n^{m + 1} = 0$. Then $f - a_n x^n$ is a unit plus a nilpotent element, so a unit, of degree less than $n$. By induction on $n$, its coefficients $a_1, \dots, a_{n - 1}$ are nilpotent.
4. In $\mathbb{Z}/4$ the units are $1$ and $3$, and the nilpotent elements are $0$ and $2$. This gives the units of @exr:pring-units-z4.
:::

::: solution exr:pring-gauss-art42
1. Let $f$ and $g$ be monic in $\mathbb{Q}[x]$ with $fg \in \mathbb{Z}[x]$. Write $f = c f_1$ and $g = d g_1$ with $c, d \in \mathbb{Q}$ and $f_1$, $g_1$ primitive in $\mathbb{Z}[x]$ (@prop:pring-content-fraction). Then $fg = cd \, f_1 g_1$, and $f_1 g_1$ is primitive by @thm:pring-gauss-lemma. Also $fg$ is monic, so it is primitive. The uniqueness in @prop:pring-content-fraction gives $cd = \pm 1$. Let $\alpha$ and $\beta$ be the leading coefficients of $f_1$ and $g_1$. Then $c \alpha = 1$ and $d \beta = 1$, so $\alpha \beta = \pm 1$. Both are then $\pm 1$, so $c = \pm 1$ and $d = \pm 1$, and $f = \pm f_1$ and $g = \pm g_1$ lie in $\mathbb{Z}[x]$.
2. Let $f$ be monic in $\mathbb{Z}[x]$ with $f = GH$ in $\mathbb{Q}[x]$. Divide $G$ by its leading coefficient and multiply $H$ by it, so that $G$ and $H$ are monic. Gauss's statement gives $G, H \in \mathbb{Z}[x]$. This is part 1 of @prop:pring-irreducible-over-fraction-field for monic $f$, and part 2 follows from it as in the text. For a primitive $f$ that is not monic, the statement of Gauss does not apply directly, and the content is needed.
3. In outline, Gauss takes a prime $p$ that divides a denominator, and the highest powers of $p$ in the denominators of each factor. He then finds a coefficient of the product whose denominator keeps the product of these two powers. After clearing the denominators, this is the least index argument of @exr:pring-gauss-proof.
:::

::: solution exr:pring-lagrange
1. Gauss divides the congruence by $x - a$ for a root $a$, and shows that each other root $b$ is a root of the quotient, since $(b - a) q(b) \equiv 0$ and $p \nmid b - a$ give $p \mid q(b)$. This is the proof of @thm:pring-roots, with the domain $\mathbb{F}_p$ written as congruences.
2. Divide @eq:pring-fermat-product by $x$: $x^{p - 1} - 1 = \prod_{a \neq 0} (x - a)$ in $\mathbb{F}_p[x]$. The constant terms give $-1 = (-1)^{p - 1} (p - 1)!$. For odd $p$, $(-1)^{p - 1} = 1$, so $(p - 1)! \equiv -1 \pmod p$. For $p = 2$, $1! = 1 \equiv -1 \pmod 2$.
3. The polynomial $x^2 - 1$ has the four roots $1, 3, 5, 7$ modulo $8$ and the four roots $1, 4, 11, 14$ modulo $15$. The step that breaks is the cancellation: modulo $8$, $(3 - 1)(3 + 1) = 8 \equiv 0$, but neither $2$ nor $4$ is $0$.
:::

::: solution exr:pring-content-compute-go
1. Build the pairs with `New` and random coefficients, multiply with `Mul`, and compare `Content` of the product with the product of the two contents. The test `TestGaussLemma` of the package does this, and the check holds in every case.
2. In a run with 200000 polynomials for each $N$, the fractions of primitive polynomials were about $0.958$ for $N = 10$, $0.963$ for $N = 100$ and $0.964$ for $N = 1000$. For small $N$ the coefficients are more often small and share a factor, and the fraction tends to the limit as $N$ grows.
3. The roots are $\tfrac{k + 1}{k}$ for $k = 1, \dots, 8$, that is, $\tfrac98, \tfrac87, \dots, \tfrac32, 2$. Here $a_0 = 9!$ has $160$ positive divisors and $a_8 = 8!$ has $96$, so the search tests at most $2 \cdot 160 \cdot 96 = 30720$ fractions, and fewer after the gcd test.
:::
