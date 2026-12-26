---
title: Cramer's rule and the inverse
---

For a $2 \times 2$ matrix, Chapter 3 found the inverse with a formula, @eq:inverse-two: exchange the diagonal entries, change the sign of the other two, and divide by $ad - bc$. The entries $d$, $-b$, $-c$, $a$ of that matrix are cofactors. The same holds in every size.

::: definition def:adjugate (Adjugate)
The **adjugate** of an $n \times n$ matrix $A$ is the $n \times n$ matrix $\operatorname{adj} A$ whose entry $(i, j)$ is the cofactor $C_{ji}$. It is the transpose of the matrix of cofactors.
:::

::: lean def:adjugate
:::

Mind the order of the indices: the cofactor of the entry $(j, i)$ of $A$ goes to the place $(i, j)$. For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ the cofactors are $C_{11} = d$, $C_{12} = -c$, $C_{21} = -b$ and $C_{22} = a$, so
$$ \operatorname{adj} A = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} . $$

::: proposition prop:adjugate (The adjugate and the inverse)
For each $n \times n$ matrix $A$,
$$ A \operatorname{adj} A = (\operatorname{adj} A) A = (\det A)\, I . $$
So if $\det A \neq 0$, then
$$ A^{-1} = \frac{1}{\det A} \operatorname{adj} A . $$ {#eq:inverse-adjugate}
:::

::: proof
The entry $(i, k)$ of $A \operatorname{adj} A$ is $a_{i1}C_{k1} + a_{i2}C_{k2} + \dots + a_{in}C_{kn}$. For $k = i$ this is the expansion of $\det A$ along row $i$, by @prop:cofactor-expansion. For $k \neq i$, let $A'$ be the matrix $A$ with row $k$ replaced by row $i$. The cofactors $C_{k1}, \dots, C_{kn}$ do not use row $k$, so they are the same for $A$ and $A'$, and the sum is the expansion of $\det A'$ along row $k$. But $A'$ has two equal rows, so the sum is 0. This proves $A \operatorname{adj} A = (\det A) I$. The same argument with columns and @eq:cofactor-column gives $(\operatorname{adj} A) A = (\det A) I$. If $\det A \neq 0$, divide by $\det A$.
:::

::: lean prop:adjugate
:::

The proof shows a useful fact on the way: a row of $A$ times the cofactors of another row gives 0, an [expansion by alien cofactors]{.idx}.

::: example ex:inverse-adjugate (An inverse by cofactors)
Let $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 1 & 0 & 1 \end{bmatrix}$. Its nine cofactors are
$$ C_{11} = 1, \; C_{12} = 3, \; C_{13} = -1, \; C_{21} = -2, \; C_{22} = 1, \; C_{23} = 2, \; C_{31} = 6, \; C_{32} = -3, \; C_{33} = 1 . $$
Expansion along row 1 gives $\det A = 1 \cdot 1 + 2 \cdot 3 + 0 = 7$. Put $C_{ji}$ in the place $(i, j)$:
$$ A^{-1} = \frac17 \begin{bmatrix} 1 & -2 & 6 \\ 3 & 1 & -3 \\ -1 & 2 & 1 \end{bmatrix} . $$
Check one entry of $AA^{-1}$: row 2 of $A$ times column 2 is $\tfrac17(0 \cdot (-2) + 1 \cdot 1 + 3 \cdot 2) = 1$.
:::

## Cramer's rule

The formula for the inverse gives a formula for the solution of a square system.

::: corollary cor:cramer (Cramer's rule)
Let $A$ be an $n \times n$ matrix with $\det A \neq 0$, and let $\mathbf{b}$ be in $\mathbb{R}^n$. The system $A\mathbf{x} = \mathbf{b}$ has exactly one solution, and
$$ x_i = \frac{\det B_i}{\det A} \quad \text{for } i = 1, \dots, n , $$ {#eq:cramer}
where $B_i$ is the matrix $A$ with its column $i$ replaced by $\mathbf{b}$.
:::

::: proof
By @thm:det-invertible, $A$ is invertible, so the only solution is $\mathbf{x} = A^{-1}\mathbf{b} = \frac{1}{\det A} (\operatorname{adj} A) \mathbf{b}$. Entry $i$ of $(\operatorname{adj} A)\mathbf{b}$ is $C_{1i}b_1 + C_{2i}b_2 + \dots + C_{ni}b_n$. This is the expansion of $\det B_i$ along its column $i$. Indeed, $B_i$ has the entries $b_1, \dots, b_n$ in that column and agrees with $A$ in the others, so its cofactors along column $i$ are those of $A$.
:::

::: lean cor:cramer
:::

::: example ex:cramer-two (Cramer's rule for two unknowns)
Solve $2x + y = 3$ and $5x + 3y = 7$. Here $\det A = 2 \cdot 3 - 1 \cdot 5 = 1$, and
$$ x = \begin{vmatrix} 3 & 1 \\ 7 & 3 \end{vmatrix} = 2, \qquad y = \begin{vmatrix} 2 & 3 \\ 5 & 7 \end{vmatrix} = -1 . $$
Check: $2 \cdot 2 - 1 = 3$ and $5 \cdot 2 - 3 = 7$.
:::

Cramer's rule shows how the solution depends on the data: each $x_i$ is a fraction whose top and bottom are polynomials in the entries of $A$ and $\mathbf{b}$. If all entries are integers and $\det A = \pm 1$, then the solution has integer entries, and so has $A^{-1}$ by @eq:inverse-adjugate.

## Why programs do not use it

As a method, Cramer's rule is $n + 1$ determinants. Each one costs about $\tfrac23 n^3$ operations by elimination, so the rule costs about $\tfrac23 n^4$, while one elimination solves the system for about $\tfrac23 n^3$. With determinants by cofactors it is far worse. The Go function is short.

::: algorithm alg:cramer (Cramer's rule)
1. compute $d = \det A$ by @alg:det-elimination; if $d = 0$, stop: the rule does not apply
2. for $i = 1, 2, \dots, n$
3. | let $B_i$ be $A$ with column $i$ replaced by $\mathbf{b}$
4. | set $x_i = \det B_i / d$
5. return $\mathbf{x}$
:::

```go file=examples/A1/det/cramer.go region=cramer
n := len(a)
d := Det(a)
if d == 0 {
    return nil, ErrSingular
}
x := make([]float64, n)
for i := 0; i < n; i++ {
    bi := clone(a)
    for r := 0; r < n; r++ {
        bi[r][i] = b[r] // column i of a becomes b
    }
    x[i] = Det(bi) / d
}
return x, nil
```

@fig:cramer-cost shows the times of the three methods on random matrices. Cofactor expansion needs 20 seconds at $n = 11$, and at $n = 15$ it would need about a week. Cramer's rule with elimination grows one power of $n$ faster than elimination, and for $n = 256$ it is about 260 times slower. There is a second reason against the rule. With round-off, the solution that it computes can leave a much larger residual $A\mathbf{x} - \mathbf{b}$ than the solution of elimination with partial pivoting, already for $n = 2$ [@higham2002, Chapter 1].

::: figure fig:cramer-cost {fig=a1-cramer-cost width=0.9}
Time to solve $A\mathbf{x} = \mathbf{b}$ for a random $n \times n$ matrix, in Go on one core, on logarithmic scales. The cofactor expansion computes only $\det A$, grows like $n!$, and needs 20 seconds at $n = 11$. Cramer's rule with determinants by elimination grows like $n^4$, and elimination with back substitution like $n^3$; the dashed lines have these slopes.
:::

The value of Cramer's rule and of the adjugate lies in proofs and in small cases. They show that $A^{-1}$ and the solution depend continuously on the entries where $\det A \neq 0$, and they give exact answers for $2 \times 2$ and $3 \times 3$ systems with letters in them.

::: pitfall pit:cramer-singular
Cramer's rule needs $\det A \neq 0$. If $\det A = 0$, the system has no solution or infinitely many, and @eq:cramer divides by zero. Even when all $\det B_i$ are also 0, the rule does not tell which case holds; elimination does.
:::

::: check chk:cramer
1. Find $\operatorname{adj} A$ and $A^{-1}$ for $A = \begin{bmatrix} 4 & 3 \\ 1 & 1 \end{bmatrix}$.
2. Solve $x + 2y = 4$, $3x - y = 5$ by Cramer's rule.
3. A $3 \times 3$ matrix has $\det A = 2$. Find $\det(\operatorname{adj} A)$, using $A \operatorname{adj} A = (\det A) I$ and the product rule.
:::
