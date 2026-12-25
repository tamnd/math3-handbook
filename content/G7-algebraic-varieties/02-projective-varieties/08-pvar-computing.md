---
title: Counting points
---

## Points over a finite field

Over a finite field we can count the points of every variety. Let $\mathbb{F}_q$ be the field with $q$ elements. It is not algebraically closed, so theorems that need zeros, such as @thm:pvar-nullstellensatz, do not hold over it. The definition of projective space and the linear algebra do.

::: proposition prop:pvar-count-space (Points of projective space)
$\mathbb{P}^n(\mathbb{F}_q)$ has
$$ 1 + q + q^2 + \dots + q^n = \frac{q^{n + 1} - 1}{q - 1} $$ {#eq:pvar-count-space}
points. In particular a line has $q + 1$ points and the plane has $q^2 + q + 1$.
:::

::: proof
We count twice. First, there are $q^{n + 1} - 1$ nonzero vectors in $\mathbb{F}_q^{n + 1}$. Each point $[a]$ has the $q - 1$ coordinate vectors $\lambda a$ with $\lambda \ne 0$. This gives the quotient on the right.

Second, as in @eq:pvar-cells, projective space is the disjoint union of affine spaces of the dimensions $n, n - 1, \dots, 0$. The points of the piece of dimension $m$ are $[0 : \dots : 0 : 1 : a_1 : \dots : a_m]$ with $a_i$ in $\mathbb{F}_q$, and there are $q^m$ of them. This gives the sum on the left.
:::

::: lean prop:pvar-count-space
:::

For $q = 2$ the plane has $7$ points. It also has $7$ lines, because a line is given by the coefficients $[a : b : c]$ of its equation, up to a factor. Each line has $3$ points, and three lines pass through each point (@fig:pvar-fano).

::: figure fig:pvar-fano {fig=g7-pvar-fano width=0.5}
The seven points and seven lines of $\mathbb{P}^2(\mathbb{F}_2)$. The label $110$ means $[1 : 1 : 0]$. The three vectors on each line have the sum $0$. One of the lines is drawn as a circle.
:::

The picture is called the *Fano plane*. The circle is the line $x + y + z = 0$.

## Points of a conic

How many points has a conic over $\mathbb{F}_q$? The conic $xz = y^2$ has $q + 1$, since @prop:pvar-conic-line holds over every field. @thm:pvar-quadrics does not carry this number to the other conics of rank $3$ over $\mathbb{F}_q$, because its proof takes square roots.

::: proposition prop:pvar-count-conic (Points of a conic of rank 3) {lean="none: Mathlib has the number of solutions of quadratic equations over finite fields only through Gauss sums, not the q + 1 points of a conic in P^2"}
Let $q$ be odd, and let $Q(x, y, z)$ be a form of degree $2$ and rank $3$ over $\mathbb{F}_q$. Then the conic $Q = 0$ has exactly $q + 1$ points in $\mathbb{P}^2(\mathbb{F}_q)$.
:::

::: proof
*There is a point.* The diagonal form of a symmetric matrix exists over every field of characteristic not $2$ (A2, @thm:form-orthogonal-basis). So let $Q = ax^2 + by^2 + cz^2$ with $a, b, c \ne 0$. We look for a zero with $z = 1$, that is $ax^2 = -c - by^2$. The squares in $\mathbb{F}_q$ are $0$ and half of the $q - 1$ nonzero elements, so there are $(q + 1)/2$ of them. Then $ax^2$ takes $(q + 1)/2$ values, and $-c - by^2$ takes $(q + 1)/2$ values. Together these are $q + 1$ values in a set of $q$ elements. So the two sides have a common value.

*Lines through this point.* Change coordinates so that the point is $p = [1 : 0 : 0]$. Then $Q$ has no term $x^2$, and
$$ Q = x\,\ell(y, z) + g(y, z) $$ {#eq:pvar-through-point}
with a linear form $\ell$ and a form $g$ of degree $2$. If $\ell = 0$, then $Q$ does not contain $x$, and its rank is at most $2$. So $\ell \ne 0$. For each $[b : c] \in \mathbb{P}^1(\mathbb{F}_q)$ take the line through $p$ and $[0 : b : c]$. These are the $q + 1$ lines through $p$. The points of the line other than $p$ are $[t : b : c]$ with $t \in \mathbb{F}_q$. If $\ell(b, c) \ne 0$, exactly one $t$ satisfies $t\,\ell(b, c) + g(b, c) = 0$. This happens for $q$ of the lines.

For the last line $\ell(b, c) = 0$, and it contains a second point of the conic only if $g(b, c) = 0$. But then $\ell$ and $g$ have the common zero $[b : c]$, so $\ell$ divides $g$. Hence $Q = \ell \cdot (x + m)$ with a linear form $m$, and the rank is at most $2$. So the last line contains no second point, and the conic has $1 + q$ points.
:::

The last line in the proof is the tangent at $p$. The forms of lower rank have other counts.

- Rank $1$: a double line, with $q + 1$ points.
- Rank $2$, with a factorization over $\mathbb{F}_q$: two lines with one common point, so $2(q + 1) - 1 = 2q + 1$ points.
- Rank $2$, without a factorization over $\mathbb{F}_q$: in good coordinates $Q = a(y^2 - ez^2)$, where $e$ is not a square. The only point is $[1 : 0 : 0]$.

@exr:pvar-conics-f5 finds how often each case occurs for $q = 5$.

## Two programs

The first program finds the conic of @prop:pvar-five-points from the five linear equations for its six coefficients. By Cramer's rule the minors of size $5$ of the matrix, with alternating signs, are a solution. They are not all $0$ exactly when the five equations are independent.

::: algorithm alg:pvar-conic (The conic through five points)
Input: five points of $\mathbb{P}^2$ with integer coordinates. Output: the coefficients of $x^2, xy, y^2, xz, yz, z^2$ in the form $Q$ that vanishes at the points, or the answer that $Q$ is not unique.

1. Write the matrix with the row $(x^2, xy, y^2, xz, yz, z^2)$ for each point.
2. For $j = 0, \dots, 5$ let $q_j$ be $(-1)^j$ times the determinant without the column $j$. Count the columns from $0$.
3. If all $q_j$ are $0$, then the form is not unique. Otherwise divide by the greatest common divisor.
:::

```go file=examples/G7/projective/projective.go region=conic
g := 0
for j := range q { // the minor without the column j, with its sign
    var rows [][]int
    for _, p := range pts {
        rows = append(rows, without(monomials(p), j))
    }
    q[j] = det(rows)
    if j%2 == 1 {
        q[j] = -q[j]
    }
    g = gcd(g, q[j])
}
if g == 0 {
    return q, false // the five conditions are dependent
}
for j := range q {
    q[j] /= g
}
```

For the points of @ex:pvar-five-points the program returns $3xy + yz - 4xz$, up to the sign. By @prop:pvar-five-points the form fails to be unique, for five different points, only if four of them are on a line.

The second program counts points. It takes each point once, by the coordinate vector whose first nonzero entry is $1$, as in the second count of @prop:pvar-count-space.

::: algorithm alg:pvar-count (Points over $\mathbb{F}_p$)
Input: a number $n$, a prime $p$, and a form $f$ in $n + 1$ variables with integer coefficients. Output: the number of zeros of $f$ in $\mathbb{P}^n(\mathbb{F}_p)$.

1. For each place $i = 0, \dots, n$ take the vectors $(0, \dots, 0, 1, *, \dots, *)$ with the entry $1$ at the place $i$.
2. Run through the $p^{n - i}$ choices of the entries after the place $i$, and count those with $f \equiv 0 \pmod p$.
:::

With $f = 0$ the algorithm counts the whole space. The first two lines of the table agree with the two propositions.

| $p$ | $3$ | $5$ | $7$ | $11$ |
|---|---|---|---|---|
| points of $\mathbb{P}^2(\mathbb{F}_p)$ | $13$ | $31$ | $57$ | $133$ |
| points of $xz = y^2$ | $4$ | $6$ | $8$ | $12$ |
| points of $3xy + yz - 4xz = 0$ | $7$ | $6$ | $8$ | $12$ |

In the last line one number is different: for $p = 3$ the conic has $7$ points and not $4$. Here the rank is $2$: $3xy + yz - 4xz \equiv z(y - x) \pmod 3$ is a pair of lines, with $2 \cdot 3 + 1 = 7$ points.

::: check chk:pvar-computing
1. How many points has $\mathbb{P}^3(\mathbb{F}_2)$, and how many points has a plane in it?
2. How many points of $xz = y^2$ over $\mathbb{F}_7$ lie in the piece $x \ne 0$?
3. Over $\mathbb{F}_3$, how many points has $x^2 + y^2 = 0$ in the plane, and how many has $x^2 - y^2 = 0$?
:::
