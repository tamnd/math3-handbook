---
title: Hilbert's theorem
---

The count $2n + 1$ on the cone is a polynomial in $n$. Hilbert proved that this is no accident. We measure the pieces by length, not by dimension, so that the degree $0$ part may be an Artinian ring such as $A/\mathfrak{m}^2$ and need not be a field. Over a field $k$, length is the dimension over $k$ (A6, @prop:flen-vector-space).

::: definition def:hsam-hilbert-function (Hilbert function and Hilbert series)
Let $S$ be a Noetherian graded ring with $S_0$ Artinian, and let $M$ be a finitely generated graded $S$-module. The **Hilbert function** of $M$ is $H_M(n) = \ell_{S_0}(M_n)$ for $n \ge 0$. The **Hilbert series** of $M$ is the power series $\operatorname{HS}_M(t) = \sum_{n \ge 0} H_M(n) t^n$.
:::

::: lean def:hsam-hilbert-function
:::

The lengths are finite. By @prop:hsam-graded-noetherian each $M_n$ is finitely generated over the Artinian ring $S_0$, so it has finite length by A6, @cor:flen-finitely-generated and @thm:flen-finite-length.

## Differences of polynomials

A function on the integers $n \ge 0$ is called a polynomial for large $n$ when it agrees with some polynomial in $\mathbb{Q}[n]$ for all large $n$. The polynomial is then unique, because two polynomials that agree at infinitely many points are equal. We give the zero polynomial the degree $-\infty$.

::: lemma lem:hsam-difference (Summing a polynomial)
Let $h$ be a function from the integers $n \ge 0$ to $\mathbb{Z}$, and suppose that $h(n + 1) - h(n)$ is a polynomial of degree $e$ for large $n$. Then $h$ is a polynomial for large $n$. Its degree is $e + 1$ if $e \ge 0$, and at most $0$ if $e = -\infty$.
:::

::: proof
Write $\binom{n}{j} = n(n - 1) \cdots (n - j + 1)/j!$, a polynomial of degree $j$ in $n$. The polynomials $\binom{n}{0}, \dots, \binom{n}{e}$ have different degrees $0, \dots, e$. So the difference is $\sum_{j \le e} b_j \binom{n}{j}$ for large $n$, with $b_j \in \mathbb{Q}$ and $b_e \ne 0$. By Pascal's rule $\binom{n + 1}{j + 1} - \binom{n}{j + 1} = \binom{n}{j}$. So $h(n) - \sum_j b_j \binom{n}{j + 1}$ is constant for large $n$, which gives the claim.
:::

::: lean lem:hsam-difference
:::

## The theorem

::: theorem thm:hsam-hilbert (Hilbert's theorem)
Let $S$ be a graded ring with $S_0$ Artinian, generated as an $S_0$-algebra by $r$ elements of $S_1$. Let $M$ be a finitely generated graded $S$-module.

1. There is a polynomial $N \in \mathbb{Z}[t]$ with $\operatorname{HS}_M(t) = \dfrac{N(t)}{(1 - t)^r}$.
2. There is a unique polynomial $P_M \in \mathbb{Q}[n]$ with $H_M(n) = P_M(n)$ for all large $n$, and $\deg P_M \le r - 1$ if $P_M \ne 0$.
3. If $P_M \ne 0$, cancel the factors $1 - t$ to write $\operatorname{HS}_M(t) = g(t)/(1 - t)^c$ with $g(1) \ne 0$. Then $c \ge 1$, $\deg P_M = c - 1$, and the leading coefficient of $P_M$ is $g(1)/(c - 1)!$.
:::

::: proof
The ring $S$ is Noetherian by @prop:hsam-graded-noetherian, since an Artinian ring is Noetherian by @thm:nart-akizuki.

*Part 1.* We use induction on $r$. If $r = 0$, then $S = S_0$. Finitely many homogeneous elements generate $M$ over $S_0$, so $M_n = 0$ for large $n$ and the series is a polynomial.

Let $r \ge 1$, let $x \in S_1$ be the last of the $r$ generators, and multiply by $x$. Let $K$ be the kernel of $x \colon M \to M$ and let $L = M/xM$. For each $n \ge 0$ the sequence
$$ 0 \longrightarrow K_n \longrightarrow M_n \xrightarrow{\ x\ } M_{n + 1} \longrightarrow L_{n + 1} \longrightarrow 0 $$ {#eq:hsam-four-term}
is exact, and $L_0 = M_0$. Both $K$ and $L$ are finitely generated graded $S$-modules, $K$ because $S$ is Noetherian. Since $x$ acts as zero on them, they are modules over $S/xS$, which $r - 1$ elements of degree $1$ generate over a quotient of $S_0$. That quotient is $S_0$ itself, since $xS$ has no part of degree $0$. By additivity of length (A6, @thm:flen-length-additive),
$$ H_M(n + 1) - H_M(n) = H_L(n + 1) - H_K(n) . $$ {#eq:hsam-difference}
Multiply by $t^{n + 1}$, sum over $n \ge 0$, and add $H_M(0) = H_L(0)$. The result is
$$ (1 - t)\operatorname{HS}_M(t) = \operatorname{HS}_L(t) - t\operatorname{HS}_K(t) . $$
By induction the right side is a polynomial divided by $(1 - t)^{r - 1}$, and part 1 follows.

*Parts 2 and 3.* Cancel factors as in part 3. If $c \le 0$ or $g = 0$, the series is a polynomial, so $H_M(n) = 0$ for large $n$ and $P_M = 0$. Let $c \ge 1$ and $g = \sum_j g_j t^j$ with $g(1) \ne 0$. By @eq:hsam-free-series,
$$ H_M(n) = \sum_j g_j \binom{n - j + c - 1}{c - 1} \qquad \text{for } n \ge \deg g . $$ {#eq:hsam-expansion}
Each binomial coefficient is a polynomial in $n$ of degree $c - 1$ with leading coefficient $1/(c - 1)!$. So the sum is a polynomial whose coefficient of $n^{c - 1}$ is $\sum_j g_j/(c - 1)! = g(1)/(c - 1)! \ne 0$. Finally $c \le r$.
:::

::: lean thm:hsam-hilbert
:::

The polynomial $P_M$ is the **Hilbert polynomial** of $M$. Its leading coefficient is positive when $P_M \ne 0$, since the values $H_M(n)$ are not negative. For small $n$ the values $H_M(n)$ and $P_M(n)$ may differ. The polynomial $\binom{i + c - 1}{c - 1}$ in $i$ is zero for $-c < i < 0$. So @eq:hsam-expansion shows that they agree for all $n > \deg g - c$.

The hypothesis on the degree of the generators is needed. If $S = k[x]$ is graded with $x$ in degree $2$, the Hilbert function is $1, 0, 1, 0, \dots$, which is no polynomial for large $n$.

## Three examples

*A hypersurface.* Let $f \in k[x_1, \dots, x_r]$ be a form of degree $s \ge 1$, not zero, and $S = k[x_1, \dots, x_r]/(f)$. Multiplication by $f$ is injective and raises degrees by $s$. So the forms of degree $n$ in $(f)$ have the dimension of the forms of degree $n - s$, and
$$ \operatorname{HS}_S(t) = \frac{1 - t^s}{(1 - t)^r} = \frac{1 + t + \dots + t^{s - 1}}{(1 - t)^{r - 1}} . $$ {#eq:hsam-hypersurface-series}
For the cone, $r = 3$ and $s = 2$, and $(1 + t)/(1 - t)^2$ expands to $\sum_n (2n + 1)t^n$. @fig:hsam-series reads this fraction.

::: figure fig:hsam-series {fig=a7-hsam-series width=0.75}
The Hilbert series of the cone as a rational function. The pole order $2$ gives the degree $1$ of the Hilbert polynomial, and the value $2$ of the numerator at $t = 1$ gives its leading coefficient.
:::

*The twisted cubic.* Let $S = k[x, y, z, w]/I$, where $I$ is generated by the three minors of size $2$ of the matrix $\begin{pmatrix} x & y & z \\ y & z & w \end{pmatrix}$. They give the relations $y^2 = xz$, $yz = xw$ and $z^2 = yw$. Each use of a relation lowers the total degree in $y$ and $z$. So the monomials $x^a w^b$, $x^a y w^b$ and $x^a z w^b$ span $S$. In degree $n$ there are $(n + 1) + n + n = 3n + 1$ of them. The map $x \mapsto u^3$, $y \mapsto u^2 v$, $z \mapsto uv^2$, $w \mapsto v^3$ respects the relations and sends them to $v^{3b}$, $v^{3b + 1}$ and $v^{3b + 2}$ times powers of $u$. These are different monomials of degree $3n$ in $u, v$. So they are independent, and $H_S(n) = 3n + 1$ for all $n \ge 0$.

*A line with an extra point.* Let $S = k[x, y]/(x^2, xy)$. Degree $0$ has the basis $1$, degree $1$ has $x, y$, and degree $n \ge 2$ has $y^n$. So $H_S$ is $1, 2, 1, 1, \dots$, and $P_S = 1$ differs from $H_S$ at $n = 1$. The series is $1 + 2t + t^2/(1 - t) = (1 + t - t^2)/(1 - t)$. @fig:hsam-hilbert-plots plots the three functions.

::: figure fig:hsam-hilbert-plots {fig=a7-hsam-hilbert-plots width=0.9}
The Hilbert functions of the cone, the twisted cubic and $k[x, y]/(x^2, xy)$ as dots, with the Hilbert polynomials as lines. In the third plot the hollow dot at $n = 1$ lies off the line.
:::

## Counting by machine

For an ideal $I$ generated by monomials, the monomials outside $I$ give a basis of $k[x_1, \dots, x_r]/I$ (A4, @prop:noeth-standard-basis), so the Hilbert function is a count.

::: algorithm alg:hsam-monomial (Hilbert function of a monomial ideal)
Input: the number $r \ge 1$ of variables, the exponents of monomials that generate $I$, and a degree $n \ge 0$. Output: $H(n)$ for $k[x_1, \dots, x_r]/I$, the number of monomials of degree $n$ that no generator divides.

```go file=examples/A7/hilbert/hilbert.go region=monomial
// divides reports whether the monomial a divides the monomial b.
func divides(a, b Monomial) bool {
    for i := range a {
        if a[i] > b[i] {
            return false
        }
    }
    return true
}

// Function counts the monomials of degree n >= 0 in r >= 1 variables that
// no generator divides.
func Function(r int, gens []Monomial, n int) int {
    m, count := make(Monomial, r), 0
    var fill func(i, left int)
    fill = func(i, left int) {
        m[i] = left
        if i == r-1 {
            for _, g := range gens {
                if divides(g, m) {
                    return
                }
            }
            count++
            return
        }
        for a := 0; a <= left; a++ {
            m[i] = a
            fill(i+1, left-a)
        }
    }
    fill(0, n)
    return count
}
```
:::

This covers every homogeneous ideal $I$. Fix a total order on the monomials that products respect: $m > m'$ implies $mp > m'p$ for every monomial $p$. Let $J$ be generated by the leading monomials of the nonzero forms in $I$. If $m$ is the leading monomial of a form $F \in I$, then $mp$ is the leading monomial of $Fp \in I$. So every monomial in $J$ is the leading monomial of a form in $I$.

The monomials of degree $n$ outside $J$ give a basis of the degree $n$ part of the quotient by $I$. They are independent, because a nonzero combination of them has its leading monomial outside $J$, so it is not in $I$. They span. For take a form of degree $n$, and let $m$ be its largest monomial in $J$. Subtract a multiple of a form in $I$ with leading monomial $m$. The largest monomial in $J$ gets smaller or none is left. There are finitely many monomials of degree $n$, so this ends. Hence the quotients by $I$ and by $J$ have the same Hilbert function.

For the cone and the twisted cubic, compare first the total degree in $y$ and $z$, and then lexicographically. The generator $y^2 - xz$ of the cone has the leading monomial $y^2$. The relations $y^2 = xz$, $yz = xw$ and $z^2 = yw$ of the twisted cubic have the leading monomials $y^2$, $yz$ and $z^2$. In degree $n$ the ideal $(y^2)$ leaves the $2n + 1$ monomials of @eq:hsam-cone-basis, and $(y^2, yz, z^2)$ leaves the $3n + 1$ monomials of the second example. These are the dimensions already found for the quotients by $I$. A larger $J$ would leave fewer monomials, so $J = (y^2)$ for the cone and $J = (y^2, yz, z^2)$ for the twisted cubic. Chapter 13 makes this a method.

The series comes from a recursion. Let $R = k[x_1, \dots, x_r]$, let $J$ be a monomial ideal and $m$ a monomial of degree $s$. Then $(J : m)$ is the ideal of the $a$ with $am \in J$, and multiplication by $m$ gives an exact sequence from $R/(J : m)$ to $R/J$ to $R/(J + (m))$. The first map is injective and raises degrees by $s$. So the numerators over $(1 - t)^r$ satisfy
$$ N_{J + (m)}(t) = N_J(t) - t^s N_{(J : m)}(t) . $$ {#eq:hsam-numerator}
If monomials $m_i$ generate $J$, then the monomials $m_i/\gcd(m_i, m)$ generate $(J : m)$. So both ideals on the right have one generator less than the list for $J + (m)$, and the recursion ends.

::: algorithm alg:hsam-series (Numerator of the Hilbert series)
Input: the exponents of monomials that generate $I$. Output: the coefficients of $N(t)$, where $N(t)/(1 - t)^r$ is the Hilbert series of $k[x_1, \dots, x_r]/I$.

```go file=examples/A7/hilbert/hilbert.go region=series
// Numerator returns the coefficients of N(t), where N(t)/(1-t)^r is the
// Hilbert series of the quotient by the ideal of the generators.
func Numerator(gens []Monomial) []int {
    if len(gens) == 0 {
        return []int{1}
    }
    last, rest := gens[len(gens)-1], gens[:len(gens)-1]
    degree := 0
    for _, a := range last {
        degree += a
    }
    colon := make([]Monomial, len(rest)) // the ideal (rest : last)
    for i, g := range rest {
        colon[i] = make(Monomial, len(g))
        for j := range g {
            colon[i][j] = max(g[j]-last[j], 0)
        }
    }
    p, q := Numerator(rest), Numerator(colon)
    out := make([]int, max(len(p), len(q)+degree))
    copy(out, p)
    for i, c := range q {
        out[i+degree] -= c
    }
    return out
}
```
:::

::: check chk:hsam-hilbert
1. Find the Hilbert series and the Hilbert polynomial of $k[x, y, z]/(f)$ for a form $f \ne 0$ of degree $3$.
2. Run the recursion @eq:hsam-numerator by hand for $(x^2, xy)$, and compare with the third example.
3. Let $S = k[x, y]/(x^2, y^2)$. Find $H_S$, $P_S$ and the pole order $c$.
:::
