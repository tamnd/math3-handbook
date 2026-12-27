---
title: Householder reflections
---

Gram-Schmidt builds $Q$ column by column from the columns of $A$, and $R$ comes out on the side. There is a second way to reach $A = QR$, which goes the other way round. Multiply $A$ on the left by orthogonal matrices, chosen to clear the entries below the diagonal one column at a time, as elimination does with row operations. The result is triangular, and that is $R$. Each factor is a reflection in a mirror, and the reflections give a $Q$ whose columns are orthonormal to the last digit of the machine, however close to dependent the columns of $A$ are.

## Reflections

::: definition def:householder-reflection (Householder reflection)
Let $\mathbf{v}$ be a nonzero vector of $\mathbb{R}^m$. The **Householder reflection** with the normal $\mathbf{v}$ is the $m \times m$ matrix
$$ H = I - \frac{2\,\mathbf{v}\mathbf{v}^{\mathsf T}}{\mathbf{v}^{\mathsf T}\mathbf{v}} . $$ {#eq:orth-householder}
:::

::: lean def:householder-reflection
:::

The matrix $\mathbf{v}\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$ is the projection on the line of $\mathbf{v}$ by @eq:orth-line-matrix. So $H\mathbf{x}$ is $\mathbf{x}$ minus twice its part along $\mathbf{v}$: the part in the plane $\mathbf{v}^{\perp}$ stays, and the part along $\mathbf{v}$ turns over. This is the reflection across the mirror $\mathbf{v}^{\perp}$, as @ex:orth-symmetric-reflection found for one $\mathbf{v}$ in $\mathbb{R}^3$. Only the direction of $\mathbf{v}$ matters: $c\mathbf{v}$ gives the same $H$ for each $c \neq 0$.

::: proposition prop:orth-householder (Properties of a reflection)
Let $H$ be the Householder reflection with the normal $\mathbf{v}$. Then $H^{\mathsf T} = H$, $H^{\mathsf T}H = H^2 = I$, $H\mathbf{v} = -\mathbf{v}$, and $H\mathbf{w} = \mathbf{w}$ for each $\mathbf{w}$ orthogonal to $\mathbf{v}$. In particular $H$ is orthogonal.
:::

::: proof
Write $P = \mathbf{v}\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$, so $H = I - 2P$. Then $P^{\mathsf T} = P$ and $P^2 = P$, as for each projection matrix (@prop:orth-projection-matrix). So $H^{\mathsf T} = H$, and $H^2 = I - 4P + 4P^2 = I$. Next, $P\mathbf{v} = \mathbf{v}(\mathbf{v}^{\mathsf T}\mathbf{v})/(\mathbf{v}^{\mathsf T}\mathbf{v}) = \mathbf{v}$, so $H\mathbf{v} = \mathbf{v} - 2\mathbf{v} = -\mathbf{v}$. If $\mathbf{v}^{\mathsf T}\mathbf{w} = 0$, then $P\mathbf{w} = \mathbf{0}$ and $H\mathbf{w} = \mathbf{w}$.
:::

::: lean prop:orth-householder
:::

A reflection can send a vector to any other vector of the same length. The mirror is the plane halfway between them.

::: proposition prop:orth-householder-target (A reflection to a given vector)
Let $\mathbf{x} \neq \mathbf{y}$ be vectors of $\mathbb{R}^m$ with $\lVert \mathbf{x} \rVert = \lVert \mathbf{y} \rVert$, and let $H$ be the Householder reflection with the normal $\mathbf{v} = \mathbf{x} - \mathbf{y}$. Then $H\mathbf{x} = \mathbf{y}$.
:::

::: proof
Since $\lVert \mathbf{x} \rVert^2 = \lVert \mathbf{y} \rVert^2$,
$$ \mathbf{v}^{\mathsf T}\mathbf{v} = \lVert \mathbf{x} \rVert^2 - 2\,\mathbf{x}^{\mathsf T}\mathbf{y} + \lVert \mathbf{y} \rVert^2 = 2(\lVert \mathbf{x} \rVert^2 - \mathbf{y}^{\mathsf T}\mathbf{x}) = 2\,\mathbf{v}^{\mathsf T}\mathbf{x} . $$
So $H\mathbf{x} = \mathbf{x} - \mathbf{v}\,(2\mathbf{v}^{\mathsf T}\mathbf{x})/(\mathbf{v}^{\mathsf T}\mathbf{v}) = \mathbf{x} - \mathbf{v} = \mathbf{y}$.
:::

::: lean prop:orth-householder-target
:::

To clear a column below its first entry, take $\mathbf{y} = \alpha\mathbf{e}_1$ with $\alpha = \pm\lVert \mathbf{x} \rVert$. Both signs work.

::: example ex:orth-reflect-34 (Two mirrors for one vector)
Let $\mathbf{x} = (3, 4)$, so $\lVert \mathbf{x} \rVert = 5$. For $\mathbf{y} = (5, 0)$ the normal is $\mathbf{v} = (-2, 4)$, $\mathbf{v}^{\mathsf T}\mathbf{v} = 20$, and
$$ H = I - \frac{2}{20}\begin{bmatrix} 4 & -8 \\ -8 & 16 \end{bmatrix} = \begin{bmatrix} 0.6 & 0.8 \\ 0.8 & -0.6 \end{bmatrix}, \qquad H\mathbf{x} = \begin{bmatrix} 1.8 + 3.2 \\ 2.4 - 2.4 \end{bmatrix} = \begin{bmatrix} 5 \\ 0 \end{bmatrix} . $$
For $\mathbf{y} = (-5, 0)$ the normal is $\mathbf{v} = (8, 4)$, $\mathbf{v}^{\mathsf T}\mathbf{v} = 80$, and
$$ H = I - \frac{2}{80}\begin{bmatrix} 64 & 32 \\ 32 & 16 \end{bmatrix} = \begin{bmatrix} -0.6 & -0.8 \\ -0.8 & 0.6 \end{bmatrix}, \qquad H\mathbf{x} = \begin{bmatrix} -5 \\ 0 \end{bmatrix} . $$
@fig:householder-mirror shows the two mirrors.
:::

::: figure fig:householder-mirror {fig=a1-householder-mirror width=0.95}
Two reflections that send $\mathbf{x} = (3, 4)$ to the first axis. (a) The mirror orthogonal to $\mathbf{v} = (-2, 4)$ sends $\mathbf{x}$ to $(5, 0)$. (b) The mirror orthogonal to $\mathbf{v} = (8, 4)$ sends $\mathbf{x}$ to $(-5, 0)$. The arc of radius 5 shows that the length stays the same.
:::

In exact arithmetic the two choices are equally good. In floating point one of them is much better. The first entry of $\mathbf{v} = \mathbf{x} - \alpha\mathbf{e}_1$ is $x_1 - \alpha$. If $\alpha$ has the same sign as $x_1$ and $\mathbf{x}$ points almost along $\mathbf{e}_1$, then $x_1$ and $\alpha$ are almost equal, and their difference loses most of its digits to cancellation. If $\alpha$ has the sign opposite to $x_1$, the difference adds two numbers of one sign, and nothing is lost. So we take $\alpha = -\operatorname{sign}(x_1)\lVert \mathbf{x} \rVert$. The Go function `Reflector` makes this choice.

```go file=examples/A1/qr/householder.go region=reflector
alpha = Norm(x)
if x[0] > 0 {
    alpha = -alpha // alpha has the sign opposite to x_1
}
v = append([]float64(nil), x...)
v[0] -= alpha // v = x - alpha e_1, the normal of the mirror
return v, alpha
```

For $\mathbf{x} = (3, 4)$ it returns $\mathbf{v} = (8, 4)$ and $\alpha = -5$, the second mirror of @fig:householder-mirror.

::: pitfall pit:orth-householder-sign
Take $\mathbf{x} = (1, 10^{-9})$ and the sign that sends it to $+\lVert \mathbf{x} \rVert\mathbf{e}_1$. In double precision $\lVert \mathbf{x} \rVert = \sqrt{1 + 10^{-18}}$ rounds to 1, so the computed first entry of $\mathbf{v}$ is $1 - 1 = 0$, while the true one is about $-5 \cdot 10^{-19}$. The computed $\mathbf{v} = (0, 10^{-9})$ points along $\mathbf{e}_2$, and its reflection sends $\mathbf{x}$ to $(1, -10^{-9})$, not to $(1, 0)$: the entry that should be 0 is $10^{-9}$, ten million times the round-off of the machine. With the other sign, $\mathbf{v} = (2, 10^{-9})$, and the result is right to the last digit.
:::

## QR by reflections

Let $A$ be $m \times n$ with $m \ge n$. The first reflection $H_1$ sends the first column of $A$ to $\alpha_1\mathbf{e}_1$, so $H_1A$ has zeros below its first entry. The second reflection acts only on the entries $2, \dots, m$: its normal has a 0 in place 1, so it keeps row 1 and keeps the zeros of column 1. It clears column 2 below the diagonal. After $n$ steps (or $n - 1$, if $m = n$) the matrix $R = H_n \cdots H_2H_1A$ is upper triangular. Each $H_k$ is orthogonal and equal to its own inverse, so
$$ A = H_1H_2 \cdots H_n R = QR, \qquad Q = H_1H_2 \cdots H_n . $$ {#eq:orth-householder-qr}
Here $Q$ is an orthogonal $m \times m$ matrix by @prop:orth-matrix-group, and $R$ is $m \times n$ with zeros below the diagonal. The first $n$ columns of $Q$ and the first $n$ rows of $R$ give a factorization as in @def:qr-factorization.

::: algorithm alg:householder-qr (Householder QR)
1. $R \leftarrow A$, $Q \leftarrow I_m$
2. for $k = 1, \dots, \min(n, m - 1)$:
3. | $\mathbf{x} \leftarrow$ the entries $k, \dots, m$ of column $k$ of $R$
4. | $\alpha \leftarrow -\operatorname{sign}(x_1)\lVert \mathbf{x} \rVert$, $\mathbf{v} \leftarrow \mathbf{x} - \alpha\mathbf{e}_1$
5. | for each column $j = k, \dots, n$ of $R$: replace its entries $k, \dots, m$, say $\mathbf{r}$, by $\mathbf{r} - 2\mathbf{v}(\mathbf{v}^{\mathsf T}\mathbf{r})/\mathbf{v}^{\mathsf T}\mathbf{v}$
6. | for each row of $Q$: replace its entries $k, \dots, m$, say $\mathbf{s}^{\mathsf T}$, by $\mathbf{s}^{\mathsf T} - 2(\mathbf{s}^{\mathsf T}\mathbf{v})\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$
7. return $Q$ and $R$
:::

Step 5 applies $H_k$ to $R$ and step 6 multiplies $Q$ by $H_k$ on the right, both without forming $H_k$. The Go function `Householder` follows the steps; Go counts from 0, so the loop runs while `k < n` and `k < m-1`.

```go file=examples/A1/qr/householder.go region=factor
for k := 0; k < n && k < m-1; k++ {
    v, _ := Reflector(Column(r, k)[k:]) // the part of column k on and below the diagonal
    vv := Dot(v, v)
    if vv == 0 {
        continue // that part is already zero
    }
    for j := k; j < n; j++ { // r <- H r, one column at a time
        s := 0.0
        for i := k; i < m; i++ {
            s += v[i-k] * r[i][j]
        }
        for i := k; i < m; i++ {
            r[i][j] -= 2 * s / vv * v[i-k]
        }
    }
    for i := 0; i < m; i++ { // q <- q H, one row at a time
        s := 0.0
        for l := k; l < m; l++ {
            s += q[i][l] * v[l-k]
        }
        for l := k; l < m; l++ {
            q[i][l] -= 2 * s / vv * v[l-k]
        }
    }
}
```

::: example ex:orth-householder-qr (Householder QR of a $2 \times 2$ matrix)
Let $A = \begin{bmatrix} 3 & 1 \\ 4 & 3 \end{bmatrix}$. Column 1 is $(3, 4)$, so $\alpha = -5$ and $\mathbf{v} = (8, 4)$, and $H_1$ is the second matrix of @ex:orth-reflect-34. Then $H_1(3, 4) = (-5, 0)$ and $H_1(1, 3) = (-0.6 - 2.4, -0.8 + 1.8) = (-3, 1)$:
$$ R = H_1A = \begin{bmatrix} -5 & -3 \\ 0 & 1 \end{bmatrix}, \qquad Q = H_1 = \begin{bmatrix} -0.6 & -0.8 \\ -0.8 & 0.6 \end{bmatrix} . $$
These are the numbers that the test of `Householder` checks. The diagonal of $R$ has the entry $-5 < 0$. Change the sign of row 1 of $R$ and of column 1 of $Q$; this keeps the product, because it inserts $D^2 = I$ with $D = \operatorname{diag}(-1, 1)$. The result is $R = \begin{bmatrix} 5 & 3 \\ 0 & 1 \end{bmatrix}$ and $Q = \begin{bmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{bmatrix}$. By @thm:qr this must be what Gram-Schmidt gives, and it is: $\mathbf{q}_1 = (3, 4)/5$, $r_{12} = (1, 3) \cdot \mathbf{q}_1 = 3$, $\mathbf{v}_2 = (1, 3) - 3\mathbf{q}_1 = (-0.8, 0.6)$, $r_{22} = 1$.
:::

## Cost and accuracy

Step 5 at stage $k$ works on a block of $m - k + 1$ rows and $n - k + 1$ columns with about 4 operations per entry. The sum over $k$ is about $2mn^2 - \tfrac23 n^3$ operations for $R$, or $\tfrac43 n^3$ for a square matrix [@trefethenbau1997, Lecture 10]. Gram-Schmidt takes about $2mn^2$. So for a square matrix Householder is cheaper, and for a tall matrix the two cost about the same. Step 6 is extra work, and programs that only need $Q^{\mathsf T}\mathbf{b}$ skip it: they keep the vectors $\mathbf{v}$ and apply the reflections to $\mathbf{b}$ one at a time.

The difference in accuracy is large. @fig:loss-of-orthogonality measures it on the Hilbert matrices of @sec:cost, whose columns are close to dependent. For each method it computes $\lVert Q^{\mathsf T}Q - I \rVert$, the square root of the sum of the squared entries, which is 0 for exact orthonormal columns. The Go test `TestLossOfOrthogonality` does the same for the order 10 and finds about $3.5$ for classical Gram-Schmidt, $2.6 \cdot 10^{-4}$ for modified Gram-Schmidt and $2.5 \cdot 10^{-15}$ for Householder.

::: figure fig:loss-of-orthogonality {fig=a1-loss-of-orthogonality width=0.75}
The loss of orthogonality $\lVert Q^{\mathsf T}Q - I \rVert$ of the computed $Q$ for the Hilbert matrix of order $n$, on a scale of powers of 10. Classical Gram-Schmidt loses all orthogonality by $n = 7$, modified Gram-Schmidt keeps a few digits, and Householder keeps all of them for every $n$.
:::

Each Householder step multiplies by a matrix that is orthogonal up to round-off, and products of orthogonal matrices stay orthogonal, so the computed $Q$ is orthogonal to the last digits, whatever $A$ is [@higham2002, Chapter 19]. The columns that Gram-Schmidt makes are differences of nearly equal vectors when the columns of $A$ are close to dependent, and the round-off in them is not small compared with what is left. Modified Gram-Schmidt loses orthogonality in proportion to how close to dependent the columns are; classical Gram-Schmidt can lose it in proportion to the square of that. Chapter 11 measures "close to dependent" by a number, the condition number, and shows the same split between the normal equations and QR.

A third way to reach $R$ uses rotations in place of reflections. A rotation in the plane of two coordinates, a Givens rotation, clears one entry at a time. It costs more for a full matrix, but it is the method of choice when $A$ has few nonzero entries below the diagonal.

::: pitfall pit:orth-householder-form-h
Never form $H$ as an $m \times m$ matrix. The product $H\mathbf{r} = \mathbf{r} - 2\mathbf{v}(\mathbf{v}^{\mathsf T}\mathbf{r})/(\mathbf{v}^{\mathsf T}\mathbf{v})$ takes about $4m$ operations, while forming $H$ and multiplying by it takes $m^2$ storage and $2m^2$ operations for each column.
:::

::: check chk:householder
1. Find the Householder reflection that sends $(0, 1)$ to $(1, 0)$, and describe its mirror.
2. Which $\mathbf{v}$ does `Reflector` return for $\mathbf{x} = (-3, 4)$, and where does the reflection send $\mathbf{x}$?
3. Why does the second reflection of the QR process keep the zeros that the first one made in column 1?
:::
