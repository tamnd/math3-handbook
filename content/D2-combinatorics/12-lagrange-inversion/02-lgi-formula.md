---
title: The Lagrange inversion formula
---

This section states Lagrange's formula for the coefficients of $T$ and of its powers, and proves it with formal Laurent series. The proof is short, but it gives no hint why the factor $1/n$ appears. The proof with trees in @sec:lgi-plane-trees explains it.

::: theorem thm:lgi-lagrange-inversion (The Lagrange inversion formula) {lean="none: needs residues of formal Laurent series, not in Mathlib"}
Let $\phi$ be a formal power series, and let $T$ be the solution of $T = x \, \phi(T)$ with $T(0) = 0$. Then for $n \ge 1$,
$$ [x^n] \, T = \frac{1}{n} [w^{n-1}] \, \phi(w)^n . $$ {#eq:lgi-lagrange}
:::

The equation gives each coefficient of $T$ from the coefficients of a power of the known series $\phi$. This is the **Lagrange inversion formula**. The powers of $T$ have a formula of the same kind.

::: theorem thm:lgi-lagrange-powers (Lagrange inversion for powers) {lean="none: rests on Lagrange inversion"}
With $\phi$ and $T$ as in @thm:lgi-lagrange-inversion, for $k \ge 1$ and $n \ge 1$,
$$ [x^n] \, T^k = \frac{k}{n} [w^{n-k}] \, \phi(w)^n . $$ {#eq:lgi-powers}
For $n < k$ both sides are 0.
:::

The case $k = 1$ is @thm:lgi-lagrange-inversion. Before the proof, here are two examples.

::: example ex:lgi-catalan-motzkin (Catalan and Motzkin numbers)
For the plane trees, $\phi(w) = 1/(1 - w)$. The coefficient of $w^m$ in $(1 - w)^{-n}$ is $\binom{m + n - 1}{n - 1}$ by @eq:gf-negative-powers of D1. So
$$ [x^n] \, P = \frac{1}{n} \binom{2n - 2}{n - 1} = C_{n-1} , \qquad [x^n] \, P^k = \frac{k}{n} \binom{2n - k - 1}{n - 1} . $$
The plane trees with $n$ nodes are counted by $C_{n-1}$, as Chapter 1 found with the contour of the tree. The second formula counts the sequences of $k$ plane trees with $n$ nodes in all.

The plane trees in which each node has at most two children have $\phi(w) = 1 + w + w^2$. By Chapter 7 they are counted by the Motzkin numbers: there are $M_{n-1}$ such trees with $n$ nodes. So
$$ M_{n-1} = \frac{1}{n} [w^{n-1}] \, (1 + w + w^2)^n . $$
For $n = 4$ the coefficients of $(1 + w + w^2)^4$ are $1, 4, 10, 16, 19, \dots$, and $16/4 = 4 = M_3$.
:::

## Formal Laurent series

A [formal Laurent series]{.idx} in $w$ is a series $F = \sum_{n \ge -m} a_n w^n$ with finitely many terms of negative degree. Sums and products are defined as for power series, and each coefficient of a product is still a finite sum. A Laurent series $F \ne 0$ has a least degree $m$ with $a_m \ne 0$. Then $F = w^m U(w)$, where $U$ is a power series with $U(0) \ne 0$, and $F$ has the inverse $w^{-m} U(w)^{-1}$. The derivative $F' = \sum n a_n w^{n-1}$ follows the sum and product rules, as for power series.

The coefficient $[w^{-1}] F$ is the [formal residue]{.idx} of $F$. Two facts about it carry the proof.

::: proposition prop:lgi-residue (Two residues) {lean="none: needs the derivative of formal Laurent series, not in Mathlib"}
1. For each formal Laurent series $F$, $[w^{-1}] \, F' = 0$.
2. If $F = w^m U(w)$ with an integer $m$ and a power series $U$ with $U(0) \ne 0$, then $[w^{-1}] \, F'/F = m$.
:::

::: proof
1. The term $w^{-1}$ of $F'$ comes from the term $a_0 w^0$ of $F$, and its coefficient is $0 \cdot a_0 = 0$.
2. By the product rule, $F' = m w^{m-1} U + w^m U'$, so $F'/F = m/w + U'/U$. Since $U(0) \ne 0$, the quotient $U'/U$ is a power series, with no term $w^{-1}$.
:::

## The proof by residues

::: proof
We prove @thm:lgi-lagrange-powers. Suppose first that $\phi_0 \ne 0$. Then $\psi(w) = w/\phi(w)$ is a power series with $\psi(0) = 0$ and the coefficient $1/\phi_0 \ne 0$ of $w$. Since $T = x \, \phi(T)$ means $\psi(T) = x$, the series $T$ is the compositional inverse of $\psi$. By @thm:lgi-unique-solution it is also an inverse on the other side: $T(\psi(w)) = w$.

Write $T^k = \sum_m a_m x^m$ and put $x = \psi(w)$. Then
$$ w^k = \sum_{m \ge k} a_m \, \psi(w)^m . $$
Differentiate with the product rule, and divide by $\psi^n$:
$$ \frac{k \, w^{k-1}}{\psi(w)^n} = \sum_{m \ge k} m \, a_m \, \psi^{m-n-1} \psi' . $$
For $m \ne n$, the term $\psi^{m-n-1} \psi'$ is the derivative of $\psi^{m-n}/(m - n)$, so its residue is 0 by @prop:lgi-residue. For $m = n$ it is $\psi'/\psi$, with the residue 1, since $\psi = w \cdot (1/\phi)$. The term for $m$ has no terms below $w^{m-n-1}$, so each coefficient of the sum is a finite sum, and we may take the residue term by term. So
$$ n \, a_n = [w^{-1}] \, k \, w^{k-1} \psi(w)^{-n} = k \, [w^{-1}] \, w^{k-1-n} \phi(w)^n = k \, [w^{n-k}] \, \phi(w)^n . $$

If $\phi_0 = 0$, then $T = 0$, and the left side of @eq:lgi-powers is 0. The series $\phi^n$ has no terms below $w^n$, so the right side is 0 as well.
:::

The proof found the coefficient as a residue,
$$ [x^n] \, T^k = \frac{k}{n} [w^{-1}] \, \frac{w^{k-1}}{\psi(w)^n} . $$ {#eq:lgi-residue-form}
This form needs only the series $\psi$, and it is the natural one when a series $\psi$ is given and its inverse is wanted. N5 Complex Analysis reads $[w^{-1}]$ as a contour integral around 0, and the same computation is then the change of variables $x = \psi(w)$ in the integral.

::: example ex:lgi-inverse-series (The inverse of a series)
Let $\psi(w) = w - w^3$, and let $G$ be its compositional inverse. By @eq:lgi-residue-form with $k = 1$,
$$ [x^n] \, G = \frac{1}{n} [w^{-1}] \, w^{-n} (1 - w^2)^{-n} = \frac{1}{n} [w^{n-1}] \, (1 - w^2)^{-n} . $$
This is 0 for even $n$. For $n = 2j + 1$ it is $\frac{1}{2j + 1}\binom{3j}{j}$, so $G = x + x^3 + 3x^5 + 12x^7 + \dots$. These are the ternary trees of the next section.
:::

## The algorithm

@eq:lgi-powers needs the powers $\phi^m$ for $m < N$ to find the first $N$ coefficients. Each power is one product of series, from the one before.

::: algorithm alg:lgi-lagrange (Lagrange inversion)
1. input: $\phi_0, \dots, \phi_{N-1}$ and an integer $k \ge 1$
2. $p \leftarrow 1$, the series $\phi^0$
3. for $m = 1, 2, \dots, N - 1$:
4. | $p \leftarrow p \, \phi$, cut after $w^{N-1}$
5. | if $m \ge k$: $t_m \leftarrow \frac{k}{m} \, p_{m-k}$
6. return $t_k, \dots, t_{N-1}$, the coefficients of $T^k$
:::

The loop makes $N - 1$ products of series of length $N$, so it takes $O(N^3)$ operations on numbers. Iteration makes $N$ compositions, each of $N$ products, so it takes $O(N^4)$. The Go function `Powers` follows the algorithm with exact rational numbers, and `Coeffs` is the case $k = 1$. The test of `examples/D2/lagrange` compares the result with the iteration of @prop:lgi-iteration for six series $\phi$, and checks $T = x \, \phi(T)$ up to $x^{15}$.

```go file=examples/D2/lagrange/lagrange.go region=formula
p := series.One(n) // p = phi^m, known modulo w^n
for m := 1; m < n; m++ {
    p = series.Mul(p, ph)
    if m >= k {
        t[m].Mul(p[m-k], big.NewRat(int64(k), int64(m)))
    }
}
```

::: check chk:lgi-formula
1. Find $[x^n] \, T$ for $T = x \, (1 + T)^2$ by @eq:lgi-lagrange, and compare with @chk:lgi-equations.
2. Find $[x^5] \, P^2$ for the plane trees by @eq:lgi-powers, and check it by squaring $x + x^2 + 2x^3 + 5x^4$.
3. Find $[w^{-1}] \, (1 + w)^5/w^3$ and $[w^{-1}] \, \bigl((1 + w)^5\bigr)'$.
:::
