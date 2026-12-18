---
title: Rank deficiency and column pivoting
---

So far $A$ had full column rank. In data the columns are often nearly dependent, and the useful question is the numerical rank: how many singular values are above the level of the noise. The SVD of Chapter 5 answers it, at a high cost. QR with column pivoting answers it at the cost of QR in most cases, and this section shows where it can fail.

## Column pivoting

::: definition def:qrl-column-pivoting (Column pivoting)
QR with **column pivoting** computes $A \Pi = Q R$ with a permutation matrix $\Pi$. At step $k$ it moves the column with the largest norm in the rows $k$ to $m$ to position $k$, and then applies the reflection of step $k$ of @alg:qrl-householder-qr.
:::

The method is due to Businger and Golub [@businger1965].

::: algorithm alg:qrl-column-pivoting (Householder QR with column pivoting)
1. for $k = 1, \dots, n$:
2. | find $p \ge k$ with $\lVert W_{k : m, p} \rVert_2$ largest
3. | exchange the columns $k$ and $p$ of $W$, and record the exchange in $\Pi$
4. | apply the reflection that makes $W_{k + 1 : m, k}$ zero to the columns $k$ to $n$ of $W$
:::

```go file=examples/C3/qr/qr.go region=column-pivoting
for k := 0; k < n; k++ {
    best, bj := -1.0, k
    for j := k; j < n; j++ {
        s := 0.0
        for i := k; i < m; i++ {
            s += W.At(i, j) * W.At(i, j)
        }
        if s > best {
            best, bj = s, j
        }
    }
    if bj != k {
        for i := 0; i < m; i++ {
            a, b := W.At(i, k), W.At(i, bj)
            W.Set(i, k, b)
            W.Set(i, bj, a)
        }
        p[k], p[bj] = p[bj], p[k]
    }
    x := make([]float64, m-k)
    for i := k; i < m; i++ {
        x[i-k] = W.At(i, k)
    }
    v, beta, alpha := House(x)
    W.Set(k, k, alpha)
    for i := k + 1; i < m; i++ {
        W.Set(i, k, 0)
    }
    for j := k + 1; j < n; j++ {
        y := col(W, j)
        applyRefl(v, beta, k, y)
        for i := k; i < m; i++ {
            W.Set(i, j, y[i])
        }
    }
}
```

The program computes the column norms again at each step, which costs as much as the reflections. Libraries update them instead: the reflection of step $k$ leaves the norm of rows $k$ to $m$ of column $j$ unchanged, so the new norm of rows $k + 1$ to $m$ is $\sqrt{\lVert \cdot \rVert^{2} - r_{kj}^{2}}$. This difference can cancel, and libraries compute the norm afresh when it does. On ties the program keeps the first column.

The reflection at step $k$ does not change the norms of the columns in the rows $k$ to $m$. So the chosen column satisfies $\lvert r_{kk} \rvert^{2} \ge \sum_{i = k}^{j} r_{ij}^{2}$ for every $j > k$, and in particular
$$ \lvert r_{11} \rvert \ge \lvert r_{22} \rvert \ge \dots \ge \lvert r_{nn} \rvert . $$ {#eq:qrl-pivot-decreasing}
If $A$ has rank $k$, then at step $k + 1$ all remaining columns are zero in exact arithmetic, and $R = \begin{bmatrix} R_{11} & R_{12} \\ 0 & 0 \end{bmatrix}$ with $R_{11}$ of order $k$ and nonsingular. In floating point the zeros become numbers of order $u \lVert A \rVert$. The test `TestKahan` builds a $10 \times 6$ matrix of rank 3 as a product of Gaussian $10 \times 3$ and $3 \times 6$ matrices, and finds
$$ \lvert r_{ii} \rvert = 6.59 , \ 5.50 , \ 2.29 , \ 9.9 \cdot 10^{-16} , \ 6.9 \cdot 10^{-16} , \ 1.6 \cdot 10^{-16} . $$

## Kahan's example

A large gap on the diagonal of $R$ shows a gap in the singular values. The converse fails: the diagonal can decrease slowly while $\sigma_n$ is tiny.

::: definition def:qrl-kahan-matrix (The Kahan matrix)
Let $0 < \theta < \pi/2$, $s = \sin \theta$ and $c = \cos \theta$. The **Kahan matrix** of order $n$ is
$$ K_n(\theta) = \operatorname{diag}(1, s, \dots, s^{n - 1}) \begin{bmatrix} 1 & -c & -c & \cdots & -c \\ & 1 & -c & \cdots & -c \\ & & \ddots & \ddots & \vdots \\ & & & 1 & -c \\ & & & & 1 \end{bmatrix} . $$ {#eq:qrl-kahan}
:::

::: proposition prop:qrl-kahan (Column pivoting on the Kahan matrix)
Let $K = K_n(\theta)$ with $n \ge 2$.
1. Every column of $K$ has norm 1.
2. In exact arithmetic, if ties are broken in favor of the first column, column pivoting makes no exchange, and $\lvert r_{ii} \rvert = s^{i - 1}$. In particular $\lvert r_{nn} \rvert = s^{n - 1}$.
3. The least singular value satisfies $\sigma_n(K) \le s^{n - 1} / (c (1 + c)^{n - 2})$. So $\lvert r_{nn} \rvert / \sigma_n \ge c (1 + c)^{n - 2}$.
:::

::: proof
1. Column $j$ has the entries $-c s^{i - 1}$ for $i < j$ and $s^{j - 1}$ on the diagonal. Its squared norm is
$$ c^{2} \sum_{i = 1}^{j - 1} s^{2(i - 1)} + s^{2(j - 1)} = c^{2} \frac{1 - s^{2(j - 1)}}{1 - s^{2}} + s^{2(j - 1)} = 1 , $$
since $c^{2} = 1 - s^{2}$.

2. The first column is $e_1$, so all columns tie and the first is kept. The reflection for $e_1$ is $I - 2 e_1 e_1^{\mathsf T}$, which changes the sign of row 1 and nothing else. The rows and columns 2 to $n$ that remain form $s K_{n - 1}(\theta)$. By part 1 its columns all have norm $s$, so again all tie, and the argument repeats. At step $i$ the diagonal entry is $\pm s^{i - 1}$.

3. Write $K = D U$ with $D = \operatorname{diag}(1, s, \dots, s^{n - 1})$. Let $w$ be the last column of $U^{-1}$, so $U w = e_n$. Then $w_n = 1$, and row $i < n$ of $U w = e_n$ reads $w_i = c \sum_{k = i + 1}^{n} w_k$. With $S_i = \sum_{k = i}^{n} w_k$ this is $S_i = (1 + c) S_{i + 1}$, so $S_{i + 1} = (1 + c)^{n - i - 1}$ and $w_i = c (1 + c)^{n - i - 1}$. In particular $w_1 = c (1 + c)^{n - 2}$. The entry $(1, n)$ of $K^{-1} = U^{-1} D^{-1}$ is $w_1 s^{-(n - 1)}$, and the 2-norm of a matrix is at least the size of each entry. So $1/\sigma_n = \lVert K^{-1} \rVert_2 \ge c (1 + c)^{n - 2} s^{1 - n}$.
:::

In floating point the ties of part 2 are broken by rounding errors, and the program may exchange columns. Higham's collection of test matrices adds a tiny multiple of $(n, n - 1, \dots, 1)$ to the diagonal so that the natural order wins [@higham2002]. `Kahan(n, theta, pert)` adds $\mathrm{pert} \cdot 2^{-52} (n - i + 1)$ to entry $i$ of the diagonal. The test `TestKahan` takes $n = 50$, $\theta = 1.2$ and $\mathrm{pert} = 25$, checks that no exchange occurs, and finds
$$ \lvert r_{nn} \rvert = s^{49} = 3.18 \cdot 10^{-2} , \qquad \sigma_{n} = 1.56 \cdot 10^{-8} , \qquad \sigma_{n - 1} = 3.98 \cdot 10^{-2} . $$
The ratio $\lvert r_{nn} \rvert / \sigma_n = 2.0 \cdot 10^{6}$ is above the bound $c (1 + c)^{48} = 1.0 \cdot 10^{6}$ of part 3. The matrix is close to a matrix of rank 49, since $\sigma_{50}/\sigma_{49} \approx 4 \cdot 10^{-7}$, but the diagonal of $R$ gives no sign of it: the last two entries are $s^{48} = 3.4 \cdot 10^{-2}$ and $s^{49}$. @fig:qrl-kahan shows the two sequences.

::: figure fig:qrl-kahan {fig=c3-qrl-kahan width=0.95}
The Kahan matrix $K_{50}(1.2)$. Black dots: the diagonal entries $\lvert r_{ii} \rvert = s^{i - 1}$ of $R$ from column pivoting. Accent dots: the singular values $\sigma_i$. Both on a scale of powers of ten against $i$. The two sequences agree in size until the last index, where $\sigma_{50}$ drops to $1.6 \cdot 10^{-8}$ and $\lvert r_{50, 50} \rvert$ stays near $3 \cdot 10^{-2}$.
:::

## Rank-revealing QR

Write $A \Pi = Q R$ with the blocks
$$ R = \begin{bmatrix} R_{11} & R_{12} \\ 0 & R_{22} \end{bmatrix} , \qquad R_{11} \in \mathbb{R}^{k \times k} . $$ {#eq:qrl-rrqr-blocks}
The singular values of $R$ are those of $A$. For every $\Pi$, $\sigma_k(R_{11}) \le \sigma_k(A)$, because $R_{11}$ is a submatrix of $R$, and $\lVert R_{22} \rVert_2 \ge \sigma_{k + 1}(A)$, because $R$ minus the block $R_{22}$ has rank at most $k$. A good permutation makes these two inequalities nearly equalities. Following Chan [@chan1987], a **rank-revealing QR factorization** is a factorization with
$$ \sigma_k(R_{11}) \ge \frac{\sigma_k(A)}{p(k, n)} , \qquad \lVert R_{22} \rVert_2 \le p(k, n) \, \sigma_{k + 1}(A) , $$ {#eq:qrl-rrqr}
where $p(k, n)$ is bounded by a polynomial of low degree in $k$ and $n$. Then a gap between $\sigma_k$ and $\sigma_{k + 1}$ shows in $R$: $R_{11}$ is well conditioned, and $R_{22}$ is small.

Column pivoting gives a rank-revealing QR in most cases, but the Kahan matrix with $k = n - 1$ shows that it can miss by a factor that grows exponentially with $n$. Gu and Eisenstat proved that a good permutation always exists, and that it can be found at a modest extra cost [@gu1996]:

::: proposition prop:qrl-strong-rrqr (Strong rank-revealing QR)
Let $A \in \mathbb{R}^{m \times n}$ with $m \ge n$, let $1 \le k < n$ and $f > 1$. There is a permutation $\Pi$ such that the factor $R$ of $A \Pi$ satisfies @eq:qrl-rrqr with $p(k, n) = \sqrt{1 + f^{2} k (n - k)}$, and the entries of $R_{11}^{-1} R_{12}$ have absolute value at most $f$. The algorithm of Gu and Eisenstat starts from column pivoting and finds such a $\Pi$ at a cost close to that of QR with column pivoting.
:::

We do not prove it; see [@gu1996]. The proof chooses $\Pi$ so that a determinant cannot be increased by a factor $f$ by exchanging one column of $R_{11}$ with one of $R_{22}$.

## The minimum norm solution

When $A$ has rank $k < n$, the least squares problem has many solutions, and A1 singled out the one of least norm, $x^{+} = A^{+} b$ (@thm:pseudoinverse). Column pivoting with $R_{22}$ set to zero gives $A \Pi = Q \begin{bmatrix} R_{11} & R_{12} \\ 0 & 0 \end{bmatrix}$. One more factorization, an orthogonal $Z$ with $\begin{bmatrix} R_{11} & R_{12} \end{bmatrix} = \begin{bmatrix} T & 0 \end{bmatrix} Z^{\mathsf T}$ and $T$ nonsingular and triangular of order $k$, gives
$$ A = Q \begin{bmatrix} T & 0 \\ 0 & 0 \end{bmatrix} Z^{\mathsf T} \Pi^{\mathsf T} . $$ {#eq:qrl-complete-orthogonal}
The matrix $Z$ comes from a QR factorization of the $n \times k$ matrix $\begin{bmatrix} R_{11} & R_{12} \end{bmatrix}^{\mathsf T}$, and $T$ is the transpose of its triangular factor, so $T$ is lower triangular. With $y = Z^{\mathsf T} \Pi^{\mathsf T} x$ and $c = Q^{\mathsf T} b$, the residual is $\lVert T y_{1 : k} - c_{1 : k} \rVert_2^{2} + \lVert c_{k + 1 : m} \rVert_2^{2}$, whatever $y_{k + 1 : n}$ is. The map from $x$ to $y$ is orthogonal, so the least norm comes from $y_{k + 1 : n} = 0$:
$$ x^{+} = \Pi Z \begin{bmatrix} T^{-1} c_{1 : k} \\ 0 \end{bmatrix} . $$
This costs about as much as QR, much less than the SVD. Its result depends on the choice of $k$, and a wrong $k$ gives a wrong answer, so the method is as reliable as the rank decision behind it.

::: check chk:qrl-pivoting
1. Why does @eq:qrl-pivot-decreasing hold?
2. For the Kahan matrix with $n = 3$, compute $U^{-1}$ and check the entry $c (1 + c)$ in position $(1, 3)$.
3. Why is the minimum norm solution obtained with $y_{k + 1 : n} = 0$?
:::
