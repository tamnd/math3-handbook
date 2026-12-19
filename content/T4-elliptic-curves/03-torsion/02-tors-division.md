---
title: Division polynomials
---

The point $2P$ has $x(2P) = \phi_2/\psi_2^2$ by @eq:tors-double-x, a ratio of polynomials in the coordinates of $P$, with $\phi_2$ and $\psi_2$ defined below. The same holds for $nP$, and the denominators $\psi_n$ vanish exactly at the points of order dividing $n$. This section builds them by a recursion.

## The recursion

In this section $a$ and $b$ are indeterminates, and $f = x^3 + ax + b$. Polynomials in $x$ and $y$ are taken modulo $y^2 - f$, so every one of them can be written as $g_0(x) + y\,g_1(x)$.

::: definition def:tors-division-polynomial (Division polynomials)
The **division polynomials** $\psi_n$ of $y^2 = x^3 + ax + b$ are the polynomials in $\mathbb{Z}[a, b, x, y]$, taken modulo $y^2 - f$, given by $\psi_0 = 0$, $\psi_1 = 1$, $\psi_2 = 2y$, $\psi_3$ as in @eq:tors-psi3,
$$ \psi_4 = 4y\,(x^6 + 5ax^4 + 20bx^3 - 5a^2x^2 - 4abx - 8b^2 - a^3) , $$
and for $m \geq 2$ and $m \geq 3$ respectively by
$$ \psi_{2m+1} = \psi_{m+2}\psi_m^3 - \psi_{m-1}\psi_{m+1}^3 , \qquad \psi_{2m} = \frac{\psi_m}{2y} \left( \psi_{m+2}\psi_{m-1}^2 - \psi_{m-2}\psi_{m+1}^2 \right) . $$ {#eq:tors-recursion}
Also $\phi_n = x\psi_n^2 - \psi_{n+1}\psi_{n-1}$ for $n \geq 1$.
:::

The division by $2y$ is exact: each $\psi_n$ has integer coefficients [@silverman2009, Exercise 3.7]. Over a field $K$ with $2 \neq 0$ the numbers $a$, $b$ are put in, and $\psi_n(P)$ is the value at a point $P$ of the curve.

For $n = 2$ the definition gives $\phi_2 = 4xy^2 - \psi_3 = 4xf - \psi_3 = x^4 - 2ax^2 - 8bx + a^2$. This is the numerator of @eq:tors-double-x, so $x(2P) = \phi_2/\psi_2^2$.

::: proposition prop:tors-division-recursion (Properties of the division polynomials)
Let $n \geq 1$.

1. For odd $n$, $\psi_n$ is a polynomial in $x$ only, with leading term $n x^{(n^2 - 1)/2}$. For even $n$, $\psi_n = y\,g_n(x)$, where $g_n$ has leading term $n x^{(n^2 - 4)/2}$.
2. Let $K$ be a field of characteristic 0, and let $E : y^2 = x^3 + ax + b$ be an elliptic curve over $K$. For $n \geq 2$, a point $P \neq O$ of $E(\overline{K})$ lies in $E[n]$ if and only if $\psi_n(P) = 0$.
3. With $K$ and $E$ as in part 2, let $P \in E(K)$ with $P \neq O$ and $nP \neq O$. Then $x(nP) = \phi_n(P)/\psi_n(P)^2$.
:::

::: proof
Part 1 follows from @eq:tors-recursion by induction on $n$, and @exr:tors-psi-degree carries it out. Part 2 for $n = 2$ and $n = 3$ is @prop:tors-order-two and @prop:tors-order-three-flex, and part 3 for $n = 2$ is @eq:tors-double-x. We do not prove the general case. Its proof is an induction on $n$ that uses the addition formulas, and [@silverman2009, Exercise 3.7] guides it. The test `TestPhiAgainstMultiples` of the package below checks part 3 for $n \leq 8$ on five curves, with exact fractions.
:::

## The n-torsion over the complex numbers

How many points does $E[n]$ have over $\mathbb{C}$? Take a lattice $\Lambda$ and its curve $y^2 = 4x^3 - g_2x - g_3$. By @prop:ell-torus-curve the map $\Phi$ is a bijection from $\mathbb{C}/\Lambda$ onto the curve, and by @eq:ell-group-law it is an isomorphism of groups.

So $E[n]$ corresponds to the $z$ with $nz \in \Lambda$ (@fig:tors-division, left), that is, to $\tfrac1n\Lambda/\Lambda$. With a basis $\omega_1$, $\omega_2$ of $\Lambda$ these are the points $(i\omega_1 + j\omega_2)/n$ with $0 \leq i, j < n$. Hence
$$ E[n] \cong \mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z} , \qquad \#E[n] = n^2 . $$
The substitution $y = 2y'$ turns the lattice curve into the short form $y'^2 = x^3 - \tfrac14 g_2x - \tfrac14 g_3$. Chapter 8 shows that every short form over $\mathbb{C}$ arises from a lattice in this way, so the count holds for every elliptic curve over $\mathbb{C}$.

::: figure fig:tors-division {fig=t4-tors-division width=0.95}
Left: the nine points $(k + l\mathrm{i})/3$ with $0 \leq k, l \leq 2$ on the square torus, the image of $E[3]$. Right: for $y^2 = x^3 - x$, the graphs of $\psi_3 = 3x^4 - 6x^2 - 1$ and of $f = x^3 - x$ (dashed). Of the two real roots of $\psi_3$, only $x_0 \approx 1.468$ has $f(x_0) > 0$, and it gives the two real points of order 3.
:::

The degrees fit this count. For odd $n$, a point of $E[n]$ other than $O$ has $y \neq 0$, since its order is odd. So each of the $(n^2 - 1)/2$ roots of $\psi_n$ gives two points, and with $O$ that makes $n^2$. For even $n$, the $(n^2 - 4)/2$ roots of $g_n$ give $n^2 - 4$ points, and the three points of order 2 and $O$ make $n^2$. The count needs the roots to be distinct, which part 2 and $\#E[n] = n^2$ imply.

Take $y^2 = x^3 - x$ (@fig:tors-division). Its group $E[2]$ is $O$ and $(0, 0)$, $(\pm 1, 0)$, all rational. Its $\psi_3 = 3x^4 - 6x^2 - 1$ has roots $x^2 = 1 \pm 2/\sqrt{3}$. Only $x_0 = \sqrt{1 + 2/\sqrt3}$ gives real points, about $(1.468, \pm 1.302)$. No root is rational, so $E(\mathbb{Q})[3] = \{O\}$. For $y^2 = x^3 + 1$ the previous section found $E(\mathbb{Q})[2]$ and $E(\mathbb{Q})[3]$, of orders 2 and 3.

## Computing the division polynomials

Write $\psi_n = q_n$ for odd $n$ and $\psi_n = y\,q_n$ for even $n$, with $q_n \in \mathbb{Z}[x]$ once $a$ and $b$ are integers. In @eq:tors-recursion each product with an even, nonzero number of even-index factors (counted with multiplicity) carries $y^2$ or $y^4$, which becomes $f$ or $f^2$. For odd $m = 2k + 1$ the factor $f^2$ falls on the first product when $k$ is even and on the second when $k$ is odd.

::: algorithm alg:tors-division (Division polynomials over the integers)
Input: integers $a$, $b$ and $n \geq 4$.
1. $f \gets x^3 + ax + b$; $q_0, \dots, q_4 \gets 0, 1, 2, \psi_3, \psi_4/y$
2. for $m = 5, \dots, n$: $k \gets \lfloor m/2 \rfloor$
3. if $m$ is odd and $k$ is even: $q_m \gets f^2 q_{k+2}q_k^3 - q_{k-1}q_{k+1}^3$
4. if $m$ is odd and $k$ is odd: $q_m \gets q_{k+2}q_k^3 - f^2 q_{k-1}q_{k+1}^3$
5. if $m$ is even: $q_m \gets q_k(q_{k+2}q_{k-1}^2 - q_{k-2}q_{k+1}^2)/2$
6. return $q_0, \dots, q_n$
:::

For even $m$, $\psi_k$ times either product in the bracket carries $y^2$, as does $2y\psi_m$, so the factor $y^2$ cancels and only the division by 2 is left. The package `torsion` runs the algorithm with big integers.

```go file=examples/T4/torsion/division.go region=division
// Psi returns q_0, ..., q_n for y^2 = f(x) = x^3 + ax + b, where the
// division polynomial is psi_m = q_m for m odd and psi_m = y q_m for m even.
// It runs the recursion of the text with y^2 replaced by f.
func Psi(a, b int64, n int) []Poly {
    f := P(b, a, 0, 1)
    q := []Poly{P(), P(1), P(2), P(-a*a, 12*b, 6*a, 0, 3),
        mul(P(4), P(-8*b*b-a*a*a, -4*a*b, -5*a*a, 20*b, 5*a, 0, 1))}
    for m := len(q); m <= n; m++ {
        k := m / 2
        if m%2 == 1 { // psi_{2k+1} = psi_{k+2} psi_k^3 - psi_{k-1} psi_{k+1}^3
            u := mul(q[k+2], q[k], q[k], q[k])
            v := mul(q[k-1], q[k+1], q[k+1], q[k+1])
            if k%2 == 0 { // psi_{k+2} and psi_k carry the factor y
                u = mul(u, f, f)
            } else {
                v = mul(v, f, f)
            }
            q = append(q, sub(u, v))
        } else { // 2y psi_{2k} = psi_k (psi_{k+2} psi_{k-1}^2 - psi_{k-2} psi_{k+1}^2)
            u := mul(q[k+2], q[k-1], q[k-1])
            v := mul(q[k-2], q[k+1], q[k+1])
            q = append(q, half(mul(q[k], sub(u, v))))
        }
    }
    return q[:n+1]
}
```

On $y^2 = x^3 + 1$ the program gives $q_3 = 3x^4 + 12x$ and $q_4 = 4x^6 + 80x^3 - 32$. The tests check that $q_n$ has the degree and leading coefficient of part 1 for $n \leq 9$.

::: check chk:tors-division
1. What is the degree of $\psi_5$ as a polynomial in $x$?
2. Why does $\psi_2 = 2y$ vanish exactly at the points of order 2?
3. How many points does $E[5]$ have over $\mathbb{C}$, and how many of them are $O$ or have $y = 0$?
:::
