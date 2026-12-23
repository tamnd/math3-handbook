---
title: The dual basis
---

A basis of $V$ gives coordinates, and each coordinate is a functional. These coordinate functionals form a basis of $V^{*}$ when $V$ is finite-dimensional. This section proves that, and computes the dual basis of a basis of $F^n$.

## Coordinates are functionals

Let $b_1, \dots, b_n$ be a basis of $V$. Each $v$ in $V$ is $v = c_1 b_1 + \dots + c_n b_n$ for exactly one list of scalars, its [[coordinate-vector|coordinates]]. The map $v \mapsto c_i$ is linear, since the coordinates of $u + v$ are the sums of the coordinates. It sends $b_i$ to 1 and the other $b_j$ to 0.

::: definition def:dual-basis (Dual basis)
Let $b_1, \dots, b_n$ be a basis of $V$. The **dual basis** is the list of functionals $\varphi_1, \dots, \varphi_n$ with
$$ \varphi_i(b_j) = \delta_{ij} = \begin{cases} 1 & \text{if } i = j , \\ 0 & \text{if } i \neq j . \end{cases} $$ {#eq:dual-delta}
:::

::: lean def:dual-basis
:::

By @thm:fld-free-on-basis there is exactly one linear map $\varphi_i \colon V \to F$ with these values on the basis, so the definition makes sense. The functional $\varphi_i$ is the $i$-th coordinate: $\varphi_i(v) = c_i$. The symbol $\delta_{ij}$ is the Kronecker delta.

::: theorem thm:dual-basis (The dual basis is a basis)
Let $b_1, \dots, b_n$ be a basis of $V$, with dual basis $\varphi_1, \dots, \varphi_n$. Then $\varphi_1, \dots, \varphi_n$ is a basis of $V^{*}$, and for each $\varphi$ in $V^{*}$ and each $v$ in $V$
$$ \varphi = \sum_{i=1}^{n} \varphi(b_i) \, \varphi_i , \qquad v = \sum_{i=1}^{n} \varphi_i(v) \, b_i . $$ {#eq:dual-expansions}
In particular $\dim V^{*} = \dim V$.
:::

::: proof
The second formula says that $\varphi_i(v)$ is the $i$-th coordinate of $v$, which we saw above. For the first, both sides are linear maps $V \to F$, and on $b_j$ the right side gives $\sum_i \varphi(b_i) \delta_{ij} = \varphi(b_j)$. Two linear maps that agree on a basis are equal (@thm:fld-free-on-basis). So the $\varphi_i$ span $V^{*}$. They are independent: if $\sum_i a_i \varphi_i = 0$, apply both sides to $b_j$ to get $a_j = 0$.
:::

::: lean thm:dual-basis
:::

The first formula of @eq:dual-expansions says that the coordinates of a functional in the dual basis are its values on the basis. The two formulas are mirror images.

## The dual basis of F^n

Let $b_1, \dots, b_n$ be a basis of $F^n$, and let $B$ be the matrix with the columns $b_1, \dots, b_n$. It is invertible. By @ex:dual-rows each functional $\varphi_i$ is a row. The conditions @eq:dual-delta say that row $i$ times column $j$ of $B$ is $\delta_{ij}$. Put the rows $\varphi_1, \dots, \varphi_n$ in a matrix $\Phi$. Then the conditions say $\Phi B = I$, that is, $\Phi = B^{-1}$.

::: algorithm alg:dual-basis (Dual basis of a basis of F^n)
1. form the $n \times 2n$ matrix $[B \mid I]$, where the columns of $B$ are $b_1, \dots, b_n$
2. bring it to reduced row echelon form with @alg:fld-rref
3. if the left block is not $I$, stop: the $b_j$ are not a basis
4. the right block is $B^{-1}$; return its rows $\varphi_1, \dots, \varphi_n$
:::

```go file=examples/A2/dual/dual.go region=dualbasis
m := make([][]E, n) // the n by 2n matrix [B | I]
for i := 0; i < n; i++ {
    m[i] = make([]E, 2*n)
    for j := 0; j < n; j++ {
        m[i][j] = b[j][i] // column j of B is the vector b_j
        m[i][n+j] = f.Zero()
    }
    m[i][n+i] = f.One()
}
r, piv := field.RREF(f, m)
if len(piv) < n || piv[n-1] != n-1 {
    return nil, ErrNotBasis // B is singular
}
phi := make([][]E, n) // r is [I | B^-1]; row i of B^-1 is phi_i
for i := 0; i < n; i++ {
    phi[i] = r[i][n:]
}
```

The program runs over any field of Chapter 1. Its tests check $\varphi_i(b_j) = \delta_{ij}$ for random bases of $\mathbb{F}_7^4$ and of $\mathbb{Q}^3$. The cost is that of one row reduction, about $n^3$ operations.

::: example ex:dual-skew (A skew basis of the plane)
Take $b_1 = (2, 1)$ and $b_2 = (1, 1)$ in $\mathbb{R}^2$. Then
$$ B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \qquad B^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}, $$
so $\varphi_1(x, y) = x - y$ and $\varphi_2(x, y) = -x + 2y$. Check: $\varphi_1(b_1) = 1$, $\varphi_1(b_2) = 0$, $\varphi_2(b_1) = 0$, $\varphi_2(b_2) = 1$. The vector $v = (3, 1)$ has the coordinates $\varphi_1(v) = 2$ and $\varphi_2(v) = -1$, and indeed $2 b_1 - b_2 = (3, 1)$.
:::

@fig:dual-basis-skew draws this example. The level line $\varphi_1 = 0$ is the line through $b_2$, and the line $\varphi_1 = 1$ passes through the tip of $b_1$. So $\varphi_1$ measures how far a vector goes in the direction of $b_1$, counted along the direction of $b_2$.

::: figure fig:dual-basis-skew {fig=a2-dual-basis-skew width=1}
The dual basis of $b_1 = (2, 1)$, $b_2 = (1, 1)$. (a) The level lines of $\varphi_1 = x - y$ are parallel to $b_2$; the line $\varphi_1 = 0$ contains $b_2$ and the line $\varphi_1 = 1$ contains the tip of $b_1$. (b) The level lines of $\varphi_2 = -x + 2y$ are parallel to $b_1$, with the same roles exchanged.
:::

::: pitfall pit:dual-depends-on-all (The functional $\varphi_1$ depends on the whole basis)
It is natural to think that $\varphi_1$ is fixed by $b_1$. It is not. Keep $b_1 = (2, 1)$ from @ex:dual-skew and replace $b_2$ by $(0, 1)$. The new inverse matrix gives $\varphi_1(x, y) = x/2$, not $x - y$. The level lines of $\varphi_1$ are parallel to $b_2$, so they turn when $b_2$ turns. There is no such thing as "the functional dual to the vector $b_1$" without the rest of the basis.
:::

## Matrices and the trace

The space $F^{n \times n}$ has the basis of the matrix units $E_{ij}$, with the entry 1 at the place $(i, j)$ and 0 elsewhere. The dual basis consists of the entry functionals $X \mapsto x_{ij}$, by @thm:dual-basis. So each functional on $F^{n \times n}$ is $f(X) = \sum_{i, j} f(E_{ij}) \, x_{ij}$. The product rule $E_{ij} E_{kl} = \delta_{jk} E_{il}$ then pins down the trace.

::: proposition prop:dual-trace-unique (The trace is the only functional with f(XY) = f(YX)) {lean="none: Mathlib has the trace, but not this property that fixes it up to a scalar; the proof is a computation with the matrix units"}
Let $f$ be a functional on $F^{n \times n}$ with $f(XY) = f(YX)$ for all matrices $X$ and $Y$. Then $f = c \operatorname{tr}$ for a scalar $c$.
:::

::: proof
Let $i \neq j$. Then $E_{ij} = E_{ii} E_{ij}$, while $E_{ij} E_{ii} = 0$, so $f(E_{ij}) = f(E_{ij} E_{ii}) = f(0) = 0$. Next, $E_{ij} E_{ji} = E_{ii}$ and $E_{ji} E_{ij} = E_{jj}$, so $f(E_{ii}) = f(E_{jj})$. Call this common value $c$. Then $f(X) = \sum_{i, j} f(E_{ij}) x_{ij} = c \sum_i x_{ii} = c \operatorname{tr} X$.
:::

The trace has $\operatorname{tr}(XY) = \operatorname{tr}(YX)$, so the proposition says that it is, up to a factor, the only functional with this rule. This is one reason why the trace appears so often: it is forced on us.

## Infinite dimension

In @thm:dual-basis the basis is finite, and the proof uses this in the first formula of @eq:dual-expansions, a finite sum. Without it the theorem fails.

::: example ex:dual-polys-not-basis (The coefficient functionals do not span)
Let $V = F[x]$ with the basis $1, x, x^2, \dots$, and let $\varphi_k$ be the functional that reads the coefficient of $x^k$. These $\varphi_k$ satisfy @eq:dual-delta and are independent. They do not span $V^{*}$. The functional $\operatorname{ev}_1(p) = p(1)$, the sum of all coefficients, is not a finite combination $\sum_{k \leq N} a_k \varphi_k$: such a combination is 0 on $x^{N+1}$, while $\operatorname{ev}_1(x^{N+1}) = 1$.
:::

So in infinite dimension the coordinate functionals are independent, but $V^{*}$ is larger than their span. A functional on $F[x]$ is free on the basis $x^k$, so it can take any values $\varphi(x^k)$, infinitely many of them nonzero. A level 4 exercise shows that $V^{*}$ even has a larger dimension than $V$.

::: check chk:dual-basis
1. Find the dual basis of $b_1 = (1, 0)$, $b_2 = (1, 1)$ in $\mathbb{R}^2$.
2. With this dual basis, find the coordinates of $v = (5, 3)$.
3. Let $\varphi_1, \varphi_2, \varphi_3$ be the dual basis of a basis of $V$. Write the functional $\varphi$ with $\varphi(b_1) = 2$, $\varphi(b_2) = 0$, $\varphi(b_3) = -1$ in the dual basis.
:::
