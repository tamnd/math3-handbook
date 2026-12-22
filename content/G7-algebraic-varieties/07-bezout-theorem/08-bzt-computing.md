---
title: Computing the numbers
---

## The seven rules as a program

The proof of @thm:bzt-rules is an algorithm, but it assumes that the number is finite. A program does not know this in advance. @thm:bzt-bezout helps: if $f$ and $g$ have degrees $d$ and $e$ and $i_p(f, g)$ is finite, then $i_p(f, g) \le de$. To see this, divide $f$ and $g$ by their greatest common divisor. It is not $0$ at $p$, so the number stays the same. Then use the theorem for the two quotients.

::: algorithm alg:bzt-number (The intersection number at the origin)
*Input:* nonzero polynomials $f, g \in k[x, y]$ of degrees $d$ and $e$. *Output:* $i_0(f, g)$, an integer or $\infty$.

1. Put $n = 0$.
2. If $f(0, 0) \ne 0$ or $g(0, 0) \ne 0$, return $n$.
3. Let $r$ and $s$ be the degrees of $f(x, 0)$ and $g(x, 0)$, with $-1$ for the zero polynomial. If $r > s$, exchange $f$ and $g$.
4. If $r = s = -1$, return $\infty$.
5. If $r = -1$, add the order of the zero of $g(x, 0)$ at $0$ to $n$, and replace $f$ by $f/y$.
6. If $r \ge 0$, replace $g$ by $g - cx^{s - r}f$, where $c$ cancels the leading term of $g(x, 0)$. If the result is $0$, return $\infty$.
7. If $n > de$, return $\infty$. Otherwise go to step 2.
:::

```go file=examples/G7/bezout/bezout.go region=number
n := 0
for n <= limit {
    if f[[3]int{}] != 0 || g[[3]int{}] != 0 { // a constant term
        return n
    }
    r, a := f.bottom() // the degree of f(x, 0) and its leading coefficient
    s, b := g.bottom() // the degree is -1 if y divides the polynomial
    if r > s {
        f, g, r, s, a, b = g, f, s, r, b, a
    }
    if r < 0 && s < 0 {
        return Infinite // y divides both
    }
    if r < 0 { // f = y f_1, and i(y, g) is the order of g(x, 0)
        n += g.order()
        f = f.shift(0, -1)
        continue
    }
    g = g.minus(f.shift(s-r, 0), b*inverse(a, p), p)
    if len(g) == 0 {
        return Infinite // f divides g
    }
}
return Infinite
```

Step 5 adds at least $1$ to $n$. Step 6 lowers $r + s$, so it occurs finitely often in a row. Hence the algorithm ends. In step 4 the line $y = 0$ is a common component, and the result $0$ in step 6 means that $f$ divides $g$. The other steps follow the rules, so the output is correct.

All steps stay in the field of the coefficients, and they give the number over an algebraically closed field that contains it. The program works over $\mathbb{F}_p$. For another point it first changes coordinates. Over $\mathbb{F}_{101}$ it finds $4$ and $5$ for the two points of @ex:bzt-cusp-node, $14$ for @ex:bzt-fourteen and $16$ for @pit:bzt-points.

## All numbers from one resultant

@prop:bzt-resultant gives the numbers of all common points from one determinant of a Sylvester matrix (A5, @exr:splf-sylvester).

::: algorithm alg:bzt-resultant (The resultant by interpolation)
*Input:* forms $F$ and $G$ of degrees $d, e \ge 1$ with coefficients in $\mathbb{F}_p$, where $de < p$ and $[0 : 1 : 0]$ lies on neither. *Output:* the polynomial $R(x, 1)$ for $R = \operatorname{Res}_y(F, G)$.

1. For $a = 0, 1, \dots, de$ compute the determinant of the Sylvester matrix of $F(a, y, 1)$ and $G(a, y, 1)$. This is $R(a, 1)$.
2. Return the polynomial of degree at most $de$ with these values.
:::

```go file=examples/G7/bezout/bezout.go region=resultant
values := make([]int, d*e+1)
for a := range values {
    values[a] = sylvester(f.column(a, d, p), g.column(a, e, p), p)
}
return interpolate(values, p)
```

Step 1 is correct because the coefficients of $y^d$ in $F$ and $y^e$ in $G$ are constants. So the size of the matrix is the same for all $a$. In step 2 the $de + 1$ numbers $a$ are different in $\mathbb{F}_p$, since $de < p$.

If $R = 0$, the curves have a common component. Otherwise divide $R(x, 1)$ by $x - a$ as often as possible, for each $a \in \mathbb{F}_p$. This gives the order of $R$ at $[a : 1]$, and the order at $[1 : 0]$ is $de - \deg R(x, 1)$. The factor that is left has no zero in $\mathbb{F}_p$ and belongs to common points outside $\mathbb{P}^2(\mathbb{F}_p)$.

For @ex:bzt-ellipses the program returns the coefficients of $9(5x^2 - 4)^2$. We also tested both programs on $100$ random pairs of curves of degrees $1$ to $4$ over $\mathbb{F}_{101}$. The rules give the numbers at the common points in $\mathbb{P}^2(\mathbb{F}_{101})$. For the resultant we changed coordinates until its orders at the zeros in $\mathbb{P}^1(\mathbb{F}_{101})$ had the same sum as these numbers. This happens when no common point outside $\mathbb{P}^2(\mathbb{F}_{101})$ is over such a zero. The degree of $R$ was $de$ in each case.

::: check chk:bzt-computing
1. Follow @alg:bzt-number for $f = y^2 - x^2$ and $g = y^2 - x^3$.
2. Follow it for $f = x + xy$ and $g = x + x^2$. What would happen without step 7?
3. Two conics over $\mathbb{F}_{101}$ have a resultant $R(x, 1) = (x - 3)q(x)$, where $q$ is irreducible over $\mathbb{F}_{101}$ of degree $3$. How many common points do the conics have, and how many of them are in $\mathbb{P}^2(\mathbb{F}_{101})$?
:::
