---
title: Solutions from continued fractions
---

Every positive solution makes $x/y$ a close approximation to $\sqrt d$. This section shows that the solutions are exactly certain convergents of $\sqrt d$, and so that a solution always exists.

## Every solution is a convergent

::: lemma lem:pell-convergent (Solutions are convergents)
If $x, y \geq 1$ and $x^2 - d y^2 = \pm 1$, then $x/y$ is a convergent $p_n/q_n$ of $\sqrt d$, with $x = p_n$ and $y = q_n$.
:::

::: proof
Since $d \geq 2$ and $y \geq 1$, we have $x^2 \geq d y^2 - 1 \geq y^2$, so $x \geq y$. Then $x + y\sqrt d \geq y(1 + \sqrt 2) > 2y$, and
$$
\left| \frac{x}{y} - \sqrt d \right| = \frac{1}{y(x + y\sqrt d)} < \frac{1}{2y^2} .
$$
By Legendre's criterion (@thm:cfr-legendre-criterion), $x/y$ is a convergent. Any common divisor of $x$ and $y$ divides $x^2 - d y^2 = \pm 1$, so $x/y$ is in lowest terms, like $p_n/q_n$. Both denominators are positive, so $x = p_n$ and $y = q_n$.
:::

## Which convergents are solutions

Expand $\sqrt d$ with the integer recurrence of @prop:cfr-sqrt-algorithm, starting from $P_0 = 0$ and $Q_0 = 1$. The complete quotients are $x_n = (P_n + \sqrt d)/Q_n$, and the period has length $k$. The value of $p_n^2 - d q_n^2$ is read off the table.

::: lemma lem:pell-norm-q (The norms of the convergents)
For every $n \geq 0$, $p_n^2 - d q_n^2 = (-1)^{n+1} Q_{n+1}$.
:::

::: proof
By @thm:cfr-recurrence, $\sqrt d = (x_{n+1} p_n + p_{n-1})/(x_{n+1} q_n + q_{n-1})$. Write $P = P_{n+1}$ and $Q = Q_{n+1}$, put $x_{n+1} = (P + \sqrt d)/Q$, and clear the denominators:
$$
d q_n + (P q_n + Q q_{n-1}) \sqrt d = (P p_n + Q p_{n-1}) + p_n \sqrt d .
$$
Since $\sqrt d$ is irrational, $d q_n = P p_n + Q p_{n-1}$ and $p_n = P q_n + Q q_{n-1}$. Hence
$$
p_n^2 - d q_n^2 = p_n (P q_n + Q q_{n-1}) - q_n (P p_n + Q p_{n-1}) = Q (p_n q_{n-1} - p_{n-1} q_n) ,
$$
and $p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}$ by @prop:cfr-determinant.
:::

::: lemma lem:pell-q-one (When $Q_j = 1$)
For $j \geq 1$ we have $Q_j > 0$, and $Q_j = 1$ exactly when $k$ divides $j$.
:::

::: proof
By @sec:cfr-periodic, $x_1 = 1/(\sqrt d - a_0)$ has a purely periodic expansion. So has each later $x_j$, and by @prop:cfr-galois each $x_j$ with $j \geq 1$ is reduced. A reduced $x_j$ has $x_j - x_j' = 2\sqrt d/Q_j > 0$, so $Q_j > 0$. If $Q_j = 1$, then $-1 < x_j' = P_j - \sqrt d < 0$ forces $P_j = a_0$, so $x_j = a_0 + \sqrt d = 2a_0 + (x_0 - a_0)$. Then $x_j$ and $x_0$ have the same partial quotients after the first, so $a_{j+i} = a_i$ for all $i \geq 1$, and $k$ divides $j$. Conversely $x_k = a_0 + \sqrt d$ by @sec:cfr-periodic, so $Q_k = 1$, and the period repeats it at each multiple of $k$.
:::

For $d = 61$ the table of @prop:cfr-sqrt-algorithm has the denominators
$$
Q_0, Q_1, \dots, Q_{11} = 1, 12, 3, 4, 9, 5, 5, 9, 4, 3, 12, 1 ,
$$
and the convergents give $p_n^2 - 61 q_n^2 = -12, 3, -4, 9, -5, 5, -9, 4, -3, 12, -1$ for $n = 0, \dots, 10$. The pair $(p_{10}, q_{10}) = (29718, 3805)$ solves $x^2 - 61 y^2 = -1$.

::: theorem thm:pell-from-cf (Solutions from the period)
Let the period of $\sqrt d$ have length $k$. The positive solutions of $x^2 - d y^2 = \pm 1$ are exactly the pairs $(p_{jk-1}, q_{jk-1})$ for $j = 1, 2, 3, \dots$, and
$$
p_{jk-1}^2 - d q_{jk-1}^2 = (-1)^{jk} .
$$
:::

::: proof
By @lem:pell-convergent each positive solution is some $(p_n, q_n)$. By @lem:pell-norm-q, $p_n^2 - d q_n^2 = \pm 1$ means $Q_{n+1} = 1$, since $Q_{n+1} > 0$. By @lem:pell-q-one this happens exactly when $n + 1 = jk$, and then the sign is $(-1)^{n+1} = (-1)^{jk}$.
:::

::: theorem thm:pell-existence (Lagrange)
Pell's equation $x^2 - d y^2 = 1$ has a positive solution for every positive $d$ that is not a square.
:::

::: proof
Take $j = 2$ in @thm:pell-from-cf: then $(-1)^{2k} = 1$, so $(p_{2k-1}, q_{2k-1})$ solves the equation.
:::

::: lean thm:pell-existence
:::

If $k$ is even, the first period already gives $p_{k-1}^2 - d q_{k-1}^2 = 1$. If $k$ is odd, the end of the first period gives $-1$ and the end of the second gives $+1$. For $d = 61$, with $k = 11$, the convergent $p_{21}/q_{21}$ is $1766319049/226153980$. @fig:pell-sizes shows the number of digits of the least solution for $d \leq 200$.

::: figure fig:pell-sizes {fig=t1-pell-sizes width=0.95}
The number of digits of $x_1$, the least positive solution of $x^2 - d y^2 = 1$, for the non-squares $d \leq 200$. The records are $d = 61$ with 10 digits, $d = 109$ with 15 digits and $d = 181$ with 19 digits.
:::

::: algorithm alg:pell-fundamental (The least solution from the continued fraction)
1. given $d > 0$, not a square
2. compute $a_0$ and the period $a_1, \dots, a_k$ of $\sqrt d$ by @prop:cfr-sqrt-algorithm
3. if $k$ is odd, repeat the period once, so that it has $2k$ terms
4. run the recurrence of @thm:cfr-recurrence up to the last term but one
5. return the last convergent $(p, q)$
:::

The Go function `Fundamental` uses the package `contfrac` of Chapter 7 and big integers:

```go file=examples/T1/pell/pell.go region=fundamental
// Fundamental returns the fundamental solution (x, y) of x^2 - d y^2 = 1 for
// d > 0 not a square. With k the length of the period of the square root of
// d, it is the convergent p_{k-1}/q_{k-1} if k is even and p_{2k-1}/q_{2k-1}
// if k is odd.
func Fundamental(d int64) (x, y *big.Int) {
    a0, period := contfrac.Sqrt(d)
    k := len(period)
    a := []int64{a0}
    a = append(a, period...)
    if k%2 == 1 {
        a = append(a, period...)
    }
    p, q := contfrac.Convergents(contfrac.Ints(a[:len(a)-1]))
    return p[len(p)-1], q[len(q)-1]
}
```

The tests check for all $d \leq 2000$ that the result solves the equation, and they check the values for $d = 61$ and $d = 109$.

::: check chk:pell-from-cf
1. Use $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$ to find the least positive solution of $x^2 - 7y^2 = 1$.
2. For $d = 13$ the period has length 5. Which convergents solve $x^2 - 13y^2 = -1$, and which solve $x^2 - 13 y^2 = 1$?
3. Why can $x^2 - d y^2 = 2$ not be handled by @lem:pell-convergent as it stands?
:::
