---
title: Other fields and computing
---

The dictionary of @sec:avar-dictionary needs an algebraically closed field. This section shows what fails over $\mathbb{R}$ and over a finite field, and what can be computed there.

## Real points

Let $V_{\mathbb{R}}(f)$ be the set of the real zeros of a polynomial $f \in \mathbb{R}[x, y]$. @fig:avar-real shows it for $f = x^2 + y^2 - c$ and three values of $c$.

::: figure fig:avar-real {fig=g7-avar-real width=0.95}
The real points of $x^2 + y^2 = c$ for $c = 1$, $c = 0$ and $c = -1$: a circle, one point, no point. Over $\mathbb{C}$ the three zero sets are infinite, and the lines $x = a$ meet each of them in two points, except when $a^2 = c$.
:::

For $c = -1$ the ideal $(x^2 + y^2 + 1)$ is prime in $\mathbb{R}[x, y]$, and it is not the unit ideal, but its zero set is empty. For $c = 0$ the zero set is the origin, and the ideal of the origin is $(x, y)$, not $(x^2 + y^2)$. So prime ideals no longer correspond to irreducible closed sets. A maximal ideal need not come from a point either: the ideal $(x^2 + 1)$ of $\mathbb{R}[x]$ has the residue field $\mathbb{C}$.

A picture of real points can also mislead. The real zeros of $f = y^2 - x^2(x - 1)$ are the origin and a branch with $x \geq 1$. Yet $f$ is irreducible, even over $\mathbb{C}$, by @exr:avar-square-irreducible. Over $\mathbb{C}$ the isomorphism $(x, y) \mapsto (-x, iy)$ of the plane carries this curve to the nodal cubic, and the origin is its crossing point.

Over $\mathbb{R}$ every zero set of finitely many polynomials is the zero set of one, the sum of their squares. So $V_{\mathbb{R}}(x, y) = V_{\mathbb{R}}(x^2 + y^2)$. @exr:avar-real-one-equation shows for which fields a trick of this kind exists.

## Points over a finite field

Over $\mathbb{F}_q$ the polynomial $x^q - x$ vanishes at every element of the field and is not $0$. So a polynomial is more than its function on $\mathbb{F}_q$-points, and the ideal of the set $\mathbb{F}_q$ is $(x^q - x)$. All sets of points in $\mathbb{F}_q^n$ are finite, so all are closed. The topology carries no information.

What remains is to count. Let $f_1, \dots, f_r$ have coefficients in $\mathbb{F}_q$, and let $X = V(f_1, \dots, f_r)$ over the algebraic closure of $\mathbb{F}_q$. The points of $X$ with coordinates in $\mathbb{F}_q$ form the finite set $X(\mathbb{F}_q)$.

::: algorithm alg:avar-points (The points of a variety over $\mathbb{F}_p$)
Input: a prime number $p$, and polynomials $f_1, \dots, f_r$ in $n$ variables over $\mathbb{F}_p$. Output: the list of the points of $X(\mathbb{F}_p)$.

1. Start with the point $a = (0, \dots, 0)$.
2. If $f_1(a) = \dots = f_r(a) = 0$, add $a$ to the list.
3. Go to the next point in the order of the digits: increase the last coordinate by $1$, and at the value $p$ set it to $0$ and increase the coordinate before it. If the first coordinate reaches $p$, stop. Otherwise repeat step 2.
:::

```go file=examples/G7/affine/affine.go region=points
a := make([]int, n) // the point (0, ..., 0)
for {
    if allZero(fs, a, p) {
        out = append(out, slices.Clone(a))
    }
    i := n - 1
    for i >= 0 && a[i] == p-1 {
        a[i] = 0
        i--
    }
    if i < 0 {
        return out
    }
    a[i]++
}
```

The algorithm tests $p^n$ points, so it is only for small $p$ and $n$. The program gives this table.

| Variety | $p = 3$ | $p = 5$ | $p = 7$ | $p = 11$ | all odd $p$ |
|---|---|---|---|---|---|
| line $\mathbb{A}^1$ | 3 | 5 | 7 | 11 | $p$ |
| cusp $y^2 = x^3$ | 3 | 5 | 7 | 11 | $p$ |
| node $y^2 = x^3 + x^2$ | 2 | 4 | 6 | 10 | $p - 1$ |
| hyperbola $xy = 1$ | 2 | 4 | 6 | 10 | $p - 1$ |
| $\mathrm{SL}_2$ | 24 | 120 | 336 | 1320 | $p^3 - p$ |

The formulas have short proofs. The hyperbola has one point for each $x \neq 0$. The map $t \mapsto (t^2, t^3)$ of @ex:avar-cusp and its inverse, $0$ at the cusp and $y/x$ elsewhere, send points over $\mathbb{F}_p$ to points over $\mathbb{F}_p$. So the cusp has $p$ points. In the same way, @prop:avar-node-points counts the points of the node: there are $p$ values of $t$, and two of them give the origin. For $\mathrm{SL}_2$ we count the solutions of $ad - bc = 1$. If $a \neq 0$, then $b$ and $c$ are free and $d = (1 + bc)/a$, which gives $(p - 1)p^2$ matrices. If $a = 0$, then $bc = -1$ and $d$ is free, which gives $(p - 1)p$ matrices. The sum is $p^3 - p$.

Isomorphic varieties have the same number of points if the isomorphism and its inverse have coefficients in $\mathbb{F}_p$. The cusp shows that the converse is false.

## The equation of a polynomial curve

Let $u, v \in k[t]$ be polynomials, not both constant. The map $t \mapsto (u(t), v(t))$ sends the line to the plane. What is the equation of its image? We need the condition on $(a, b)$ that the polynomials $u(t) - a$ and $v(t) - b$ have a common root. The resultant of A5, @def:splf-resultant, tests this.

::: proposition prop:avar-implicit (The implicit equation) {lean="none: Mathlib has the resultant of two polynomials, but not that its zero set is the image of a parametrized curve"}
Let $u, v \in k[t]$ be nonconstant, and let
$$ R(x, y) = \operatorname{Res}_t(u(t) - x, \, v(t) - y) \in k[x, y] . $$ {#eq:avar-implicit}
Then $V(R)$ is the image of the map $\varphi(t) = (u(t), v(t))$. So the image is closed. There are an irreducible polynomial $F$, a constant $c \neq 0$ and an $e \geq 1$ with $R = cF^e$, and $I(\varphi(\mathbb{A}^1)) = (F)$.
:::

::: proof
The leading coefficients of $u(t) - x$ and $v(t) - y$ as polynomials in $t$ are constants, since $u$ and $v$ are not constant. The resultant is a polynomial in the coefficients, the Sylvester determinant (A5, @sec:splf-symmetric). So the value $R(a, b)$ is the resultant of $u(t) - a$ and $v(t) - b$. It is $0$ exactly when these two polynomials have a common root $t$ in $k$, that is, when $(a, b) = \varphi(t)$ for some $t$. So $V(R) = \varphi(\mathbb{A}^1)$.

This set is irreducible, as the image of an irreducible space under a continuous map. It is infinite, since $u$ takes every value, and it is not the plane, since only finitely many $t$ satisfy $u(t) = 0$. So $R$ is neither $0$ nor constant. By @prop:avar-hypersurface, $V(R)$ has as many components as $R$ has different irreducible factors. So $R = cF^e$ and the ideal of $V(R)$ is $(F)$.
:::

The exponent $e$ can be larger than $1$. For $\varphi(t) = (t^2, t^4)$ every point of the image except the origin comes from two values of $t$ (in characteristic different from $2$), and $R = (y - x^2)^2$.

By the Sylvester determinant a program can compute $R$ without the roots.

::: algorithm alg:avar-implicit (The equation of a polynomial curve)
Input: nonconstant polynomials $u, v \in \mathbb{Z}[t]$ of degrees $m$ and $n$. Output: the polynomial $R(x, y) = \operatorname{Res}_t(u(t) - x, v(t) - y)$ in $\mathbb{Z}[x, y]$.

1. Build the Sylvester matrix of size $m + n$. It has $n$ rows with the coefficients of $u(t) - x$ and $m$ rows with those of $v(t) - y$, each row moved one place to the right against the row before it.
2. Go through the sets $S$ of columns, with each subset of $S$ before $S$. For a set $S$ of $s$ columns compute the minor $d(S)$ of the first $s$ rows and the columns in $S$. Start with $d(\emptyset) = 1$, and expand along the last row.
3. Return $d(S)$ for the set $S$ of all columns.
:::

```go file=examples/G7/affine/affine.go region=implicit
mat := sylvester(u, v) // the entries are polynomials in x and y
size := len(mat)
minor := make([]Poly, 1<<size) // S is a set of columns, as a bit mask
minor[0] = Poly{{0, 0}: 1}
for S := 1; S < 1<<size; S++ {
    row := mat[bits.OnesCount(uint(S))-1] // the last row of the minor
    d, sign := Poly{}, int64(1)
    for j := size - 1; j >= 0; j-- {
        if S>>j&1 == 1 {
            d.addMul(sign, row[j], minor[S&^(1<<j)])
            sign = -sign
        }
    }
    minor[S] = d
}
return minor[1<<size-1]
```

No division occurs, so the result can be reduced modulo any prime number that does not divide the leading coefficients of $u$ and $v$. The program returns $y^2 - x^3 - x^2$ for the node and $y^2 - x^3$ for the cusp.

::: check chk:avar-computing
1. Compute $\operatorname{Res}_t(t^2 - x, t^3 - y)$ with the product formula of A5.
2. Find the ideal of all polynomials in $\mathbb{F}_3[x]$ that vanish at each point of $\mathbb{F}_3$.
3. Compare the zero set of $x^2 + y^2$ over $\mathbb{R}$ and over $\mathbb{C}$. What are the components?
:::
