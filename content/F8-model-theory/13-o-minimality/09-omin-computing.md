---
title: Computing cells
---

The proof of the cell decomposition theorem gives no method for a computer. For sets that polynomials define there is one. This section treats the plane $\mathbb{R}^2$ and finitely many polynomials $p_1, \dots, p_m \in \mathbb{Q}[x, y]$, all $\neq 0$. The output is a decomposition such that each $p_i$ has one sign on each cell. For more variables the same idea is used again and again. This is the cylindrical algebraic decomposition of Collins [@collins1975]; a detailed account is in [@basupollackroy2006].

## Where to cut

Over a point $a$ of the first axis the cells are given by the real roots of the polynomials $p_i(a, y)$ in $y$. When $a$ moves, the picture changes only if a root goes to infinity, or if two roots meet. The [[resultant]] (@def:splf-resultant) finds these places.

Write $p_i = c_i(x) \, q_i(x, y)$, where $c_i \in \mathbb{Q}[x]$ is the greatest common divisor of the coefficients of $p_i$ as a polynomial in $y$. So $q_i$ is primitive (@def:pring-primitive). Let $P$ be the product of the different irreducible factors of $q_1 \cdots q_m$ in $\mathbb{Q}[x, y]$, and $P = 1$ if there are none. Then $P$ is primitive in $\mathbb{Q}[x][y]$ and has no multiple factor. By Gauss's lemma (@thm:pring-gauss-lemma) it has no multiple factor in $\mathbb{Q}(x)[y]$ either. The program finds $P$ without factoring, by greatest common divisors.

Let $\ell \in \mathbb{Q}[x]$ be the leading coefficient of $P$ as a polynomial in $y$, and let $P'$ be its derivative with respect to $y$. If $P$ has degree at least $2$ in $y$, let $\rho = \operatorname{Res}(P, P') \in \mathbb{Q}[x]$, computed as a determinant (@exr:splf-sylvester). The exercise treats monic polynomials. If $f$ of degree $m$ is multiplied by $a$ and $g$ of degree $n$ by $b$, the resultant and the determinant are both multiplied by $a^n b^m$. So they agree in general. If the degree of $P$ in $y$ is at most $1$, let $\rho = 1$. The polynomials $P$ and $P'$ have no common root in an extension of $\mathbb{Q}(x)$, so $\rho \neq 0$.

::: algorithm alg:omin-plane-cells (Cells of the plane)
Input: polynomials $p_1, \dots, p_m \neq 0$ in $\mathbb{Q}[x, y]$. Output: a decomposition of $\mathbb{R}^2$ into cells, with the sign of each $p_i$ on each cell.

1. Compute the $c_i$ and $P$, and then $s = c_1 \cdots c_m \cdot \ell \cdot \rho$. The real roots $a_1 < \dots < a_r$ of $s$ are the *cuts*. Isolate them by intervals with rational ends, with Sturm's theorem.
2. Choose a rational point in each of the $r + 1$ intervals between the cuts. Together with the cuts we have $2r + 1$ sample points.
3. For each sample point $a$ count and isolate the real roots of $P(a, y)$ with a Sturm chain. If there are $k$ roots, the column over $a$ has $2k + 1$ cells.
4. For each cell compute the sign of each $p_i$ at one point of it. Return the columns.
:::

::: theorem thm:omin-plane-cells (The algorithm is correct)
Let $I$ be one of the intervals between the cuts. The number $k$ of the real roots of $P(t, y)$ is the same for all $t \in I$, and the roots are continuous semialgebraic functions $f_1 < \dots < f_k$ of $t \in I$. The columns over all these intervals and over the cuts form a decomposition of $\mathbb{R}^2$, and each $p_i$ has one sign on each cell.
:::

::: proof
We use @lem:omin-fiber-count in the ordered field $\mathbb{R}$ for the set $A$ of all $(t, y)$ with $t \in I$ and $P(t, y) = 0$. Let $t_0 \in I$. Then $\ell(t_0) \neq 0$. If $P$ has degree at least $2$ in $y$, the determinant for $\rho$ at $t_0$ is the resultant of $P(t_0, y)$ and its derivative. It is not $0$, so all roots of $P(t_0, y)$ are simple. In degree $1$ the only root is simple. We show that $t_0$ is good.

By @lem:rcfm-root-bound for $P(t, y) / \ell(t)$ there is a continuous function on $I$ that bounds the absolute values of all roots. So $(t_0, \pm\infty)$ is normal. If $P(t_0, r) \neq 0$, then $P \neq 0$ in a box around $(t_0, r)$, and $(t_0, r)$ is normal.

Let $P(t_0, r) = 0$. Then $P'(t_0, r) \neq 0$. Suppose that it is positive, so that $P' > 0$ on some box $V \times J$ around $(t_0, r)$. Take $u < r < v$ in $J$. By the mean value theorem $P(t, y)$ increases in $y$, so $P(t_0, u) < 0 < P(t_0, v)$. After we make $V$ smaller, $P(t, u) < 0 < P(t, v)$ for all $t \in V$. So for $t \in V$ there is exactly one root $h(t)$ of $P(t, y)$ in $(u, v)$. We can repeat this with $u$ and $v$ as near to $r$ as we want, so $h$ is continuous at $t_0$. At other points of $V$ the argument is the same. Thus $(t_0, r)$ is normal. Now the lemma gives $k$ and $f_1, \dots, f_k$.

*Signs over $I$.* On $I$ no $c_i$ is $0$. Each irreducible factor of $q_i$ is a factor of $P$. So $p_i \neq 0$ on the bands, and by @lem:omin-connected it has one sign on each band. Let $P = QR$, where $Q$ is the product of the irreducible factors of $q_i$. On the graph of $f_j$ exactly one of $Q$ and $R$ is $0$ at each point, since the root is simple. The sets $\{Q = 0\}$ and $\{R = 0\}$ are closed, and the graph is definably connected. So one of them is the whole graph. Hence $p_i$ is $0$ on the whole graph, or it is $0$ at no point of it and has one sign.

*Signs over a cut $a$.* The polynomial $P(a, y)$ is not $0$, since otherwise the minimal polynomial of $a$ over $\mathbb{Q}$ divides all coefficients of the primitive polynomial $P$. So the column consists of finitely many points and intervals. If $c_i(a) = 0$, then $p_i$ is $0$ on the column. Otherwise each root of $p_i(a, y)$ is a root of $P(a, y)$, and $p_i(a, y)$ has one sign on each interval.
:::

## Exact numbers

A cut $a$ is often irrational. The program keeps it as a pair of a squarefree polynomial $q \in \mathbb{Q}[x]$ and an interval $(u, v)$ that contains exactly one root of $q$, namely $a$. All that the algorithm needs is the sign of $g(a)$ for $g \in \mathbb{Q}[x]$. If the greatest common divisor of $g$ and $q$ has a root in $(u, v)$, the sign is $0$. Otherwise $g(a) \neq 0$. Then halve the interval until $g$ has no root in $[u, v]$, and take the sign of $g(v)$. Roots are counted by Sturm's theorem, so no approximate number is used.

The coefficients of $P(a, y)$ are numbers $g(a)$, and the program stores $g$ modulo $q$. In the Sturm chain it first removes leading coefficients that are $0$ at $a$. To divide without fractions it multiplies by the square of a leading coefficient, and this changes no sign.

The program is in `examples/F8/cad`, on top of the Sturm chains of Chapter 6. This function goes through the columns. The two values of `Cuts` are the squarefree part of $s$ and the polynomial $P$.

```go file=examples/F8/cad/omin_cells.go region=decompose
// Decompose returns the columns of a cell decomposition of the plane, from
// left to right. On each cell the sign of each polynomial in ps is constant.
func Decompose(ps []Poly2) []Column {
    cut, p := Cuts(ps)
    iv := rcf.Isolate(cut)
    if len(iv) == 0 {
        return []Column{column(Rational(new(big.Rat)), 1, ps, p)}
    }
    cs := []Column{column(Rational(iv[0].Lo), 1, ps, p)}
    for _, i := range iv {
        cs = append(cs, column(&Alg{cut, i.Lo, i.Hi}, 0, ps, p))
        cs = append(cs, column(Rational(i.Hi), 1, ps, p))
    }
    return cs
}
```

## Two curves

::: example ex:omin-circle-cubic (The circle and the cubic)
For the circle, $P = y^2 + x^2 - 1$ and $P' = 2y$. The resultant is $4(x^2 - 1)$. The cuts are $-1$ and $1$, and the columns have $1, 3, 5, 3, 1$ cells. These are the $13$ cells of Section 13.1.

For the curve $y^2 = x^3 - x$ we have $P = y^2 - x^3 + x$ and $\rho = -4(x^3 - x)$. The cuts are $-1$, $0$ and $1$. The curve has points over $x$ if and only if $x^3 - x \geq 0$, and this holds on $[-1, 0]$ and $[1, \infty)$. The columns have $1, 3, 5, 3, 1, 3, 5$ cells, $21$ in all. @fig:omin-cubic shows them.
:::

::: figure fig:omin-cubic {fig=f8-omin-cubic width=0.8}
The $21$ cells of the plane for the curve $y^2 = x^3 - x$. The curve consists of three points over the cuts and four arcs. The numbers below count the cells of each column. The picture leaves out the parts of the cells outside the window.
:::

The program also adds the signs: the cells on which $y^2 - x^3 + x$ is $0$ give the Euler characteristic $3 - 4 = -1$. For the circle and the closed disc it gives $0$ and $1$.

The decomposition is not always the smallest one. For $p_1 = y^2 + 1$ and $p_2 = y^2 + 1 + x$ the polynomial $P = p_1 p_2$ has the double roots $\pm i$ at $x = 0$. So $0$ is a cut, although no real root changes there. The columns have $5, 3, 1, 1, 1$ cells. Without this cut $9$ cells are sufficient.

::: check chk:omin-computing

1. Find the cuts and the numbers of cells for the hyperbola $xy = 1$. Which factor of $s$ gives the cut?
2. Why does the algorithm need the factors $c_i$? Look at the polynomial $x(y - 1)$.
3. How can the program decide if two sets that are given by sign conditions on $p_1, \dots, p_m$ are disjoint?
:::
