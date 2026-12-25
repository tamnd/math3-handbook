---
title: Symmetric polynomials
---

Let $\alpha$ and $\beta$ be the roots of $x^2 + bx + c$. S15 showed that $\alpha + \beta = -b$ and $\alpha\beta = c$ ([[vieta-formulas|Vieta's formulas]], @thm:vieta-formulas). It also showed that every [[symmetric-expression|symmetric expression]] in $\alpha$ and $\beta$, such as $\alpha^2 + \beta^2 = b^2 - 2c$, can be computed from $b$ and $c$ (@prop:vieta-symmetric). Lagrange saw that the same holds for any number of roots, and he made it the starting point of his study of equations. Since a K-automorphism permutes the roots, an expression that does not change under any permutation of the roots is a natural candidate for an element of $K$. This section proves that it is one.

## Symmetric and elementary symmetric polynomials

Let $R$ be a commutative ring and $R[x_1, \dots, x_n]$ the ring of polynomials in $n$ variables (A4, @sec:pring-several). A permutation $\pi \in S_n$ acts on it by permuting the variables:
$$ (\pi p)(x_1, \dots, x_n) = p(x_{\pi(1)}, \dots, x_{\pi(n)}) . $$

::: definition def:splf-symmetric (Symmetric polynomials)
A polynomial $p \in R[x_1, \dots, x_n]$ is a **symmetric polynomial** when $\pi p = p$ for every $\pi \in S_n$. The **elementary symmetric polynomials** are
$$ e_k = \sum_{i_1 < i_2 < \dots < i_k} x_{i_1}x_{i_2}\cdots x_{i_k}, \qquad k = 1, \dots, n , $$
with $e_0 = 1$ and $e_k = 0$ for $k > n$. The **power sums** are $p_k = x_1^k + x_2^k + \dots + x_n^k$ for $k \geq 1$.
:::

::: lean def:splf-symmetric
:::

For $n = 3$, with variables $x, y, z$:
$$ e_1 = x + y + z, \qquad e_2 = xy + xz + yz, \qquad e_3 = xyz . $$
Sums and products of symmetric polynomials are symmetric, so the symmetric polynomials form a subring. It contains every polynomial in $e_1, \dots, e_n$. The elementary symmetric polynomials are the coefficients of the polynomial with roots $x_1, \dots, x_n$. Expanding the product gives
$$ (t - x_1)(t - x_2)\cdots(t - x_n) = t^n - e_1t^{n-1} + e_2t^{n-2} - \dots + (-1)^n e_n , $$ {#eq:splf-vieta}
since the coefficient of $t^{n-k}$ collects one product of $k$ of the $x_i$ for each choice of $k$ factors. This is Vieta's formula for $n$ roots. For a monic $f = x^n + a_{n-1}x^{n-1} + \dots + a_0$ that splits as $\prod(x - \alpha_i)$, it says that $e_k(\alpha_1, \dots, \alpha_n) = (-1)^k a_{n-k}$.

## The fundamental theorem

The proof orders the monomials. Write $x^a = x_1^{a_1}\cdots x_n^{a_n}$ for $a = (a_1, \dots, a_n)$. Order the exponents lexicographically: $a > b$ when the first nonzero entry of $a - b$ is positive. So $x^3 > x^2y^5 > x^2y > xyz$. This is a total order, and it respects products: if $a > b$ then $a + c > b + c$. The leading term of a nonzero $p$ is its term $c\,x^a$ with the largest $a$. The leading term of a product is the product of the leading terms. This needs the product of the leading coefficients to be nonzero, which holds when $R$ is a domain, or when one of them is 1.

Two facts about leading terms drive the proof.

1. If $p$ is symmetric with leading term $c\,x^a$, then $a_1 \geq a_2 \geq \dots \geq a_n$. Indeed, if $a_i < a_{i+1}$, then swapping $x_i$ and $x_{i+1}$ gives the term $c\,x^{a'}$ of $p$ with $a_i$ and $a_{i+1}$ swapped. Then $a' > a$, which contradicts the choice of $a$.
2. The leading term of $e_k$ is $x_1x_2\cdots x_k$. So the leading term of $e_1^{b_1}e_2^{b_2}\cdots e_n^{b_n}$ is
$$ x_1^{b_1 + b_2 + \dots + b_n}\, x_2^{b_2 + \dots + b_n} \cdots x_n^{b_n} . $$

Given $a_1 \geq \dots \geq a_n$, the choice $b_i = a_i - a_{i+1}$ (with $a_{n+1} = 0$) makes this leading term $x^a$. So subtracting $c\,e_1^{b_1}\cdots e_n^{b_n}$ from $p$ removes its leading term.

::: theorem thm:splf-symmetric-fundamental (The fundamental theorem on symmetric polynomials)
Every symmetric polynomial $p \in R[x_1, \dots, x_n]$ is a polynomial in $e_1, \dots, e_n$ with coefficients in $R$: there is $q \in R[y_1, \dots, y_n]$ with $p = q(e_1, \dots, e_n)$. The polynomial $q$ is unique.
:::

::: proof
Existence. Let $p \neq 0$ be symmetric of total degree $d$, with leading term $c\,x^a$. By fact 1, $a_1 \geq \dots \geq a_n$. With $b_i = a_i - a_{i+1}$, put $p' = p - c\,e_1^{b_1}\cdots e_n^{b_n}$. By fact 2, $p'$ has no term $x^a$, so it is zero or its leading exponent is smaller than $a$. It is symmetric, and its total degree is at most $d$, since $e_1^{b_1}\cdots e_n^{b_n}$ is homogeneous of degree $b_1 + 2b_2 + \dots + nb_n = a_1 + \dots + a_n \le d$. There are finitely many exponents of total degree at most $d$, so repeating the step reaches 0 after finitely many steps. Adding up the subtracted terms writes $p$ as a polynomial in the $e_k$.

Uniqueness. It is enough to show that $q(e_1, \dots, e_n) \neq 0$ for $q \neq 0$. Let $q = \sum c_b\,y^b$. By fact 2, $b \mapsto (b_1 + \dots + b_n, b_2 + \dots + b_n, \dots, b_n)$ is the leading exponent of $e^b = e_1^{b_1}\cdots e_n^{b_n}$, and this map is injective. So the products $e^b$ with $c_b \neq 0$ have distinct leading exponents. The largest of them occurs in only one $e^b$, with coefficient $c_b \neq 0$, and no other term cancels it.
:::

::: lean thm:splf-symmetric-fundamental
:::

The proof is an algorithm. @fig:splf-symmetric-reduction runs it on $x^3 + y^3 + z^3$.

::: algorithm alg:splf-symmetric-reduce (A symmetric polynomial in the elementary ones)
1. set $q = 0$
2. while $p \neq 0$
3. | let $c\,x^a$ be the leading term of $p$, with $a_1 \geq \dots \geq a_n$
4. | set $b_i = a_i - a_{i+1}$ for $i = 1, \dots, n$, with $a_{n+1} = 0$
5. | add $c\,y_1^{b_1}\cdots y_n^{b_n}$ to $q$, and subtract $c\,e_1^{b_1}\cdots e_n^{b_n}$ from $p$
6. return $q$
:::

::: example ex:splf-sum-cubes (The sum of three cubes)
Let $p = x^3 + y^3 + z^3$. Its leading term is $x^3$, with $a = (3, 0, 0)$ and $b = (3, 0, 0)$. Since $e_1^3 = p + 3\sum x^2y + 6xyz$, where $\sum x^2y$ is the sum of the six terms $x^2y, x^2z, y^2x, y^2z, z^2x, z^2y$,
$$ p - e_1^3 = -3\textstyle\sum x^2y - 6xyz . $$
Its leading term is $-3x^2y$, with $a = (2, 1, 0)$ and $b = (1, 1, 0)$. Since $e_1e_2 = \sum x^2y + 3xyz$,
$$ p - e_1^3 + 3e_1e_2 = 3xyz = 3e_3 . $$
So $x^3 + y^3 + z^3 = e_1^3 - 3e_1e_2 + 3e_3$.
:::

::: figure fig:splf-symmetric-reduction {fig=a5-splf-symmetric-reduction width=0.95}
The leading-term algorithm on $x^3 + y^3 + z^3$. The exponents $(a_1, a_2, a_3)$ of degree 3 with $a_1 \geq a_2 \geq a_3$ are listed in lexicographic order from left to right: $(3,0,0)$, $(2,1,0)$, $(1,1,1)$. Each step removes the leading term, and the next leading term is smaller. The three steps subtract $e_1^3$, $-3e_1e_2$ and $3e_3$.
:::

The function `Reduce` of the package `symmetric` runs the algorithm with exact rational coefficients, and records each step.

```go file=examples/A5/symmetric/symmetric.go region=reduce
for !p.IsZero() {
    a, c := Lead(p) // a_1 >= a_2 >= ... >= a_n, since p is symmetric
    b := make([]int, n)
    term := Monomial(c, make([]int, n))
    for i := 0; i < n; i++ {
        b[i] = a[i]
        if i+1 < n {
            b[i] -= a[i+1]
        }
        term = Mul(term, Pow(es[i], b[i]))
    }
    out.add(b, c)
    steps = append(steps, Step{Lead: a, Coeff: new(big.Rat).Set(c), Exps: b})
    p = Add(p, big.NewRat(-1, 1), term) // the leading term cancels
}
```

The theorem has the consequence that Lagrange used.

::: corollary cor:splf-symmetric-roots (Symmetric functions of the roots) {lean="none: the proof is long and is left to a later pass"}
Let $f \in K[x]$ be monic of degree $n$, and let it split over $L$ as $\prod(x - \alpha_i)$. If $p \in K[x_1, \dots, x_n]$ is symmetric, then $p(\alpha_1, \dots, \alpha_n) \in K$.
:::

::: proof
Write $p = q(e_1, \dots, e_n)$ with $q$ over $K$ by @thm:splf-symmetric-fundamental. By @eq:splf-vieta, each $e_k(\alpha_1, \dots, \alpha_n) = (-1)^k a_{n-k}$ lies in $K$, so $p(\alpha_1, \dots, \alpha_n) = q(-a_{n-1}, a_{n-2}, \dots)$ lies in $K$.
:::

For example, the roots of $x^3 - 2$ have $e_1 = e_2 = 0$ and $e_3 = 2$. So the sum of their cubes is $0 - 0 + 3 \cdot 2 = 6$, which also follows from $\alpha^3 = 2$ for each root.

## Newton's identities

The power sums are symmetric, so each $p_k$ is a polynomial in the $e_i$. Newton found a recursion for them, now called **Newton's identities**, that avoids the general algorithm.

::: proposition prop:splf-newton-identities (Newton's identities)
In $R[x_1, \dots, x_n]$, for every $m \geq 1$,
$$ p_m - e_1p_{m-1} + e_2p_{m-2} - \dots + (-1)^{m-1}e_{m-1}p_1 + (-1)^m m\,e_m = 0 , $$
with $e_k = 0$ for $k > n$.
:::

::: proof
Let $E(t) = \prod_{i=1}^n (1 - x_it)$. Expanding the product as for @eq:splf-vieta gives $E(t) = \sum_{k=0}^n (-1)^k e_k t^k$. Its derivative in $t$ is
$$ -E'(t) = \sum_{i=1}^n x_i \prod_{j \neq i}(1 - x_jt) . $$
Fix $m$, and compute modulo $t^{m+1}$. Since $(1 - x_it)(1 + x_it + \dots + x_i^m t^m) = 1 - x_i^{m+1}t^{m+1}$,
$$ \prod_{j \neq i}(1 - x_jt) \equiv E(t)\,(1 + x_it + \dots + x_i^mt^m) \pmod{t^{m+1}} . $$
Multiply by $x_it$ and sum over $i$. This gives
$$ -tE'(t) \equiv E(t)\,(p_1t + p_2t^2 + \dots + p_mt^m) \pmod{t^{m+1}} . $$
The coefficient of $t^m$ on the left is $-m(-1)^m e_m$. On the right it is $\sum_{k=0}^{m-1}(-1)^k e_k p_{m-k}$. Moving everything to one side gives the identity.
:::

::: lean prop:splf-newton-identities
:::

The cases $m = 1, 2, 3$ read
$$ p_1 = e_1, \qquad p_2 = e_1p_1 - 2e_2 = e_1^2 - 2e_2, \qquad p_3 = e_1p_2 - e_2p_1 + 3e_3 = e_1^3 - 3e_1e_2 + 3e_3 . $$
The last agrees with @ex:splf-sum-cubes. For $m > n$ the last term is 0, and each $p_m$ is a combination of the $n$ previous ones. Read the other way, the identities give $e_m$ from $p_1, \dots, p_m$ when we can divide by $m$ in $R$, as in $\mathbb{Q}$.

::: algorithm alg:splf-newton (Power sums from the elementary symmetric polynomials)
1. set $p_0 = n$
2. for $m = 1, 2, \dots, k$
3. | set $p_m = \sum_{i=1}^{m-1} (-1)^{i-1}e_ip_{m-i} + (-1)^{m-1}m\,e_m$, with $e_i = 0$ for $i > n$
4. return $p_1, \dots, p_k$
:::

The function `PowerSums` takes numbers $e_1, \dots, e_n$, the coefficients of a polynomial with signs as in @eq:splf-vieta, and returns the power sums of its roots without finding the roots.

```go file=examples/A5/symmetric/symmetric.go region=newton
for m := 1; m <= k; m++ {
    s := new(big.Rat)
    for i := 1; i <= m && i <= n; i++ {
        t := new(big.Rat)
        if i == m {
            t.Mul(big.NewRat(int64(m), 1), e[i])
        } else {
            t.Mul(e[i], p[m-i])
        }
        if i%2 == 0 {
            t.Neg(t)
        }
        s.Add(s, t)
    }
    p[m] = s
}
```

::: example ex:splf-newton-123 (Power sums of 1, 2, 3)
The roots $1, 2, 3$ of $(x - 1)(x - 2)(x - 3) = x^3 - 6x^2 + 11x - 6$ have $e_1 = 6$, $e_2 = 11$ and $e_3 = 6$. Newton's identities give
$$ p_1 = 6, \quad p_2 = 36 - 22 = 14, \quad p_3 = 84 - 66 + 18 = 36, \quad p_4 = 216 - 154 + 36 = 98 . $$
Directly, $1 + 4 + 9 = 14$, $1 + 8 + 27 = 36$ and $1 + 16 + 81 = 98$. The function `Elementaries` runs the identities backwards and recovers $6, 11, 6$ from $6, 14, 36$.
:::

## The resultant

A symmetric function of the roots of two polynomials tells whether they have a common root, and finds a polynomial for $\alpha + \beta$.

::: definition def:splf-resultant (Resultant)
Let $f = a\prod_{i=1}^m(x - \alpha_i)$ and $g = b\prod_{j=1}^n(x - \beta_j)$ have degrees $m, n \geq 1$, with all roots in a field $L \supseteq K$. The **resultant** of $f$ and $g$ is
$$ \operatorname{Res}(f, g) = a^n\prod_{i=1}^m g(\alpha_i) = a^nb^m\prod_{i=1}^m\prod_{j=1}^n(\alpha_i - \beta_j) . $$
:::

::: lean def:splf-resultant
:::

The product $\prod_i g(\alpha_i)$ is a symmetric polynomial in the $\alpha_i$ with coefficients in $K$. So $\operatorname{Res}(f, g)$ lies in $K$, by @cor:splf-symmetric-roots applied to $f/a$. It is 0 exactly when some $\alpha_i$ equals some $\beta_j$, that is, when $f$ and $g$ have a common root. For example $\operatorname{Res}((x - 1)(x - 2), x^2 + 1) = g(1)g(2) = 2 \cdot 5 = 10$.

The resultant can be computed without the roots. The Sylvester matrix of $f = \sum_0^m a_ix^i$ and $g = \sum_0^n b_jx^j$ is a square matrix of size $m + n$. Its first $n$ rows hold the coefficients $a_m, \dots, a_0$ of $f$, each row shifted one place to the right of the one above. Its last $m$ rows hold $b_n, \dots, b_0$ in the same way. For $m = n = 2$:
$$ S(f, g) = \begin{pmatrix} a_2 & a_1 & a_0 & 0 \\ 0 & a_2 & a_1 & a_0 \\ b_2 & b_1 & b_0 & 0 \\ 0 & b_2 & b_1 & b_0 \end{pmatrix} . $$
Then $\operatorname{Res}(f, g) = \det S(f, g)$ (@exr:splf-sylvester). So the resultant is a polynomial in the coefficients of $f$ and $g$ with integer coefficients, and it makes sense when the coefficients lie in a ring such as $K[y]$.

::: proposition prop:splf-resultant-sum (A polynomial for the sum of two roots) {lean="none: the product formula for the resultant of f(x) and g(y - x) is long and left to a later pass"}
Let $f, g \in K[x]$ be monic of degrees $m$ and $n$, with roots $\alpha_1, \dots, \alpha_m$ and $\beta_1, \dots, \beta_n$. Then
$$ h(y) = \operatorname{Res}_x\bigl(f(x), g(y - x)\bigr) = \prod_{i=1}^m\prod_{j=1}^n(y - \alpha_i - \beta_j) . $$
It is a monic polynomial in $K[y]$ of degree $mn$, and each sum $\alpha_i + \beta_j$ is a root of it.
:::

::: proof
Work in the field $L(y)$ of rational functions over a field $L$ in which $f$ and $g$ split. As a polynomial in $x$, $G(x) = g(y - x)$ has degree $n$ and the roots $y - \beta_j$. Since $f$ is monic, the definition gives
$$ \operatorname{Res}_x(f, G) = \prod_{i=1}^m G(\alpha_i) = \prod_{i=1}^m g(y - \alpha_i) = \prod_{i=1}^m\prod_{j=1}^n(y - \alpha_i - \beta_j) . $$
The right side is monic of degree $mn$ in $y$. Its coefficients are polynomials over $K$ in the $\alpha_i$ and $\beta_j$, symmetric in each set separately. Use @thm:splf-symmetric-fundamental once for the $\beta_j$, with coefficients in $K[x_1, \dots, x_m]$. By uniqueness the result is still symmetric in the $x_i$, so the theorem applies once more, to the $\alpha_i$. Then each coefficient is a polynomial over $K$ in the coefficients of $f$ and $g$, so it lies in $K$.
:::

::: example ex:splf-resultant-sqrt23 (A polynomial for √2 + √3)
Take $f = x^2 - 2$ and $g = x^2 - 3$. Then
$$ h(y) = \prod_{\pm, \pm}(y \mp \sqrt 2 \mp \sqrt 3) = \bigl((y - \sqrt 2)^2 - 3\bigr)\bigl((y + \sqrt 2)^2 - 3\bigr) = (y^2 - 1)^2 - 8y^2 = y^4 - 10y^2 + 1 , $$
the minimal polynomial of $\sqrt 2 + \sqrt 3$ from @ex:fext-minpoly-examples. The Sylvester determinant gives the same polynomial with no square roots in sight.
:::

The function `ResultantY` computes $\operatorname{Res}_x(f(x), g(x, y))$ as a polynomial in $y$. Its degree in $y$ is at most $D = \deg f \cdot \deg_y g$. So the function evaluates the Sylvester determinant at $y = 0, 1, \dots, D$ over $\mathbb{Q}$, and interpolates.

::: algorithm alg:splf-resultant (The resultant over Q[y] by evaluation)
1. set $D = \deg f \cdot \deg_y g$
2. for $k = 0, 1, \dots, D$
3. | form $g(x, k) \in \mathbb{Q}[x]$, and stop if its degree in $x$ drops
4. | compute $r_k = \det S(f, g(x, k))$ by Gaussian elimination
5. return the polynomial of degree at most $D$ through the points $(k, r_k)$
:::

```go file=examples/A5/symmetric/symmetric.go region=resultant
for k := 0; k <= d; k++ {
    y := big.NewRat(int64(k), 1)
    gy := g.at(y)
    if gy.Degree() != n {
        return nil, fmt.Errorf("symmetric: the degree of g in x drops at y = %d", k)
    }
    xs = append(xs, y)
    vs = append(vs, Resultant(f, gy))
}
```

@exr:splf-resultant-sextic runs it on $\sqrt 2 + \sqrt[3]{3}$.

::: pitfall pit:splf-resultant-not-minimal (The resultant need not be irreducible)
The polynomial $h$ of @prop:splf-resultant-sum has the root $\alpha + \beta$, but it may have repeated or extra factors. For $f = g = x^2 - 2$ it is $y^2(y^2 - 8)$, with the roots $0, 0, \pm 2\sqrt 2$. The minimal polynomial of $\sqrt 2 + \sqrt 2$ is the factor $y^2 - 8$.
:::

::: check chk:splf-symmetric
1. Write $x^2y + xy^2$ in terms of $e_1$ and $e_2$ for $n = 2$.
2. The roots of $x^3 - x - 1$ have $e_1 = 0$, $e_2 = -1$, $e_3 = 1$. Compute $p_2$ and $p_3$.
3. Compute $\operatorname{Res}(x^2 - 1, x^2 - 4)$ from the definition.
4. Is $x^2 + y^2 + z^2 - xy$ symmetric?
:::
