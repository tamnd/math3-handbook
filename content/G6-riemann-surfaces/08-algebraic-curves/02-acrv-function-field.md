---
title: The function field
---

## A field of functions

::: definition def:acrv-function-field (Function field)
Let $X$ be a compact Riemann surface. The **function field of a Riemann surface** $X$ is the set $\mathcal{M}(X)$ of the meromorphic functions on $X$ with the sum and the product of functions.
:::

::: lean def:acrv-function-field
:::

It is a field. If $f \neq 0$, then the zeros of $f$ are isolated by @prop:rsurf-identity, so $1/f$ is a meromorphic function. The constants form a subfield $\mathbb{C}$ of $\mathcal{M}(X)$. By @prop:rsurf-sphere-functions, $\mathcal{M}(\mathbb{P}^1) = \mathbb{C}(z)$, the field of fractions of $\mathbb{C}[z]$ (@def:idom-field-of-fractions).

Let $f \in \mathcal{M}(X)$ not be constant. It takes every value in $\mathbb{C}$ (@prop:rsurf-onto), so $q(f) \neq 0$ for each nonzero polynomial $q$. Hence $r \mapsto r(f)$ is an injective homomorphism from $\mathbb{C}(t)$ to $\mathcal{M}(X)$. Its image is the field $\mathbb{C}(f)$ of the rational expressions in $f$. We compare $\mathcal{M}(X)$ with $\mathbb{C}(f)$.

The function $f$ is a holomorphic map $X \to \mathbb{P}^1$ of some degree $n$. All but finitely many fibres have $n$ different points (@thm:brc-degree). A second function $h$ has $n$ values on such a fibre. Their order is not determined, but the symmetric functions of the values are (@fig:acrv-fibre).

::: figure fig:acrv-fibre {fig=g6-acrv-fibre width=0.72}
A function $f$ of degree $3$. The three points $p_1, p_2, p_3$ over $t$ are marked on the surface above, and $h$ has a value at each. The sum and the other symmetric functions of the three values depend only on $t$. At the branch point $t_0$ two sheets meet.
:::

::: lemma lem:acrv-symmetric (Symmetric functions of a fibre) {lean="none: the proof uses the fibres of a holomorphic map of degree n, and Mathlib has no degree of such a map"}
Let $X$ be a compact Riemann surface, let $f \in \mathcal{M}(X)$ have degree $n \geq 1$, and let $h \in \mathcal{M}(X)$. For $t \in \mathbb{C}$ outside a finite set let $c_j(t)$ be the $j$-th elementary symmetric function of the values $h(p_1), \dots, h(p_n)$ at the points of $f^{-1}(t)$.

1. Each $c_j$ is a rational function of $t$, and in $\mathcal{M}(X)$
$$ h^n - c_1(f) \, h^{n - 1} + c_2(f) \, h^{n - 2} - \dots + (-1)^n c_n(f) = 0 . $$ {#eq:acrv-characteristic}
2. If every pole of $h$ is a pole of $f$, then each $c_j$ is a polynomial. If also $h/f$ is bounded near the poles of $f$, then $\deg c_j \leq j$.
:::

::: proof
Let $B \subset \mathbb{P}^1$ be the finite set of $\infty$, the branch points of $f$ and the images of the poles of $h$. Let $t_1 \notin B$. By @thm:rsurf-local-normal-form, $f$ has a holomorphic inverse $s_i$ from a disc about $t_1$ to a neighbourhood of each of the $n$ points $p_i$ over $t_1$. For $t$ near $t_1$ the points $s_i(t)$ are different, so they are the whole fibre. So $c_j$ is a polynomial in the holomorphic functions $h \circ s_i$, and it is holomorphic on $\mathbb{P}^1 \setminus B$.

*Finite points of $B$.* Let $t_0 \in B$, $t_0 \neq \infty$. For some $N \geq 0$ the function $(f - t_0)^N h$ is bounded by a number $M$ on a neighbourhood $U$ of $f^{-1}(t_0)$. The set $f(X \setminus U)$ is compact and does not contain $t_0$. So for $t$ near $t_0$ the whole fibre lies in $U$, and $|h(p_i)| \leq M |t - t_0|^{-N}$ there. Hence $|c_j(t)| \leq \binom{n}{j} M^j |t - t_0|^{-jN}$. By @thm:laur-riemann-removable $c_j$ has at most a pole at $t_0$.

*The point $\infty$.* In the same way $h/f^N$ is bounded near the poles of $f$ for some $N \geq 0$, and $|c_j(t)| \leq \binom{n}{j} M^j |t|^{jN}$ for large $|t|$. So $c_j$ is meromorphic on $\mathbb{P}^1$, and it is rational (@prop:rsurf-sphere-functions). At a point $p$ with $f(p) \notin B$ the number $h(p)$ is a root of $\prod_i (T - h(p_i))$, which is @eq:acrv-characteristic at $p$. The left side of @eq:acrv-characteristic is a meromorphic function that vanishes outside a finite set, so it is $0$.

*Part 2.* If $h$ has no poles over $t_0 \in \mathbb{C}$, we can take $N = 0$, and $c_j$ is bounded near $t_0$. So $c_j$ has no pole in $\mathbb{C}$ and is a polynomial. If $h/f$ is bounded near the poles of $f$, then $N = 1$ works at $\infty$, and $|c_j(t)| \leq \binom{n}{j} M^j |t|^j$ gives $\deg c_j \leq j$.
:::

So each $h$ satisfies a polynomial equation of degree $n$ over $\mathbb{C}(f)$. This does not yet bound the dimension of $\mathcal{M}(X)$ over $\mathbb{C}(f)$, since the powers of one $h$ need not span the field. For that we need a function that takes $n$ different values on a fibre.

::: lemma lem:acrv-values (Different values at given points) {lean="none: the proof needs meromorphic functions that separate points, which come from the Hodge decomposition that Mathlib does not have"}
Let $p_1, \dots, p_m$ be different points of a compact Riemann surface $X$. There is a $w \in \mathcal{M}(X)$ that is holomorphic at all $p_i$ and has $m$ different values there.
:::

::: proof
Let $g$ be the genus of $X$. Take a point $q$ different from the $p_i$, and let $D = (2g + 1) q$. The functions in $L(D)$ are holomorphic at the $p_i$. For $i \neq j$, part 3 of @prop:rroc-large-degree gives $l(D - p_i - p_j) = l(D) - 2$. Removing one point lowers the dimension by at most $1$, so $l(D - p_j) = l(D) - 1$. Hence there is a function in $L(D)$ that vanishes at $p_j$ and not at $p_i$. So $\ell_{ij}(w) = w(p_i) - w(p_j)$ is a linear form on $L(D)$ that is not $0$. The product of the finitely many forms $\ell_{ij}$ with $i < j$ is a product of nonzero polynomials in the coordinates of $L(D)$. It is a nonzero polynomial, so it is not $0$ at some $w \in L(D)$. This $w$ has the required values.
:::

We use the last step again: finitely many nonzero linear forms on a vector space over $\mathbb{C}$ of finite dimension have a common point where none of them vanishes.

## The degree of the extension

::: theorem thm:acrv-finite-extension (The function field is a finite extension) {lean="none: the proof uses the degree of a holomorphic map and functions that separate points, which Mathlib does not have"}
Let $X$ be a compact Riemann surface, and let $f \in \mathcal{M}(X)$ have degree $n \geq 1$. Then $[\mathcal{M}(X) : \mathbb{C}(f)] = n$. If $w \in \mathcal{M}(X)$ has $n$ different finite values at the points of one fibre $f^{-1}(t_1)$ with $t_1 \in \mathbb{C}$, then $1, w, \dots, w^{n - 1}$ is a basis. Such a $w$ exists.
:::

::: proof
*Existence.* Let $t_1 \in \mathbb{C}$ not be a branch point, and apply @lem:acrv-values to its fibre.

*Independence.* Let $w$ be as in the theorem. The $n$ points over $t_1$ are different, so $f$ is a local coordinate at each. For $t$ near $t_1$ the $n$ values of $w$ on $f^{-1}(t)$ are still different, by continuity. Let $\sum_{k < n} b_k(f) w^k = 0$, where the $b_k \in \mathbb{C}(t)$ are not all $0$. For some $t$ near $t_1$ the numbers $b_k(t)$ are finite and not all $0$. The polynomial $\sum_k b_k(t) T^k$ has degree less than $n$ and vanishes at $n$ different numbers, a contradiction.

*Spanning.* Let $h \in \mathcal{M}(X)$. For $t$ outside a finite set, with $f^{-1}(t) = \{ p_1, \dots, p_n \}$, put
$$ T_k(t) = \sum_{i = 1}^n w(p_i)^k , \qquad S_k(t) = \sum_{i = 1}^n h(p_i) \, w(p_i)^k . $$
These are the functions $c_1$ of @lem:acrv-symmetric for $w^k$ and $h w^k$, so they are rational. We look for rational functions $b_0, \dots, b_{n - 1}$ of $t$ with
$$ \sum_{k = 0}^{n - 1} T_{j + k} \, b_k = S_j , \qquad j = 0, \dots, n - 1 . $$ {#eq:acrv-cramer}
The matrix is $V^T V$ with $V = (w(p_i)^k)$. So its determinant is the square of a Vandermonde determinant, $\prod_{i < j} (w(p_i) - w(p_j))^2$, which is not $0$ for $t$ near $t_1$. Hence @eq:acrv-cramer has one solution in $\mathbb{C}(t)$. Outside a finite set of $t$ let $r_i = \sum_k b_k(t) w(p_i)^k - h(p_i)$. Then @eq:acrv-cramer says $\sum_i r_i w(p_i)^j = 0$ for all $j < n$, that is, $V^T r = 0$. So $r = 0$, and $h = \sum_k b_k(f) w^k$ outside a finite set, hence on $X$.
:::

Here the degree is the dimension of @def:fld-extension-degree. So the number of the sheets of $f$ is a degree of fields.

::: theorem thm:acrv-primitive (Two functions and one equation) {lean="none: the proof uses that the function field is a finite extension, which rests on the degree of a holomorphic map that Mathlib does not have"}
Let $f$, $n$ and $w$ be as in @thm:acrv-finite-extension. Then $\mathcal{M}(X) = \mathbb{C}(f, w)$. There is an irreducible polynomial $P \in \mathbb{C}[x, y]$, unique up to a constant factor, with $P(f, w) = 0$. It has degree $n$ in $y$. Every $R \in \mathbb{C}[x, y]$ with $R(f, w) = 0$ is a multiple of $P$, and $x \mapsto f$, $y \mapsto w$ gives an isomorphism
$$ \mathbb{C}(x)[y]/(P) \cong \mathcal{M}(X) . $$ {#eq:acrv-field-quotient}
:::

::: proof
The first claim follows from the basis. By @eq:acrv-characteristic with $h = w$ there is a $Q \in \mathbb{C}(x)[y]$ with leading term $y^n$ and $Q(f, w) = 0$. If $Q = AB$ with factors of degree less than $n$ in $y$, then $A(f, w) B(f, w) = 0$ in a field, so one factor is $0$. This contradicts the independence of $1, \dots, w^{n - 1}$. So $Q$ is irreducible in $\mathbb{C}(x)[y]$. By @prop:pring-content-fraction, $Q = c P$ with $c \in \mathbb{C}(x)$ and $P$ primitive in $\mathbb{C}[x][y]$, and $P$ is irreducible in $\mathbb{C}[x, y]$ by @prop:pring-irreducible-over-fraction-field.

Let $R \in \mathbb{C}[x, y]$ with $R(f, w) = 0$. Division by $Q$ in $\mathbb{C}(x)[y]$ leaves a remainder of degree less than $n$ that vanishes at $(f, w)$, so the remainder is $0$. Hence $P$ divides $R$ in $\mathbb{C}(x)[y]$, and in $\mathbb{C}[x, y]$ by @lem:pring-divides-primitive. If $R$ is irreducible, it is a constant times $P$. The same division shows that the kernel of $\mathbb{C}(x)[y] \to \mathcal{M}(X)$ is $(P)$, and the map is onto by the basis.
:::

::: example ex:acrv-fields (The three fields)
On $y^2 = x^5 - 1$ the function $x$ has degree $2$, and $y$ takes the two values $\pm \sqrt{t^5 - 1}$ over a general $t$. So $\mathcal{M}(X) = \mathbb{C}(x) + \mathbb{C}(x) \, y$. On $\mathbb{C}/\Lambda$ take $f = \wp$ and $w = \wp'$, which is odd: this gives @thm:ell-rational-in-wp again. On the Klein quartic $1, y, y^2$ is a basis of $\mathcal{M}(X)$ over $\mathbb{C}(x)$.
:::

The function $w$ must separate a fibre. On $y^2 = x^5 - 1$ the functions $f = x$ and $w = x^2$ satisfy $w = f^2$, and they generate only $\mathbb{C}(x)$.

## Finding the equation

If $f$ and $w$ have their poles at one point, the equation can be found by linear algebra, as in the first two examples of Section 8.1.

::: algorithm alg:acrv-relation (The relations of two functions with one pole) {lean="none: the proof that the method is correct is a long argument on the pole orders of truncated Laurent expansions, and it is not in Mathlib"}
Input: an integer $N \geq 0$, and functions $f$ and $w$ on a compact Riemann surface with poles of the orders $a, b \geq 1$ at $p$ and no other poles. They are given by the first $N + 1$ coefficients of their Laurent series in a chart centred at $p$, from $z^{-a}$ and $z^{-b}$ on.

Output: the monomials $f^i w^j$ with $a i + b j \leq N$, and a basis of the linear relations between them.

1. List the monomials $f^i w^j$ with $a i + b j \leq N$ by pole order.
2. For each monomial compute the coefficients of $z^{-N}, \dots, z^{-1}, z^0$ in its Laurent series.
3. Let $A$ be the matrix with one column of $N + 1$ coefficients for each monomial. Output a basis of the kernel of $A$, by row reduction.
:::

*Correctness.* The series $z^{ai + bj} f^i w^j$ is known up to the term $z^N$, so the coefficients of step 2 are exact. A linear relation gives a vector in the kernel. Conversely, let $h$ be the combination of the monomials with the coefficients of a vector in the kernel. Its pole at $p$ has order at most $N$, and the coefficients up to the constant term are $0$. So $h$ is holomorphic on $X$ with $h(p) = 0$, and $h = 0$ by @thm:rsurf-compact-constant. The function `Relations` works with exact rational numbers. A `Series` holds the pole order and the coefficients, and `Monomials` does step 1.

```go file=examples/G6/curves/curves.go region=relation
// Relations returns the monomials of pole order at most n and a basis of the
// linear relations between them. Each series needs n + 1 coefficients.
func Relations(f, g Series, n int) ([]Monomial, [][]*big.Rat, error) {
    if f.Pole < 1 || g.Pole < 1 || len(f.C) <= n || len(g.C) <= n {
        return nil, nil, errors.New("curves: no pole or too few coefficients")
    }
    ms := Monomials(f.Pole, g.Pole, n)
    rows := make([][]*big.Rat, n+1) // rows[k] holds the coefficients of z^(k-n)
    for k := range rows {
        rows[k] = make([]*big.Rat, len(ms))
    }
    for c, m := range ms {
        s := power(f.C, m.I, power(g.C, m.J, one(n)))
        shift := n - f.Pole*m.I - g.Pole*m.J
        for k := range rows {
            rows[k][c] = new(big.Rat)
            if k >= shift {
                rows[k][c].Set(s[k-shift])
            }
        }
    }
    return ms, kernel(rows, len(ms)), nil
}
```

For $\wp$ and $\wp'$ we have $a = 2$, $b = 3$, $N = 6$, and @prop:ell-wp-laurent gives the seven coefficients of each series:
$$ \wp = z^{-2} (1 + 3 G_4 z^4 + 5 G_6 z^6 + \cdots) , \qquad \wp' = z^{-3} (-2 + 6 G_4 z^4 + 20 G_6 z^6 + \cdots) . $$ {#eq:acrv-wp-series}
The kernel has dimension $1$, and the output is $\wp'^2 - 4 \wp^3 + 60 G_4 \wp + 140 G_6 = 0$. For $G_4 = \frac{1}{15}$ and $G_6 = 0$ this is $\wp'^2 = 4 \wp^3 - 4 \wp$. On $y^2 = x^5 - 1$ there is a chart $s$ at $\infty$ with $x = s^{-2}$ and $y = s^{-5} (1 - s^{10})^{1/2} = s^{-5} (1 - \frac{1}{2} s^{10} - \cdots)$. With $N = 10$ the output is the one relation $y^2 - x^5 + 1 = 0$. With $N = 9$ there is none.

::: check chk:acrv-function-field
1. Find $c_1$ and $c_2$ of @lem:acrv-symmetric for $f = x$ and $h = x + y$ on $y^2 = x^5 - 1$.
2. Let $X = \mathbb{P}^1$ and $f = z^2$. Find $[\mathcal{M}(X) : \mathbb{C}(f)]$, a function $w$ and the polynomial $P$ for it.
3. On $y^2 = x^5 - 1$, what is $[\mathcal{M}(X) : \mathbb{C}(y)]$?
:::
