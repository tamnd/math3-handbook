---
title: Hilbert functions from initial ideals
---

A Gröbner basis replaces questions about $I$ by questions about the monomial ideal $\operatorname{in}(I)$. We now count.

::: definition def:grob-standard-monomial (Standard monomial)
Fix a monomial order, and let $I$ be an ideal of $P$. A **standard monomial** of $I$ is a monomial of $P$ that does not lie in $\operatorname{in}(I)$.
:::

::: lean def:grob-standard-monomial
:::

With a Gröbner basis $G$, these are the monomials that no $\mathrm{LM}(g)$ with $g \in G$ divides. By @prop:grob-unique-remainder every remainder modulo $I$ is a linear combination of standard monomials.

An ideal is homogeneous when homogeneous polynomials generate it, or equivalently when it contains the homogeneous parts of its elements (@def:hsam-homogeneous). Then $P/I$ is graded, and its Hilbert function $H_{P/I}(d)$ is the dimension over $k$ of the part of degree $d$. In this section $d$ is the degree, since $n$ counts the variables. Chapter 9 writes $n$ for the degree.

::: proposition prop:grob-macaulay (Standard monomials form a basis)
Fix any monomial order, and let $I$ be an ideal of $P$.

1. The classes of the standard monomials of $I$ form a basis of the $k$-vector space $P/I$.
2. If $I$ is homogeneous, then $H_{P/I}(d) = H_{P/\operatorname{in}(I)}(d)$ for every $d \ge 0$. Both count the standard monomials of degree $d$.
:::

::: proof
*Part 1.* Let $f \in P$ have the remainder $r$ modulo $I$. Then $f$ and $r$ have the same class, and $r$ is a combination of standard monomials. So their classes span $P/I$. Let $h \ne 0$ be a combination of standard monomials with coefficients in $k$. If $h \in I$, then $\mathrm{LM}(h) \in \operatorname{in}(I)$, but $\mathrm{LM}(h)$ is standard. So $h \notin I$, and the classes are linearly independent.

*Part 2.* Let $f$ be homogeneous of degree $d$ with remainder $r$, and let $r_d$ be the part of $r$ of degree $d$. The part of degree $d$ of $f - r \in I$ is $f - r_d$, and it lies in $I$ since $I$ is homogeneous. The terms of $r_d$ are terms of $r$. By @prop:grob-unique-remainder $r = r_d$. So the standard monomials of degree $d$ span the part of degree $d$ of $P/I$, and by part 1 they are independent. Their number is $H_{P/I}(d)$. The monomials outside the monomial ideal $\operatorname{in}(I)$ give a basis of $P/\operatorname{in}(I)$ (A4, @prop:noeth-standard-basis). So their number in degree $d$ is also $H_{P/\operatorname{in}(I)}(d)$.
:::

::: lean prop:grob-macaulay
:::

The order need not be graded: lex is allowed in part 2. For the staircase of @fig:grob-staircase, part 1 gives $\dim_k P/I = 8$. In Chapter 9 a comparison of terms in one degree gave part 2 (@sec:hsam-hilbert). We had to know all leading monomials in $I$. Now a Gröbner basis finds them.

If $I$ is not homogeneous but the order is graded, there is a weaker statement. The standard monomials of degree at most $d$ give a basis of the image in $P/I$ of the polynomials of degree at most $d$. For the remainder of $f$ then has degree at most $\deg f$. In lex this can fail. For $I = (x - y^2)$ in $k[x, y]$ the standard monomials of degree at most $1$ are $1, y$, but the classes of $1, x, y$ are independent.

## The twisted cubic

Let $I = (f_1, f_2, f_3)$ in $k[x, y, z, w]$ with
$$ f_1 = y^2 - xz , \qquad f_2 = yz - xw , \qquad f_3 = z^2 - yw , $$
as in Chapter 9, and take grevlex with $x > y > z > w$. The last variable of $xz$ and $y^2$ that has different powers is $z$, and $y^2$ has the smaller power. So $\mathrm{LM}(f_1) = y^2$, and in the same way $\mathrm{LM}(f_2) = yz$ and $\mathrm{LM}(f_3) = z^2$. The S-polynomials are
$$ S(f_1, f_2) = -xz^2 + xyw = -x f_3 , \qquad S(f_2, f_3) = y^2w - xzw = w f_1 , $$
$$ S(f_1, f_3) = y^3w - xz^3 = yw f_1 - xz f_3 . $$
All three are standard representations. In the last one, $y^3w$ and $xz^3$ are both at most $\mathrm{LM}(S(f_1, f_3)) = xz^3$. So the three generators form a Gröbner basis, and $\operatorname{in}(I) = (y^2, yz, z^2)$.

The standard monomials are $x^a w^b$, $x^a y w^b$ and $x^a z w^b$. In degree $d$ there are $d + 1$ of the first kind and $d$ of each other kind. So
$$ H_{P/I}(d) = (d + 1) + d + d = 3d + 1 \qquad \text{for all } d \ge 0 , $$ {#eq:grob-cubic-count}
and @fig:grob-twisted-cubic shows the count.

::: figure fig:grob-twisted-cubic {fig=a7-grob-twisted-cubic width=0.85}
Left, the powers of $y$ and $z$. The shaded region belongs to $(y^2, yz, z^2)$, and only $1$, $y$ and $z$ lie outside. Right, the standard monomials of degree $3$. Each row holds one of $1, y, z$ times the monomials in $x$ and $w$, so there are $4 + 3 + 3 = 10$.
:::

In lex the same generators have the leading monomials $xz$, $xw$, $yw$, and they again form a Gröbner basis. For $S(f_2, f_3) = xz^2 - y^2z = -z f_1$ and $S(f_1, f_3) = xz^3 - y^3w = -z^2 f_1 + y^2 f_3$ are standard representations, and @chk:grob-hilbert treats the pair $f_1, f_2$. Now a standard monomial involves only $x, y$, or only $y, z$, or only $z, w$. For $d \ge 1$ each pair gives $d + 1$ monomials, and $y^d$ and $z^d$ are counted twice. So the number is $3(d + 1) - 2 = 3d + 1$ again. The initial ideal depends on the order, but its Hilbert function does not.

::: algorithm alg:grob-hilbert (Hilbert function by a Gröbner basis)
Input: the number $n \ge 1$ of variables, homogeneous polynomials `fs` with rational coefficients that generate $I$, with their terms in any order, and a degree $d \ge 0$. Output: $H_{P/I}(d)$, by part 2 of @prop:grob-macaulay and the count of @alg:hsam-monomial.

```go file=examples/A7/groebner/groebner.go region=hilbert
// Hilbert returns the dimension in degree d >= 0 of the quotient of the
// polynomial ring in n >= 1 variables by the ideal of the forms fs.
func (o Order) Hilbert(n int, fs []Poly, d int) int {
    var lead []hilbert.Monomial
    for _, g := range o.Reduced(fs) {
        lead = append(lead, g[0].E)
    }
    return hilbert.Function(n, lead, d)
}
```
:::

::: check chk:grob-hilbert
1. Find $\dim_k k[x, y]/(xy - 1, y^2 - 1)$ from the Gröbner basis $\{x - y, y^2 - 1\}$ in lex.
2. Let $f \ne 0$ be homogeneous of degree $e$ in $k[x, y]$. Use $\operatorname{in}((f))$ to find $H_{P/(f)}(d)$ for all $d$.
3. Check in lex that $S(f, g)$ has a standard representation for $f = xz - y^2$ and $g = xw - yz$.
:::
