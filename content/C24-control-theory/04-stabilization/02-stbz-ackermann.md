---
title: One input
---

For the broom on the cart the coefficients of $\det(sI - A - bK)$ were simple expressions in the gains, and we solved for the gains one at a time. Does this work for each controllable pair with one input, and is there a formula for $K$ that needs no expansion of a determinant?

## Placing the roots

Let $b \in \mathbb{R}^n$ be one column, and let $\chi_A(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \dots + a_n$. A row $K \in \mathbb{R}^{1 \times n}$ gives the closed loop $A + bK$. To choose $K$ so that $\det(sI - A - bK)$ is a given polynomial is **pole placement**: the roots of this polynomial are the poles of the closed loop. We write $\mathcal{C}(A, b) = [b, Ab, \dots, A^{n-1} b]$ as in @def:ctrb-gramian, and $e_n$ is the last unit vector of $\mathbb{R}^n$.

::: theorem thm:stbz-ackermann (Ackermann's formula) {lean="none: no Lean tie is planned"}
Let $n \ge 1$, let $(A, b)$ be a controllable pair with one input, and let $p(s) = s^n + p_1 s^{n-1} + \dots + p_n$ be a real monic polynomial of degree $n$. Then there is exactly one row $K \in \mathbb{R}^{1 \times n}$ with $\det(sI - A - bK) = p(s)$, namely
$$ K = -e_n^{\mathsf T} \, \mathcal{C}(A, b)^{-1} \, p(A) . $$ {#eq:stbz-ackermann}
:::

The polynomial $p$ can have multiple roots and complex roots in pairs; only its real coefficients enter. The formula is **Ackermann's formula**. With the law $u = -Kx$ of many books the minus sign of @eq:stbz-ackermann goes away.

::: proof
Existence and uniqueness. By @thm:ctrb-companion there is an invertible $S$ with $S^{-1} A S = A_c$ and $S^{-1} b = e_n$, where $A_c$ has ones above the diagonal, the last row $(-a_n, \dots, -a_1)$, and zeros elsewhere. For a row $K$ put $\tilde K = KS = (\tilde k_1, \dots, \tilde k_n)$. Then
$$ S^{-1} (A + bK) S = A_c + e_n \tilde K . $$
This matrix has the same form as $A_c$, with the last row $(-a_n + \tilde k_1, \dots, -a_1 + \tilde k_n)$. It is the transpose of the companion matrix $C(q)$ of A2 for $q(s) = s^n + (a_1 - \tilde k_n) s^{n-1} + \dots + (a_n - \tilde k_1)$, and by @thm:rcf-cyclic-companion the characteristic polynomial of $C(q)$ is $q$. A matrix and its transpose have the same characteristic polynomial, and so have similar matrices. So $\det(sI - A - bK) = q(s)$, and $q = p$ holds if and only if $\tilde k_j = a_{n+1-j} - p_{n+1-j}$ for $j = 1, \dots, n$. Exactly one $\tilde K$ satisfies this, so exactly one $K = \tilde K S^{-1}$ satisfies $\det(sI - A - bK) = p(s)$.

The formula. Let $K$ be this row and $F = A + bK$, and put $p_0 = 1$. By induction on $k$,
$$ F^k = A^k + \sum_{j=0}^{k-1} A^{k-1-j} \, b K F^j \qquad (k \ge 0) , $$
since $F^{k+1} = A F^k + bK F^k$. By @thm:minp-cayley-hamilton, $p(F) = \chi_F(F) = 0$. So
$$ 0 = p(F) = \sum_{k=0}^{n} p_{n-k} F^k = p(A) + \sum_{i=0}^{n-1} A^i b \, R_i , $$
where each $R_i$ is a row that collects the terms with $A^i b$ in front. The power $A^{n-1} b$ occurs only for $k = n$ and $j = 0$, so $R_{n-1} = p_0 K = K$. In matrix form, $p(A) = -\mathcal{C}(A, b) R$, where $R$ has the rows $R_0, \dots, R_{n-1}$. The matrix $\mathcal{C}(A, b)$ is invertible by @thm:ctrb-kalman, so $\mathcal{C}(A, b)^{-1} p(A) = -R$, and its last row is $-K$. This is @eq:stbz-ackermann.
:::

For $n = 1$ the pair is $(a, b)$ with $b \ne 0$, and $p(s) = s + p_1$. Then $\mathcal{C}(a, b) = b$ and @eq:stbz-ackermann gives $K = -(a + p_1) / b$, so that $a + bK = -p_1$, as it must be.

::: example ex:stbz-double-integrator (The double integrator)
Let $x_1' = x_2$, $x_2' = u$, so that
$$ A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ 1 \end{bmatrix} . $$
For $K = (k_1, k_2)$ the matrix $A + bK$ has the rows $(0, 1)$ and $(k_1, k_2)$, so $\det(sI - A - bK) = s^2 - k_2 s - k_1$. For the double root $-1$ we need $p(s) = s^2 + 2s + 1$. By hand, $k_1 = -1$ and $k_2 = -2$. By the formula, $\mathcal{C}(A, b) = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is its own inverse, its last row is $(1, 0)$, and
$$ p(A) = A^2 + 2A + I = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} , \qquad K = -(1, 0) \, p(A) = (-1, -2) . $$
So the law is $u = -x_1 - 2 x_2$.
:::

For the broom on the cart, @eq:stbz-ackermann gives the two rows of gains of @ex:stbz-cart-gains, and the program of this chapter checks this in rational numbers. A third choice has complex roots in a pair: $(s^2 + 4s + 8)^2$ has the roots $-2 \pm 2i$, each twice, and @eq:stbz-cart-poly gives $k_1 = k_2 = 64 / 9.81 = 6.524$, $k_3 = 48.334$ and $k_4 = 14.524$. @fig:stbz-poles compares the three choices.

::: figure fig:stbz-poles {fig=c24-stbz-poles width=0.95}
The broom on the cart from $\theta(0) = 0.1$ rad, with the cart at rest at $z = 0$. (a) The roots of the closed loop: black dots for $-1, -1, -2, -2$, circles for $-2 \pm 2i$ and the accent dot for $-3$; a small number gives the multiplicity. The open loop has the roots $0$, $0$ and $\pm 3.132$, which are not drawn. (b) The control $u(t)$ for the three laws, marked by their roots. Faster roots need a larger push at the start.
:::

```go file=examples/C24/stabilize/stabilize.go region=ackermann
// Ackermann returns K = -e_n^T C(A, b)^{-1} p(A) of eq:stbz-ackermann,
// where p holds p_1, ..., p_n. The value ok is false when b has more than
// one column, p has the wrong length, or the pair is not controllable.
func Ackermann(a, b linsys.Rat, p []*big.Rat) (k linsys.Rat, ok bool) {
    n := len(a)
    c := linsys.CtrbRat(a, b)
    if len(b[0]) != 1 || len(p) != n || linsys.RankRat(c) < n {
        return nil, false
    }
    last := linsys.Block(linsys.InverseRat(c), n-1, n, 0, n)
    k = linsys.MulRat(last, PolyAt(p, a))
    for _, x := range k[0] {
        x.Neg(x)
    }
    return k, true
}
```

## When the formula fails

Without controllability, $\mathcal{C}(A, b)$ has no inverse, and some roots cannot move at all. Let
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
For every row $K = (k_1, k_2)$ the matrix $A + bK$ has the second row $(0, -1)$, and $\det(sI - A - bK) = (s - 1 - k_1)(s + 1)$. The root $-1$ stays, so $p(s) = (s + 2)^2$ is out of reach. The second coordinate obeys $x_2' = -x_2$ for every control, and it decays like $e^{-t}$ by itself. Uniqueness also fails with two inputs: for $x_1' = u_1$, $x_2' = u_2$ both $K = \operatorname{diag}(-1, -2)$ and the gain of @ex:stbz-heymann give the polynomial $(s + 1)(s + 2)$.

::: check chk:stbz-ackermann
1. For the double integrator, find the gains for the roots $-1 \pm i$, by hand and by @eq:stbz-ackermann.
2. Let $n = 1$, $a = 3$ and $b = 2$. Which $K$ gives the root $-5$?
3. Why does @eq:stbz-ackermann need no condition on the roots of $p$?
:::
