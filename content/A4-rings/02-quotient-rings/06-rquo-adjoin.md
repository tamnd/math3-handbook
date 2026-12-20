---
title: New fields from old
---

A polynomial over a field may have no root in that field. The polynomial $x^2 + 1$ has no real root, and $x^2 + x + 1$ has no root in $\mathbb{F}_2$. The quotient construction makes a larger field in which the polynomial has a root. The root is the class of $x$. This section builds such fields and computes in them.

Throughout, $F$ is a field. Recall from A2, Chapter 5 that a polynomial $f \in F[x]$ of degree at least 1 is [[irreducible-polynomial|irreducible]] if it is not a product of two polynomials of smaller degree.

## Which quotients of F[x] are fields

::: proposition prop:rquo-irreducible-maximal (Irreducible polynomials give fields)
Let $f \in F[x]$ have degree $n \geq 1$. The following are equivalent:

1. $f$ is irreducible;
2. $(f)$ is a maximal ideal of $F[x]$;
3. $F[x]/(f)$ is a field;
4. $F[x]/(f)$ is a domain.
:::

::: proof
Parts 2 and 3 are equivalent by @thm:rquo-prime-maximal, and a field is a domain.

Suppose that $f$ is irreducible, and let $g \notin (f)$. A monic divisor of $f$ is $1$ or a constant multiple of $f$, so the gcd $d$ of $f$ and $g$ (@def:minp-gcd) is $1$ or $f$ divided by its leading coefficient. The second case is not possible, since $f$ does not divide $g$. So $d = 1$, and by @prop:minp-bezout there are $s$ and $t$ in $F[x]$ with
$$ sf + tg = 1 . $$
In $F[x]/(f)$ the class of $sf$ is zero, so $\bar t \bar g = \bar 1$. So each nonzero class has an inverse, and $F[x]/(f)$ is a field.

Suppose that $f$ is not irreducible, say $f = gh$ with $g$ and $h$ of degree between 1 and $n - 1$. The classes $\bar g$ and $\bar h$ are not zero, since $f$ does not divide a nonzero polynomial of smaller degree. But $\bar g \bar h = \bar f = \bar 0$. So $F[x]/(f)$ is not a domain.
:::

::: lean prop:rquo-irreducible-maximal
:::

The proof is also a method. To invert $\bar g$, run the [[extended-euclidean-algorithm|extended Euclidean algorithm]] on $f$ and $g$, and read off $t$.

## Kronecker's construction

::: theorem thm:rquo-adjoin-root (A field with a root)
Let $f \in F[x]$ be irreducible of degree $n$. Let $K = F[x]/(f)$, and let $\alpha = x + (f)$ be the class of $x$. Then:

1. $K$ is a field;
2. the map $F \to K$, $a \mapsto a + (f)$, is a one to one ring homomorphism, so $K$ contains a copy of $F$;
3. $f(\alpha) = 0$ in $K$;
4. the elements $1, \alpha, \dots, \alpha^{n-1}$ form a basis of $K$ over $F$, so $[K : F] = n$.
:::

::: proof
1. This is @prop:rquo-irreducible-maximal.
2. The map is the inclusion $F \to F[x]$ followed by the quotient map, so it is a ring homomorphism. Its source is a field and $K$ is not the zero ring, so it is one to one by @prop:rng-hom-from-field.
3. The quotient map $\pi$ is a ring homomorphism, so $f(\pi(x)) = \pi(f(x))$. That is, $f(\alpha) = \overline{f} = \bar 0$.
4. This is @prop:quo-polys-mod-p: the classes of $1, x, \dots, x^{n-1}$ form a basis of $F[x]/(f)$.
:::

::: lean thm:rquo-adjoin-root
:::

We identify $F$ with its copy in $K$, and we write $K = F(\alpha)$. The class $\alpha$ is an **adjoined root** of $f$. Each element of $K$ is $a_0 + a_1\alpha + \cdots + a_{n-1}\alpha^{n-1}$ for exactly one choice of $a_i$ in $F$. To multiply two elements, multiply them as polynomials in $\alpha$ and then reduce with the rule $f(\alpha) = 0$. The number $n$ is the [[extension-degree|degree]] of $K$ over $F$.

::: corollary cor:rquo-root-exists (Every polynomial has a root somewhere)
Let $g \in F[x]$ have degree at least 1. Then there is a field $K$ that contains $F$ in which $g$ has a root.
:::

::: proof
An irreducible factor $f$ of $g$ exists: take a factor of $g$ of the least degree $\geq 1$. Then $f$ has a root $\alpha$ in $K = F[x]/(f)$ by @thm:rquo-adjoin-root, and $g(\alpha) = 0$ since $f$ divides $g$.
:::

::: lean cor:rquo-root-exists
:::

Repeat the corollary, one root at a time, and $g$ splits into linear factors over a large enough field. A5 starts from this point.

::: example ex:rquo-q-sqrt2 (The field $\mathbb{Q}(\sqrt 2)$)
The polynomial $x^2 - 2$ has no rational root, and a polynomial of degree 2 with no root is irreducible. So $K = \mathbb{Q}[x]/(x^2 - 2)$ is a field with the basis $1, \alpha$ and the rule $\alpha^2 = 2$. Evaluation at $\sqrt 2$ maps $\mathbb{Q}[x]$ into $\mathbb{R}$. Its kernel contains the maximal ideal $(x^2 - 2)$ and is not all of $\mathbb{Q}[x]$, so the kernel is $(x^2 - 2)$. So
$$ \mathbb{Q}[x]/(x^2 - 2) \cong \mathbb{Q}(\sqrt 2) = \{a + b\sqrt 2 : a, b \in \mathbb{Q}\} . $$
To invert $1 + \alpha$, divide: $x^2 - 2 = (x + 1)(x - 1) - 1$. So $1 = (x + 1)(x - 1) - (x^2 - 2)$, and $(1 + \alpha)^{-1} = \alpha - 1$.
:::

## Finite fields

For $F = \mathbb{F}_p$ and $f$ irreducible of degree $n$, the field $\mathbb{F}_p[x]/(f)$ has $p^n$ elements, one for each choice of the $n$ coefficients $a_0, \dots, a_{n-1}$. A polynomial of degree 2 or 3 over a field is irreducible exactly when it has no root, since a factorization would have a factor of degree 1. Over $\mathbb{F}_p$ we test the $p$ elements one by one.

::: example ex:rquo-f4 (A field with four elements)
The polynomial $x^2 + x + 1$ over $\mathbb{F}_2$ takes the value 1 at both 0 and 1, so it is irreducible. The field $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$ has the four elements $0$, $1$, $\alpha$ and $\alpha + 1$, with the rule $\alpha^2 = \alpha + 1$, since $-1 = 1$ in $\mathbb{F}_2$. For example,
$$ \alpha(\alpha + 1) = \alpha^2 + \alpha = 2\alpha + 1 = 1, \qquad (\alpha + 1)^2 = \alpha^2 + 2\alpha + 1 = \alpha . $$
@fig:rquo-f4-table gives both tables. The ring $\mathbb{Z}/4$ also has four elements, but it is not a field, since $\bar 2 \cdot \bar 2 = \bar 0$. In $\mathbb{F}_4$ we have $1 + 1 = 0$, so its additive group is $\mathbb{Z}/2 \times \mathbb{Z}/2$, not $\mathbb{Z}/4$.
:::

::: figure fig:rquo-f4-table {fig=a4-rquo-f4-table width=0.9}
The tables of $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$, with $\alpha$ the class of $x$. Left: the sum. Each element is its own negative, so the diagonal is $0$. Right: the product. Each nonzero row holds each nonzero element once, so each nonzero element has an inverse.
:::

::: example ex:rquo-f8 (A field with eight elements)
The polynomial $x^3 + x + 1$ over $\mathbb{F}_2$ has the value 1 at 0 and at 1, and it has degree 3, so it is irreducible. In $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ the rule is $\alpha^3 = \alpha + 1$. The powers of $\alpha$ are
$$ 1, \ \alpha, \ \alpha^2, \ \alpha^3 = \alpha + 1, \ \alpha^4 = \alpha^2 + \alpha, \ \alpha^5 = \alpha^2 + \alpha + 1, \ \alpha^6 = \alpha^2 + 1, $$
and $\alpha^7 = \alpha^3 + \alpha = 1$. These seven powers are the seven nonzero elements. So the group of units of $\mathbb{F}_8$ is cyclic of order 7, generated by $\alpha$, and products are easy: $\alpha^i \alpha^j = \alpha^{i + j}$ with $i + j$ taken modulo 7. For example, $(\alpha^2 + 1)^{-1} = \alpha^{-6} = \alpha$, and indeed $\alpha(\alpha^2 + 1) = \alpha^3 + \alpha = 1$.
:::

::: example ex:rquo-f9 (A field with nine elements)
Over $\mathbb{F}_3$, the polynomial $x^2 + 1$ takes the values $1$, $2$, $2$ at $0$, $1$, $2$. So it is irreducible, and $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ is a field with the rule $\alpha^2 = -1 = 2$. Here $\alpha$ has order 4, so its powers miss four of the eight nonzero elements. The element $\beta = 1 + \alpha$ does better:
$$ \beta^2 = 1 + 2\alpha + \alpha^2 = 2\alpha, \qquad \beta^4 = (2\alpha)^2 = 4\alpha^2 = -4 = 2, \qquad \beta^8 = 4 = 1 . $$
So $\beta$ has order 8, and its powers are all the nonzero elements (@fig:rquo-f9-cycle). By @ex:rquo-two-steps, $\mathbb{Z}[i]/(3) \cong \mathbb{F}_9$. So $(3)$ is a maximal ideal of $\mathbb{Z}[i]$.
:::

::: figure fig:rquo-f9-cycle {fig=a4-rquo-f9-cycle width=0.75}
The eight nonzero elements of $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ on a circle, as the powers $\beta^k$ of $\beta = 1 + \alpha$. Each arrow is multiplication by $\beta$. The even powers, $1$, $2\alpha$, $2$ and $\alpha$, are the squares.
:::

Over $\mathbb{F}_5$, $x^2 + 1 = (x - 2)(x + 2)$, so $\mathbb{Z}[i]/(5)$ is not a field: there $(2 + i)(2 - i) = 0$. A field with 25 elements comes from $x^2 + 2$, which has no root in $\mathbb{F}_5$.

::: example ex:rquo-f2-not-field (A quotient with a zero divisor)
Over $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, since $2x = 0$. In $\mathbb{F}_2[x]/(x^2 + 1)$ the class $\alpha + 1$ is not zero, but $(\alpha + 1)^2 = 0$. So it is a [[nilpotent-element|nilpotent element]], and the quotient is not a domain.
:::

## Computing in the quotient

The Go package `examples/A4/fpoly` computes in $\mathbb{F}_p[x]$ and in its quotients. A polynomial is a slice of coefficients modulo $p$, with the constant term first. Each operation in $\mathbb{F}_p[x]/(f)$ reduces its result by division with remainder.

::: algorithm alg:rquo-divmod (Division with remainder over a prime field)
1. let $m = \deg g$ and let $u$ be the inverse modulo $p$ of the leading coefficient of $g$
2. set $q = 0$ and $r = f$
3. while $\deg r \geq m$
4. | let $k = \deg r - m$ and $a = u \cdot (\text{leading coefficient of } r)$
5. | add $a x^k$ to $q$, and replace $r$ by $r - a x^k g$
6. return $q$ and $r$
:::

```go file=examples/A4/fpoly/fpoly.go region=divmod
for r.Deg() >= m {
    k := r.Deg() - m      // the degree of the next term of q
    a := r.Lead() * u % p // its coefficient
    qc[k] = a
    for j, b := range g.C { // r = r - a x^k g
        r.C[j+k] = mod(r.C[j+k]-a*b, p)
    }
    r.C = trim(r.C) // the term of degree k + m is now 0
}
```

Each pass of the loop removes the leading term of $r$, so $\deg r$ drops and the loop ends. At the end $f = qg + r$ with $\deg r < m$. For example, over $\mathbb{F}_3$ the algorithm gives
$$ x^4 + 1 = (x^2 + 2)(x^2 + 1) + 2 . $$
So in $\mathbb{F}_9$ we have $\alpha^4 + 1 = 2$, which agrees with $\alpha^4 = 1$.

::: algorithm alg:rquo-quotient-field (The inverse in $\mathbb{F}_p[x]/(f)$)
1. run the extended Euclidean algorithm on $a$ and $f$, to get $d$, $s$ and $t$ with $sa + tf = d$ and $d$ monic
2. if $\deg d \geq 1$
3. | return "no inverse": $d$ is a common factor of $a$ and $f$
4. return the remainder of $s$ on division by $f$
:::

```go file=examples/A4/fpoly/quotient.go region=inverse
d, s, _ := ExtGCD(a, q.F) // s a + t f = d
if d.Deg() != 0 {
    return Poly{}, false // d is a factor of f of degree at least 1
}
return q.Reduce(s), true // d = 1, so s a = 1 modulo f
```

If $d$ has degree at least 1, then $a$ and $f / d$ have degrees less than $\deg f$, and $a \cdot (f/d)$ is a multiple of $f$. So $\bar a$ is a zero divisor. The type `Quotient` also builds the tables, finds the order of an element, and tests whether the quotient is a field.

The tests of the package check that the quotients for $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ and $\mathbb{F}_{25}$ are fields, and that $\mathbb{F}_2[x]/(x^2 + 1)$ has a zero divisor. They also check @prop:rquo-irreducible-maximal for every monic $f$ of degree at most 3 over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$.

::: check chk:rquo-adjoin
1. Is $x^2 + 1$ irreducible over $\mathbb{F}_7$? Is $\mathbb{Z}[i]/(7)$ a field?
2. In $\mathbb{F}_8$ of @ex:rquo-f8, compute $(\alpha + 1)(\alpha^2 + \alpha)$ with the table of powers.
3. In $\mathbb{Q}(\sqrt 2)$, find the inverse of $3 + \sqrt 2$.
4. How many elements has $\mathbb{F}_3[x]/(x^3 + 2x + 1)$, if it is a field?
:::
