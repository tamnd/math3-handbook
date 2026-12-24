---
title: Vector spaces over a field
---

A vector space over a field $F$ is defined by the eight rules of @def:vector-space, with scalars taken from $F$. A1, Section 4.7 made this change and noted that elimination works with no other change. In this volume $F$ is always a field, and "space" means a vector space over $F$. When two fields are in play, we say "space over $F$" or "$F$-space". This section collects the examples that the rest of the volume uses, and it looks at the smallest planes there are.

## The standard examples

The lists $F^n$ of $n$ elements of $F$, with the operations entry by entry, form a space. So do the matrices $F^{m \times n}$. For any set $X$, the functions from $X$ to $F$ form a space $F^X$, with $(f + g)(x) = f(x) + g(x)$ and $(cf)(x) = cf(x)$. Two cases of $F^X$ come back often: $X = \{1, \dots, n\}$ gives $F^n$, and $X = \mathbb{N} = \{0, 1, 2, \dots\}$ gives the sequences $F^{\mathbb{N}}$.

The polynomials $F[x]$ form a space, with the sum and the multiple taken coefficient by coefficient. It is a subspace of the sequences, if we read a polynomial as the sequence $(a_0, a_1, a_2, \dots)$ of its coefficients, which is zero from some place on.

::: pitfall pit:fld-polynomial-function (A polynomial is not its function)
Over $\mathbb{R}$, two different polynomials have different values at some point, so A1 could identify a polynomial with its function. Over a finite field this fails. In $\mathbb{F}_2[x]$, the polynomial $x^2 + x$ is not zero, but its value is $0$ at $x = 0$ and $1 + 1 = 0$ at $x = 1$. So it gives the zero function on $\mathbb{F}_2$. In this volume a polynomial is its list of coefficients, and $x^2 + x \neq 0$ in $\mathbb{F}_2[x]$.
:::

A field is a space over each of its subfields. If $F$ is a subfield of $K$, the elements of $K$ add, and the product $ca$ with $c$ in $F$ and $a$ in $K$ is a multiple. The rules of a space are rules of the field $K$. So $\mathbb{C}$ is a space over $\mathbb{R}$, $\mathbb{R}$ is a space over $\mathbb{Q}$, and $\mathbb{Q}(\sqrt{2})$ is a space over $\mathbb{Q}$ with the basis $1$, $\sqrt{2}$. These spaces are the subject of @sec:fld-change-of-field.

## Elimination over any field

Gauss-Jordan elimination (@alg:gauss-jordan) adds multiples of rows and divides by pivots. It uses no other fact about the numbers, so it runs over any field with the arithmetic of that field. The Go version below takes the field as a parameter. A `Field[E]` is anything with the operations `Zero`, `One`, `Add`, `Neg`, `Mul`, `Inv` and `IsZero` on elements of type `E`. The package has two fields: `Fp`, the integers modulo a prime, and `Q`, the exact rational numbers of `math/big`.

::: algorithm alg:fld-rref (Reduced row echelon form over a field)
1. set $\mathit{row} = 1$
2. for each column $\mathit{col}$, from left to right
3. | find a row $k \ge \mathit{row}$ with a nonzero entry in $\mathit{col}$; if there is none, go on to the next column
4. | swap rows $k$ and $\mathit{row}$, and divide row $\mathit{row}$ by its pivot
5. | subtract multiples of row $\mathit{row}$ from all other rows, to clear the column
6. | record $\mathit{col}$ as a pivot column, and add 1 to $\mathit{row}$
7. return the matrix and the pivot columns
:::

```go file=examples/A2/field/field.go region=rref
var pivots []int
row := 0
for col := 0; row < len(r) && col < len(r[0]); col++ {
    k := row // find a nonzero entry at or below row in this column
    for k < len(r) && f.IsZero(r[k][col]) {
        k++
    }
    if k == len(r) {
        continue // no pivot in this column
    }
    r[row], r[k] = r[k], r[row]
    inv := f.Inv(r[row][col])
    for j := range r[row] { // make the pivot 1
        r[row][j] = f.Mul(inv, r[row][j])
    }
    for i := range r { // clear the column above and below
        if i != row && !f.IsZero(r[i][col]) {
            c := f.Neg(r[i][col])
            for j := range r[i] {
                r[i][j] = f.Add(r[i][j], f.Mul(c, r[row][j]))
            }
        }
    }
    pivots = append(pivots, col)
    row++
}
```

::: example ex:fld-system-f5 (A system over the field with five elements)
Solve over $\mathbb{F}_5$:
$$ x + 2y + 3z = 1 , \qquad 2x + y + z = 0 , \qquad 3x + y = 2 . $$
Subtract 2 times row 1 from row 2, and 3 times row 1 from row 3. Modulo 5 this gives
$$ \left[\begin{array}{ccc|c} 1 & 2 & 3 & 1 \\ 0 & 2 & 0 & 3 \\ 0 & 0 & 1 & 4 \end{array}\right] , $$
since for example the second entry of row 2 is $1 - 2 \cdot 2 = -3 = 2$ and the third entry of row 3 is $0 - 3 \cdot 3 = -9 = 1$. The inverse of 2 is 3, so row 2 times 3 gives $y = 9 = 4$. Row 3 says $z = 4$. Then $x = 1 - 2 \cdot 4 - 3 \cdot 4 = -19 = 1$. The one solution is $(1, 4, 4)$, and the Go test checks it in each equation: for the second, $2 + 4 + 4 = 10 = 0$.
:::

The rank of a matrix depends on the field. A matrix of integers is a matrix over $\mathbb{Q}$ and, after reduction, over each $\mathbb{F}_p$. Elimination over $\mathbb{F}_p$ is elimination over $\mathbb{Q}$ with the remainders kept, as long as no pivot is a multiple of $p$. When a pivot is a multiple of $p$, the rank modulo $p$ can drop.

::: example ex:fld-rank-depends (A rank that depends on the field)
The Vandermonde matrix on the numbers 1, 2 and 6 is
$$ A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & 4 \\ 1 & 6 & 36 \end{bmatrix} , \qquad \det A = (2 - 1)(6 - 1)(6 - 2) = 20 . $$
Over $\mathbb{Q}$ its rank is 3. Over $\mathbb{F}_5$ the number 6 becomes 1 and 36 becomes 1, so rows 1 and 3 are equal, and the rank is 2. Over $\mathbb{F}_2$ the rows are $(1, 1, 1)$, $(1, 0, 0)$, $(1, 0, 0)$, and the rank is again 2. Over $\mathbb{F}_3$ and $\mathbb{F}_7$ the rank is 3, since 3 and 7 do not divide 20. In general, let $r$ be the rank over $\mathbb{Q}$. The rank over $\mathbb{F}_p$ is at most $r$, and it is smaller only for the primes $p$ that divide every $r \times r$ minor, here only 2 and 5.
:::

## The plane over a finite field

The space $\mathbb{F}_q^2$, for a finite field with $q$ elements, has $q^2$ points. A line through the origin is the span of one nonzero vector $v$, the $q$ multiples $tv$. Two nonzero vectors give the same line when one is a multiple of the other, and each line holds $q - 1$ nonzero vectors. So the plane has
$$ \frac{q^2 - 1}{q - 1} = q + 1 $$
lines through the origin. For $\mathbb{F}_3$ this is 4, the four lines of @fig:fld-opening. A line in general is a set $p + \operatorname{span}(v)$, a line through the origin moved by a point $p$. The moved copies of one line through the origin are parallel: they do not meet, and together they cover the plane. Each line through the origin has $q^2 / q = q$ copies, so the plane over $\mathbb{F}_q$ has $q(q + 1)$ lines, 12 for $q = 3$. @fig:fld-finite-plane-lines shows all 12.

::: figure fig:fld-finite-plane-lines {fig=a2-fld-finite-plane-lines width=0.95}
The twelve lines of the plane over $\mathbb{F}_3$, in four classes of parallel lines. In each panel the three lines with one direction are drawn in three colours, and together they cover the nine points. Two lines of different panels meet in exactly one point.
:::

The picture shows the axioms of a finite geometry. Two points lie on exactly one line, and two lines with different directions meet in exactly one point. The proofs solve a $2 \times 2$ system, as over $\mathbb{R}$. Such planes are used to design experiments, and @exr:fld-plane-design counts their parts.

::: check chk:fld-spaces
1. List the points of the line through $(0, 0)$ and $(1, 3)$ in $\mathbb{F}_5^2$. How many lines through the origin does $\mathbb{F}_5^2$ have?
2. Find a nonzero polynomial in $\mathbb{F}_3[x]$ whose function on $\mathbb{F}_3$ is zero.
3. What is the rank of $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ over $\mathbb{Q}$, over $\mathbb{F}_2$ and over $\mathbb{F}_3$?
:::
