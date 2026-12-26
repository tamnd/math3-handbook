---
title: Convergents
---

Cutting an expansion short gives a sequence of fractions that approach the number.

::: definition def:cfr-convergent (Convergent)
Let $x = [a_0; a_1, a_2, \dots]$ be a finite or infinite expansion. For each $n$ for which $a_n$ exists, the number $c_n = [a_0; a_1, \dots, a_n]$ is the $n$-th **convergent** of $x$.
:::

::: lean def:cfr-convergent
:::

For $67/29 = [2; 3, 4, 2]$ the convergents are $2$, $2 + \frac13 = \frac73$, $[2; 3, 4] = \frac{30}{13}$ and $\frac{67}{29}$. Computing each one from the inside out is slow. A recurrence gives them all in one pass.

::: theorem thm:cfr-recurrence (The recurrence for the convergents) {lean="none: this library has the recurrences for the numerators and the denominators of the convergents, but not the formula for the value of the continued fraction with a real last term"}
Let $a_0, a_1, \dots$ be reals with $a_i \geq 1$ for $i \geq 1$. Put $p_{-2} = 0$, $p_{-1} = 1$, $q_{-2} = 1$, $q_{-1} = 0$, and for $n \geq 0$
$$
p_n = a_n p_{n-1} + p_{n-2}, \qquad q_n = a_n q_{n-1} + q_{n-2} .
$$
Then for $n \geq 0$ and each real $t \geq 1$,
$$
[a_0; a_1, \dots, a_{n-1}, t] = \frac{t p_{n-1} + p_{n-2}}{t q_{n-1} + q_{n-2}}, \qquad\text{and in particular}\qquad [a_0; a_1, \dots, a_n] = \frac{p_n}{q_n} .
$$
:::

::: proof
We use induction on $n$. For $n = 0$ the left side is $[t] = t$ and the right side is $(t \cdot 1 + 0)/(t \cdot 0 + 1) = t$. Assume the formula for $n$. Then
$$
\begin{aligned} [a_0; \dots, a_n, t] &= [a_0; \dots, a_{n-1}, a_n + 1/t] = \frac{(a_n + 1/t) p_{n-1} + p_{n-2}}{(a_n + 1/t) q_{n-1} + q_{n-2}} \\ &= \frac{p_n + p_{n-1}/t}{q_n + q_{n-1}/t} = \frac{t p_n + p_{n-1}}{t q_n + q_{n-1}} . \end{aligned}
$$
The case $t = a_n$ gives $c_n = p_n/q_n$.
:::

The table for $67/29$ starts with the two columns $n = -2, -1$, and each new column is $a_n$ times the last one plus the one before:

| $n$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- |
| $a_n$ | | | 2 | 3 | 4 | 2 |
| $p_n$ | 0 | 1 | 2 | 7 | 30 | 67 |
| $q_n$ | 1 | 0 | 1 | 3 | 13 | 29 |

For integer $a_n$ the recurrence is a product of matrices. The step from $n - 1$ to $n$ multiplies on the right by a matrix with determinant $-1$:
$$
\begin{pmatrix} p_n & p_{n-1} \\ q_n & q_{n-1} \end{pmatrix} = \begin{pmatrix} p_{n-1} & p_{n-2} \\ q_{n-1} & q_{n-2} \end{pmatrix} \begin{pmatrix} a_n & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix} \cdots \begin{pmatrix} a_n & 1 \\ 1 & 0 \end{pmatrix} .
$$

::: proposition prop:cfr-determinant (The determinant identity)
For $n \geq -1$, $p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}$. For $n \geq 0$, $p_n q_{n-2} - p_{n-2} q_n = (-1)^n a_n$. If the $a_n$ are integers, then $\gcd(p_n, q_n) = 1$, so each convergent $p_n/q_n$ is in lowest terms, and
$$
\frac{p_n}{q_n} - \frac{p_{n-1}}{q_{n-1}} = \frac{(-1)^{n-1}}{q_n q_{n-1}} \qquad (n \geq 1) .
$$
:::

::: proof
For $n = -1$, $p_{-1} q_{-2} - p_{-2} q_{-1} = 1 = (-1)^{-2}$. The recurrence gives $p_n q_{n-1} - p_{n-1} q_n = (a_n p_{n-1} + p_{n-2}) q_{n-1} - p_{n-1}(a_n q_{n-1} + q_{n-2}) = -(p_{n-1} q_{n-2} - p_{n-2} q_{n-1})$, so the sign flips at each step. The same substitution gives $p_n q_{n-2} - p_{n-2} q_n = a_n (p_{n-1} q_{n-2} - p_{n-2} q_{n-1}) = (-1)^n a_n$. A common divisor of $p_n$ and $q_n$ divides $\pm 1$. Divide the first identity by $q_n q_{n-1}$ for the last claim.
:::

::: lean prop:cfr-determinant
:::

For $67/29$ the identity at $n = 3$ reads $67 \cdot 13 - 30 \cdot 29 = 1$. This is Bézout's identity for 67 and 29, read off the table without running Euclid's algorithm backward. So $x = 13$, $y = 30$ solves $67x - 29y = 1$. Then $x = 13c$, $y = 30c$ solves $67x - 29y = c$. If $(x, y)$ is another solution, then $67(x - 13c) = 29(y - 30c)$, so $29 \mid x - 13c$ by Euclid's lemma. So the solutions are $x = 13c + 29t$, $y = 30c + 67t$ with $t \in \mathbb{Z}$.

In general, if $a/b = [a_0; \dots, a_n]$ in lowest terms with $b > 0$, then $p_n = a$, $q_n = b$, and $a q_{n-1} - b p_{n-1} = (-1)^{n-1}$. The convergents need big integers soon, since the $q_n$ grow at least as fast as the Fibonacci numbers. The Go code uses `math/big`.

```go file=examples/T1/contfrac/contfrac.go region=convergents
// Convergents returns the numerators p_n and the denominators q_n of the
// convergents of [a_0; a_1, ...], from p_{-1} = 1, q_{-1} = 0, p_0 = a_0 and
// q_0 = 1 by p_n = a_n p_{n-1} + p_{n-2} and q_n = a_n q_{n-1} + q_{n-2}.
func Convergents(a []*big.Int) (p, q []*big.Int) {
    p0, q0 := big.NewInt(1), big.NewInt(0)
    p1, q1 := new(big.Int).Set(a[0]), big.NewInt(1)
    p, q = []*big.Int{p1}, []*big.Int{q1}
    for _, an := range a[1:] {
        p2 := new(big.Int).Add(new(big.Int).Mul(an, p1), p0)
        q2 := new(big.Int).Add(new(big.Int).Mul(an, q1), q0)
        p0, q0, p1, q1 = p1, q1, p2, q2
        p, q = append(p, p2), append(q, q2)
    }
    return p, q
}
```

::: check chk:cfr-convergents
1. Compute the convergents of $[2; 3, 1, 4]$ with the table, and check the determinant identity at $n = 3$.
2. Use the result to solve $43x - 19y = 1$.
3. Why is $q_n \geq q_{n-1}$ for $n \geq 1$, and $q_n > q_{n-1}$ for $n \geq 2$?
:::
