---
title: Thue's polynomial
---

Let $\alpha$ be a real algebraic number of degree $n \geq 2$, and let
$$ f(x) = a_nx^n + a_{n-1}x^{n-1} + \dots + a_0 $$
be its minimal polynomial over $\mathbb{Z}$, with $a_n \geq 1$ and $H = H(f)$. We look for polynomials $P_0, P_1 \in \mathbb{Z}[x]$ of degree at most $k$ such that $P_0(x) - \alpha P_1(x)$ has a zero of order at least $m$ at $\alpha$.

## The count

The unknowns are the coefficients of $P_0$ and $P_1$. There are $2(k + 1)$ of them. For each order $j$ with $0 \leq j < m$ there is one condition:
$$ \partial_{j0}P(\alpha, \alpha) = 0 . $$
The unknowns are rational, and $1, \alpha, \dots, \alpha^{n-1}$ are independent over $\mathbb{Q}$. So each condition is $n$ linear equations with rational coefficients, $nm$ in total. A nonzero solution exists as soon as $2(k + 1) > nm$, that is, for $k$ near $\frac n2m$.

Siegel's lemma needs more unknowns to spare: its exponent $M/(N - M)$ must stay bounded as $m$ grows. So we give away a part $\delta$ of the degree. The powers of $\alpha$ have denominators if $a_n > 1$, and the next lemma controls them.

::: lemma lem:dsie-powers (Coordinates of the powers) {lean="none: Mathlib has no bound for the coordinates of the powers of a root"}
For each integer $s \geq 0$ we have
$$ a_n^s\alpha^s = u_0 + u_1\alpha + \dots + u_{n-1}\alpha^{n-1} \quad\text{with } u_i \in \mathbb{Z}, \ \lvert u_i\rvert \leq (2H)^s . $$
:::

::: proof
For $s = 0$ this holds. Suppose that it holds for $s$. Multiply by $a_n\alpha$, and replace $a_n\alpha^n$ by $-(a_0 + \dots + a_{n-1}\alpha^{n-1})$. The new coordinate at $\alpha^i$ is $a_nu_{i-1} - u_{n-1}a_i$, with $u_{-1} = 0$. It is an integer of absolute value at most $2H(2H)^s$.
:::

::: proposition prop:dsie-thue-polynomial (Thue's polynomial) {lean="none: Mathlib has Siegel's lemma but no auxiliary polynomials in two variables"}
Let $\alpha$ be a real algebraic number of degree $n \geq 2$, let $H$ be as above, and let $0 < \delta < 1$. Put
$$ c = (8H)^{n/\delta} . $$ {#eq:dsie-c}
For each integer $m \geq 1$ there are $P_0, P_1 \in \mathbb{Z}[x]$, not both $0$, with the following properties.

1. The degrees of $P_0$ and $P_1$ are at most $k = \lfloor\frac n2(1 + \delta)m\rfloor$, and $k < nm$.
2. The coefficients of $P_0$ and $P_1$ are at most $c^m$ in absolute value.
3. $(x - \alpha)^m$ divides $P_0(x) - \alpha P_1(x)$ in $\mathbb{R}[x]$.
4. $P_0$ and $P_1$ are linearly independent over $\mathbb{Q}$.
:::

::: proof
Since $\delta < 1$, we have $\frac n2(1 + \delta)m < nm$, and this gives $k < nm$.

*The equations.* Let $P_0 = \sum_{i \leq k}g_ix^i$ and $P_1 = \sum_{i \leq k}h_ix^i$ with unknown $g_i$ and $h_i$. Property 3 means that
$$ \sum_{i=j}^k\binom ij(g_i\alpha^{i-j} - h_i\alpha^{i-j+1}) = 0 \qquad (0 \leq j < m) . $$ {#eq:dsie-conditions}
Multiply by $a_n^{k+1}$ and write each $a_n^{k+1}\alpha^s$ with $s \leq k + 1$ in the coordinates of @lem:dsie-powers. The coordinates are integers of absolute value at most $a_n^{k+1-s}(2H)^s \leq (2H)^{k+1}$. Each $j$ gives $n$ equations with integer coefficients. The binomial coefficients are at most $2^k$. So we have $M = nm$ equations in $N = 2(k + 1)$ unknowns, with integer coefficients of absolute value at most
$$ A = (4H)^{k+1} \leq (4H)^{nm} . $$

*Siegel's lemma.* We have $k + 1 > \frac n2(1 + \delta)m$. So $N - M > \delta nm$, and $M/(N - M) < 1/\delta$. Also $N \leq 2nm \leq 2^{nm}$, because $k + 1 \leq nm$ and $2t \leq 2^t$ for each integer $t \geq 1$. By @lem:dgsc-siegel there is a nonzero solution in integers of absolute value at most
$$ (NA)^{M/(N-M)} \leq \bigl(2^{nm}(4H)^{nm}\bigr)^{1/\delta} = c^m . $$

*Independence.* If $P_0$ and $P_1$ are dependent over $\mathbb{Q}$, then $P_0 = uR$ and $P_1 = vR$ with $R \neq 0$ in $\mathbb{Q}[x]$ and rational $u, v$, not both $0$. Then $P_0 - \alpha P_1 = (u - v\alpha)R$ with $u - v\alpha \neq 0$, since $\alpha$ is irrational. So $(x - \alpha)^m$ divides $R$. As $f$ is irreducible with simple zeros, $f^m$ divides $R$, and $R$ has degree at least $nm > k$, a contradiction.
:::

For $\delta \geq 1$ the useless pair $P_0 = f^m$, $P_1 = 0$ would be allowed. The constant $c$ depends on $\alpha$ and $\delta$ but not on $m$. For $\alpha = \sqrt[3]{2}$ and $\delta = \frac1{60}$ it is $16^{180}$, a number with $217$ digits.

## The cube root of 2

::: example ex:dsie-cube-root (A double zero at the cube root of 2)
Let $\alpha = \sqrt[3]{2}$, $m = 2$ and $k = 3$: six equations in eight unknowns. With $P_0 = \sum g_ix^i$ and $P_1 = \sum h_ix^i$ the conditions for $j = 0$ are
$$ g_0 + 2g_3 - 2h_2 = 0, \qquad g_1 - h_0 - 2h_3 = 0, \qquad g_2 - h_1 = 0 , $$
from the coordinates at $1$, $\alpha$ and $\alpha^2$. For $j = 1$ they are
$$ g_1 - 6h_3 = 0, \qquad 2g_2 - h_1 = 0, \qquad 3g_3 - 2h_2 = 0 . $$
@fig:dsie-unknowns shows the matrix. The solutions have dimension $2$. We get $g_2 = h_1 = 0$, and two integers $s, t$ remain free:
$$ P_0 = 2t(x^3 + 1) + 6sx, \qquad P_1 = 3tx^2 + s(x^3 + 4) . $$ {#eq:dsie-two-parameters}
For $t = 1$ and $s = 0$ the polynomial is $P = 2x^3 + 2 - 3x^2y$. We check the zero: $P(x, \alpha) = 2x^3 - 3\alpha x^2 + \alpha^3 = (x - \alpha)^2(2x + \alpha)$, since $\alpha^3 = 2$.
:::

::: figure fig:dsie-unknowns {fig=t8-dsie-unknowns width=0.85}
The linear system for $\sqrt[3]{2}$, $m = 2$ and $k = 3$. The columns are the eight unknowns, and the rows are the coordinates at $1$, $\alpha$ and $\alpha^2$ for the orders $j = 0$ and $j = 1$. An empty cell is a zero.
:::

The equation $P = 0$ gives $y = P_0(x)/P_1(x)$. For the polynomial of the example this is
$$ y = \frac{2x^3 + 2}{3x^2} = x - \frac{x^3 - 2}{3x^2} , $$
one step of Newton's method for $x^3 = 2$. If $P_1(\alpha) \neq 0$, a zero of order $m$ of $P_0 - \alpha P_1$ says that $P_0/P_1$ is close to $\alpha$ when $x$ is, with an error of the order $(x - \alpha)^m$. From $x = \frac54$ Newton's method gives $\frac{63}{50}$.

For a larger $m$ a program solves the system with exact integers. The table uses the least degree $k = \lfloor\frac{3m}2\rfloor$ with more unknowns than equations, and the shortest solution that the program finds.

| $m$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $k$ | $1$ | $3$ | $4$ | $6$ | $7$ | $9$ |
| Largest coefficient | $1$ | $3$ | $4$ | $24$ | $70$ | $672$ |

For $m = 3$ the polynomial is $x^4 + 4x - (2x^3 + 2)y$. It sends $x = \frac54$ to $y = \frac{635}{504}$, the third fraction of @sec:dsie-opening. The coefficients are far below $c^m$. For this number the systems have explicit solutions, which Chapter 10 uses. For a general $\alpha$ Siegel's lemma takes their place.

```go file=examples/T8/auxiliary/dsie_thue.go region=system
// System returns the equations for the coefficients g_0..g_k, h_0..h_k
// of P0, P1. Row (j, e) is lead^(k+1) times coordinate e of order j.
func System(f []int64, m, k int) [][]int64 {
    n := len(f) - 1
    pw := powers(f, k)
    var rows [][]int64
    for j := 0; j < m; j++ {
        for e := 0; e < n; e++ {
            row := make([]int64, 2*(k+1))
            for i := j; i <= k; i++ {
                row[i] = binom(i, j) * pw[i-j][e]
                row[k+1+i] = -binom(i, j) * pw[i-j+1][e]
            }
            rows = append(rows, row)
        }
    }
    return rows
}
```

::: check chk:dsie-polynomial
1. Let $n = 4$, $m = 10$ and $\delta = \frac15$. Compute $k$, the number of unknowns and the number of equations, and the exponent in Siegel's lemma.
2. Why is $P = f(x)^m$ of no use, although it is $0$ to a high order at $x = \alpha$?
3. Take $m = 1$ and $k = 1$ for $\sqrt[3]{2}$. Find $P$.
:::
