---
title: Computing with extensions
---

@cor:lunr-structure gives a data type for the elements of a finite extension $L$ of $\mathbb{Q}_p$. We store the unramified step by a monic polynomial $A(z)$ of degree $f$ that is irreducible modulo $p$. We store the second step by an Eisenstein polynomial $g(x)$ of degree $e$ over $K_f$. An element of $\mathcal{O}_L$ is then
$$ x = \sum_{j = 0}^{e - 1} \sum_{i = 0}^{f - 1} c_{ij}z^i\Pi^j , \qquad c_{ij} \in \mathbb{Z}_p . $$ {#eq:lunr-digits}
We keep the $c_{ij}$ modulo $p^N$. So we know $x$ modulo $\Pi^{eN}$.

::: algorithm alg:lunr-arithmetic (Arithmetic in two steps)
Input: $p$, $N$, the polynomials $A(z)$ and $g(x)$, and elements $x, y \in \mathcal{O}_L$ as in @eq:lunr-digits.

1. *Sum.* Add the numbers $c_{ij}$ modulo $p^N$.
2. *Product.* Multiply as polynomials in $\Pi$, with coefficients in $\mathbb{Z}[z]/(A)$. Then replace $\Pi^d$ for $d = 2e - 2, \dots, e$ by $\Pi^{d - e} \cdot (\Pi^e - g(\Pi))$.
3. *Valuation.* $v_L(x) = \min_{i, j} \bigl( e\,v_p(c_{ij}) + j \bigr)$.
4. *Inverse of a unit.* Start with $y_0 = x^{q - 2}$, where $q = p^f$. Repeat $y \leftarrow y(2 - xy)$ until $xy = 1$ modulo $p^N$.
:::

Why is the valuation correct? The classes of $1, z, \dots, z^{f - 1}$ are a basis of $\ell$. So the row $\sum_i c_{ij}z^i$ has the valuation $\min_i v_p(c_{ij})$ with respect to $p$. The rows, multiplied by $\Pi^j$, have different valuations modulo $e$. So the smallest one is the valuation of the sum. In step 4 we have $x^{q - 1} \equiv 1 \pmod \Pi$, and $1 - xy(2 - xy) = (1 - xy)^2$. So the number of correct digits doubles in each step. An element that is not a unit is $\Pi^mu$ with a unit $u$, and we invert $u$.

```go file=examples/T5/extensions/extensions.go region=mul
// Mul multiplies two elements: first as polynomials in Pi, then it replaces
// each power Pi^d with d >= E from the top down by the Eisenstein polynomial.
func (k *Field) Mul(x, y Elem) Elem {
    r := make(Elem, 2*k.E-1)
    for d := range r {
        r[d] = make([]int, k.F)
    }
    add := func(d, sign int, row []int) {
        for i, c := range row {
            r[d][i] = k.mod(r[d][i] + sign*c)
        }
    }
    for i := range x {
        for j := range y {
            add(i+j, 1, k.mulLow(x[i], y[j]))
        }
    }
    for d := 2*k.E - 2; d >= k.E; d-- {
        for j, g := range k.G {
            add(d-k.E+j, -1, k.mulLow(r[d], g))
        }
    }
    return r[:k.E]
}

// Val is the valuation v_L(x), at most E*N.
func (k *Field) Val(x Elem) int {
    v := k.E * k.N
    for j, row := range x {
        if low := k.low(row); low < k.N {
            v = min(v, k.E*low+j)
        }
    }
    return v
}
```

::: example ex:lunr-arithmetic (Three small computations)
Let $L = \mathbb{Q}_2(z, \Pi)$ with $z^2 + z + 1 = 0$ and $\Pi^3 = 2$. So $e = 3$, $f = 2$ and $q = 4$.

The element $x = 2z + \Pi^2$ has $c_{10} = 2$ and $c_{02} = 1$. So $v_L(x) = \min(3, 2) = 2$.

The element $1 + z + \Pi$ is a unit, because the class of $1 + z$ in $\mathbb{F}_4$ is not $0$. The element $1 + z + z^2 + \Pi$ is $\Pi$.

For the inverse of $1 + \Pi$ we use $(1 + \Pi)(1 - \Pi + \Pi^2) = 1 + \Pi^3 = 3$. So the inverse is $\frac13(1 - \Pi + \Pi^2)$, and $\frac13 = \dots 10101011_2$ in $\mathbb{Z}_2$. The program finds the same digits.
:::

## A list of fields

When do two Eisenstein polynomials $g(x)$ and $h(x)$ of the same degree give isomorphic fields? Exactly if $h(x)$ has a root in the field $L$ of $g(x)$. The number of these roots tells more: for $h = g$ it is the number of automorphisms of $L$. So we need a method to count roots in $\mathcal{O}_L$.

::: algorithm alg:lunr-roots (Roots in the ring of integers)
Input: a monic separable polynomial $h(x)$ over $\mathbb{Z}_p$, and $L$. Output: the number of roots of $h(x)$ in $\mathcal{O}_L$. Start with $m = 1$ and the $q$ classes $t$ modulo $\Pi$.

1. If $v_L(h(t)) < m$, then the class has no root.
2. If $v_L(h(t)) > 2v_L(h'(t))$ and $m > v_L(h'(t))$, then decide by Newton's method. The class of $t$ modulo $\Pi^m$ contains exactly one root if $v_L(h(t)) - v_L(h'(t)) \geq m$, and no root otherwise.
3. Else replace the class by its $q$ subclasses modulo $\Pi^{m + 1}$.
:::

Step 1 is correct because $h(\xi) \equiv h(t) \pmod{\Pi^m}$ for each $\xi$ in the class. In step 2 @prop:lhen-newton gives exactly one root $\xi$ with $v_L(\xi - t) > v_L(h'(t))$, and $v_L(\xi - t) = v_L(h(t)) - v_L(h'(t))$. All points of the class satisfy the inequality, since $m > v_L(h'(t))$. The algorithm stops, because $h(x)$ is separable: near a root $v_L(h'(t))$ is constant, and far from all roots $v_L(h(t))$ is bounded.

::: example ex:lunr-roots-trace (The algorithm by hand)
Take $L = \mathbb{Q}_2$, so $\Pi = 2$ and $q = 2$.

*The polynomial $h(x) = x^2 - 17$.* The class $t = 0$ modulo $2$ has $v(h(0)) = 0 < 1$, so it has no root. For $t = 1$ we have $h(1) = -16$ and $h'(1) = 2$, with the valuations $4$ and $1$. Here $4 > 2 \cdot 1$, but $m = 1$ is not larger than $1$. So we go to $m = 2$ with the classes $1$ and $3$ modulo $4$. For $t = 1$ the difference is $4 - 1 = 3 \geq 2$, so this class has one root. For $t = 3$ we have $h(3) = -8$ and $h'(3) = 6$, with the difference $3 - 1 = 2 \geq 2$. So this class has also one root, and the output is $2$.

*The polynomial $h(x) = x^2 - 5$.* Again only $t = 1$ stays for $m = 1$. For $m = 2$ we have $h(1) = -4$ and $h(3) = 4$. Both valuations are $2$, and $2 > 2 \cdot 1$ is false. So we go to $m = 3$ with the classes $1, 5, 3, 7$ modulo $8$. The values $-4, 20, 4, 44$ all have the valuation $2 < 3$. So the output is $0$, and $5$ is not a square in $\mathbb{Q}_2$.

Without the condition $m > v_L(h'(t))$ the class $t = 1$ modulo $2$ of the first polynomial would give the answer one root, and this is wrong.
:::

To list the totally ramified extensions of $\mathbb{Q}_p$ of degree $n$, we go through the Eisenstein polynomials with coefficients modulo $p^m$. We keep a polynomial if it has no root in a field that we already have. How do we know that $m$ is large enough and the list is complete? The mass formula answers this question. If the sum over the list is $n$, then nothing is missing.

```go file=examples/T5/extensions/extensions.go region=list
// Class is a class of isomorphic totally ramified extensions of Q_p.
type Class struct {
    G      []int // an Eisenstein polynomial, lowest degree first, without the 1
    D      int   // the number d(L)
    Aut    int   // the number of automorphisms
    Number int   // how many polynomials of the search give this class
}

// List goes through the Eisenstein polynomials of degree n with coefficients
// modulo p^m and puts each into a class: g belongs to the class of L exactly
// if g has a root in L.
func List(p, n, m, prec int) ([]Class, error) {
    var classes []Class
    var fields []*Field
    for _, g := range eisenstein(p, n, m) {
        d, found := D(p, g), false
        for i := range classes {
            if classes[i].D != d {
                continue
            }
            r, err := fields[i].Roots(g)
            if err != nil {
                return nil, err
            }
            if r > 0 {
                classes[i].Number++
                found = true
                break
            }
        }
        if found {
            continue
        }
        rows := make([][]int, n)
        for j, c := range g {
            rows[j] = []int{c}
        }
        k, err := New(p, prec, []int{0}, rows)
        if err != nil {
            return nil, err
        }
        aut, err := k.Roots(g)
        if err != nil {
            return nil, err
        }
        classes, fields = append(classes, Class{g, d, aut, 1}), append(fields, k)
    }
    return classes, nil
}
```

::: example ex:lunr-cubic-three (The cubic extensions of $\mathbb{Q}_3$)
One cubic extension is unramified. For the totally ramified ones we take $n = 3$ and coefficients modulo $27$. There are $6$ values for $a_0$ and $9$ values each for $a_1$ and $a_2$, so $486$ polynomials. The program finds nine classes.

| polynomial | $d(L)$ | automorphisms | subfields | sum of the terms | description |
| --- | --- | --- | --- | --- | --- |
| $x^3 + 3x + 3$ | $3$ | $1$ | $3$ | $1$ | $\mathbb{Q}_3(\sqrt[3]2)$ |
| $x^3 + 6x + 3$ | $3$ | $1$ | $3$ | $1$ | the closure contains $\sqrt3$ |
| $x^3 + 3x^2 + 3$ | $4$ | $1$ | $3$ | $\frac13$ | the closure contains $\sqrt{-1}$ |
| $x^3 - 3x^2 + 3$ | $4$ | $3$ | $1$ | $\frac19$ | cyclic, in $\mathbb{Q}_3(\zeta_9)$ |
| $x^3 - 3x^2 + 12$ | $4$ | $3$ | $1$ | $\frac19$ | cyclic |
| $x^3 - 3x^2 + 21$ | $4$ | $3$ | $1$ | $\frac19$ | cyclic |
| $x^3 - 3$ | $5$ | $1$ | $3$ | $\frac19$ | $\mathbb{Q}_3(\sqrt[3]3)$ |
| $x^3 - 6$ | $5$ | $1$ | $3$ | $\frac19$ | $\mathbb{Q}_3(\sqrt[3]6)$ |
| $x^3 - 12$ | $5$ | $1$ | $3$ | $\frac19$ | $\mathbb{Q}_3(\sqrt[3]{12})$ |

The sum of the terms is $1 + 1 + \frac13 + 3 \cdot \frac19 + 3 \cdot \frac19 = 3$. So the list is complete. With the unramified field there are ten classes and $22$ subfields of $\bar{\mathbb{Q}}_3$.

The fourth and fifth column follow from $d(L)$ and the number of automorphisms. The last column comes from the discriminant of the polynomial. If $L$ has no automorphisms except the identity, then the closure has the group $S_3$ and contains the square root of the discriminant. For example, $x^3 + 3x^2 + 3$ has the discriminant $-567 = -7 \cdot 81$, and $-7 \equiv -1 \pmod 3$. So the closure contains $\sqrt{-1}$, which generates the unramified quadratic extension.

There is one more check. T6 shows that the cyclic extensions of degree $3$ belong to the subgroups of index $3$ in $\mathbb{Q}_3^\times$. The group $\mathbb{Q}_3^\times/\mathbb{Q}_3^{\times3}$ has $9$ elements, so there are $4$ such subgroups. We found $3$ ramified cyclic fields and one unramified one.
:::

::: example ex:lunr-quartic-two (The totally ramified quartic extensions of $\mathbb{Q}_2$)
How many of them are there? We can answer without a list. Fix a number $d$ and add the shares @eq:lunr-share of all fields with $d(L) = d$. If $N_d$ is the number of these subfields of $\bar{\mathbb{Q}}_2$, then the polynomials with this $d$ have the share $\frac{N_d}4 \cdot 2^{-(d - 3)}$. So $N_d$ is $2^{d - 1}$ times this share.

Let $g(x) = x^4 + a_3x^3 + a_2x^2 + a_1x + a_0$ with $v = v_2$. By @eq:lunr-d-formula $d$ is the smallest of the numbers $4v(a_1)$, $4v(a_2) + 5$, $4v(a_3) + 2$ and $11$.

| $d$ | condition | share | subfields $N_d$ |
| --- | --- | --- | --- |
| $4$ | $v(a_1) = 1$ | $\frac12$ | $4$ |
| $6$ | $v(a_1) \geq 2$ and $v(a_3) = 1$ | $\frac14$ | $8$ |
| $8$ | $v(a_1) = 2$ and $v(a_3) \geq 2$ | $\frac18$ | $16$ |
| $9$ | $v(a_1) \geq 3$, $v(a_3) \geq 2$ and $v(a_2) = 1$ | $\frac1{16}$ | $16$ |
| $10$ | $v(a_1) \geq 3$, $v(a_2) \geq 2$ and $v(a_3) = 2$ | $\frac1{32}$ | $16$ |
| $11$ | $v(a_1) \geq 3$, $v(a_2) \geq 2$ and $v(a_3) \geq 3$ | $\frac1{32}$ | $32$ |

So there are $92$ subfields. A program that lists the fields must find the same number for each $d$, and not only the same sum. For degree $3$ over $\mathbb{Q}_3$ the same argument gives $6$, $6$ and $9$ subfields with $d(L) = 3, 4, 5$, as in the table of the last example.
:::

::: check chk:lunr-computing
1. Let $L$ be as in @ex:lunr-arithmetic. Compute $v_L(4 + 2\Pi + 2z\Pi^2)$ and $\Pi^2 \cdot \Pi^2$ in the basis.
2. Count the roots of $x^2 + x + 1$ in $\mathbb{Q}_2(\sqrt[3]2)$ and in $\mathbb{Q}_7$ by @alg:lunr-roots.
3. A search modulo $9$ for the cubic extensions of $\mathbb{Q}_3$ finds only seven classes, with the sum $\frac{25}9$. Exactly one of the missing classes has $d(L) = 5$. What is $d(L)$ for the other missing classes, and how many are there?
:::
