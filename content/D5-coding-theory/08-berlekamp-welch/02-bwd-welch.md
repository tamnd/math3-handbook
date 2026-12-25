---
title: The Berlekamp-Welch algorithm
---

In this section the code is $\operatorname{RS}_q[n, k]$ with the points $\alpha_1, \dots, \alpha_n$, and the letters are numbered from 1 to $n$. The sent word is $c_i = f(\alpha_i)$ with $\deg f < k$, and the received word is $y$.

Suppose that a polynomial $E \ne 0$ is zero at all wrong points. Then $y_i E(\alpha_i) = f(\alpha_i) E(\alpha_i)$ for all $i$: at a correct point $y_i = f(\alpha_i)$, and at a wrong point both sides are 0. The product $fE$ is quadratic in the unknown coefficients. We give it a new name $N$ and forget that it is a product. Then the equations are linear.

The **Berlekamp-Welch algorithm** solves them. It looks for polynomials $E$ and $N$ over $\mathbb{F}_q$ with
$$ N(\alpha_i) = y_i E(\alpha_i) \quad (1 \le i \le n), \qquad E \text{ monic of degree } t, \quad \deg N < t + k . $$ {#eq:bwd-welch}
These are $n$ linear equations for the $t + k$ coefficients of $N$ and the $t$ lower coefficients of $E$. Since $2t + k \le n$, there are at least as many equations as unknowns.

::: proposition prop:bwd-welch-solvable (There is a solution)
If $w \le t$, the system @eq:bwd-welch has a solution.
:::

::: proof
Let $I$ be the set of the $w$ wrong positions. Take $E = x^{t-w} \prod_{i \in I} (x - \alpha_i)$ and $N = fE$. Then $E$ is monic of degree $t$, and $\deg N < k + t$. The equations hold as above.
:::

::: lean prop:bwd-welch-solvable
:::

::: theorem thm:bwd-welch (Berlekamp and Welch)
Let $1 \le k \le n$ and $t = \lfloor (n - k)/2 \rfloor$. Let $\deg f < k$, and suppose that $y_i \ne f(\alpha_i)$ for at most $t$ indices $i$. Then every solution $(E, N)$ of @eq:bwd-welch satisfies $N = fE$. So $f = N/E$.
:::

::: proof
Let $P = N - fE$. Its degree is less than $t + k$. At each of the $n - w$ correct points $P(\alpha_i) = y_i E(\alpha_i) - f(\alpha_i) E(\alpha_i) = 0$. We have $n - w \ge n - t \ge t + k$, since $2t \le n - k$. So $P$ has more roots than its degree allows, and $P = 0$ by @thm:pring-roots.
:::

::: lean thm:bwd-welch
:::

::: proposition prop:bwd-welch-locator (The zeros of E)
Let $w \le t$, and let $I$ be the set of the wrong positions. The solutions of @eq:bwd-welch are the pairs $(E, fE)$ with
$$ E = E_1 \prod_{i \in I} (x - \alpha_i) , \qquad E_1 \text{ monic of degree } t - w . $$
So $E$ is zero at every wrong point, and there are $q^{t-w}$ solutions.
:::

::: proof
Let $(E, N)$ be a solution. At a wrong point $y_i E(\alpha_i) = N(\alpha_i) = f(\alpha_i) E(\alpha_i)$ with $y_i \ne f(\alpha_i)$, so $E(\alpha_i) = 0$. So $E$ is divisible by the product (@thm:pring-roots), and the quotient is monic of degree $t - w$. Conversely, each such $E$ gives a solution, as in the proof of @prop:bwd-welch-solvable.
:::

::: lean prop:bwd-welch-locator
:::

For $w = t$ the solution is unique, and the zeros of $E$ are the wrong points (@fig:bwd-welch). For $w < t$ the factor $E_1$ is arbitrary, so a zero of $E$ does not prove an error.

::: figure fig:bwd-welch {fig=d5-bwd-welch width=0.95}
The word of @fig:bwd-opening, with $f = x^2 + 5x + 3$. The polynomial $E = (x - 1)(x - 4)(x - 6)$ is 0 at the wrong points (shaded). There $f$ and $y$ differ, but the products $yE$ and $fE$ agree everywhere.
:::

::: algorithm alg:bwd-welch (Berlekamp and Welch)
1. input: distinct points $\alpha_1, \dots, \alpha_n$, a dimension $k \ge 1$ and a word $y$
2. $t \leftarrow \lfloor (n - k)/2 \rfloor$
3. solve @eq:bwd-welch by Gaussian elimination; if there is no solution, report a failure
4. divide $N$ by $E$; if the remainder is not 0 or $\deg(N/E) \ge k$, report a failure
5. $c \leftarrow$ the values of $N/E$; if $d(y, c) > t$, report a failure
6. output: $N/E$ and $c$
:::

::: lean alg:bwd-welch
:::

The tests in the steps 3, 4 and 5 matter when $w > t$. Then the system may have no solution, $E$ may not divide $N$, or $N/E$ may belong to another codeword. With the tests, the algorithm is a bounded distance decoder: if some codeword has distance at most $t$ from $y$, the theorem applies to it. Any solution of the system will do.

Gaussian elimination for $n$ equations takes $O(n^3)$ operations in $\mathbb{F}_q$. The method works for any points, and it needs no cyclic structure.

::: example ex:bwd-welch (Two errors over the field with seven elements)
Take $\operatorname{RS}_7[6, 2]$ with the points $1, 3, 2, 6, 4, 5$. They are the powers $3^0, \dots, 3^5$, and $t = 2$. The message $f = x + 2$ has the codeword $(3, 5, 4, 1, 6, 0)$. We receive $y = (3, 6, 4, 1, 2, 0)$. Write $E = x^2 + E_1 x + E_0$ and $N = N_3 x^3 + N_2 x^2 + N_1 x + N_0$. The point 1 gives the equation $N_0 + N_1 + N_2 + N_3 = 3(E_0 + E_1 + 1)$. The six equations have the solution $E = x^2 + 5$ and $N = x^3 + 2x^2 + 5x + 3$. Here $E = (x - 3)(x - 4)$, so the second and the fifth letter are wrong. The division gives $N = (x + 2)E$.
:::

::: check chk:bwd-welch
1. In @ex:bwd-welch, how many solutions has the system if $y$ is the codeword itself?
2. What are $E$ and $N$ for $t = 0$?
3. Where does the proof of @thm:bwd-welch use that the points are distinct?
:::
