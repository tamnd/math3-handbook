---
title: Powers, exponentials and stability
---

A1 solved $\mathbf{x}' = A\mathbf{x}$ and $\mathbf{u}_{k+1} = A\mathbf{u}_k$ for a diagonalizable $A$, and announced that a defective matrix produces terms like $t e^{\lambda t}$ (@rem:eig-jordan). The Jordan form gives these terms in general. If $A = S J S^{-1}$, then $A^m = S J^m S^{-1}$ and $e^{tA} = S e^{tJ} S^{-1}$, by the same argument as in @thm:exp-diagonal. A power or an exponential of a block diagonal matrix is the block diagonal matrix of the powers or exponentials of the blocks. So it is enough to know them for one block $J_k(\lambda) = \lambda I + N$, with $N = N_k$.

The matrices $\lambda I$ and $N$ commute, and $N^j$ has ones in the entries $(i, i + j)$ and zeros elsewhere, with $N^k = 0$. So the binomial theorem applies, and its sum stops after $k$ terms.

::: proposition prop:jor-power (Powers of a Jordan block)
For $m \geq 0$,
$$ J_k(\lambda)^m = \sum_{j=0}^{k-1} \binom{m}{j} \lambda^{m-j} N^j . $$
So the entry $(i, i + j)$ of $J_k(\lambda)^m$ is $\binom{m}{j} \lambda^{m-j}$, with $\binom{m}{j} = 0$ for $j > m$, and the entries below the diagonal are $0$.
:::

For example,
$$ J_3(\lambda)^m = \begin{bmatrix} \lambda^m & m \lambda^{m-1} & \binom{m}{2} \lambda^{m-2} \\ 0 & \lambda^m & m \lambda^{m-1} \\ 0 & 0 & \lambda^m \end{bmatrix}. $$

::: theorem thm:jor-exp-block (The exponential of a Jordan block)
For each real $t$,
$$ e^{t J_k(\lambda)} = e^{\lambda t} \sum_{j=0}^{k-1} \frac{t^j}{j!} N^j = e^{\lambda t} \begin{bmatrix} 1 & t & \frac{t^2}{2!} & \cdots & \frac{t^{k-1}}{(k-1)!} \\ & 1 & t & \ddots & \vdots \\ & & \ddots & \ddots & \frac{t^2}{2!} \\ & & & 1 & t \\ & & & & 1 \end{bmatrix}. $$
:::

::: proof
The matrices $t\lambda I$ and $tN$ commute, so $e^{t\lambda I + tN} = e^{t\lambda I} e^{tN}$ (@pit:dyn-exp-sum). The first factor is $e^{\lambda t} I$. In the series for $e^{tN}$ each term with $j \geq k$ is $0$, since $N^k = 0$. What remains is the finite sum.
:::

Each entry of $e^{tJ}$ on the $j$-th diagonal above the main one is $t^j e^{\lambda t} / j!$. So the program for $e^{tJ_k(\lambda)}$ computes these $k$ numbers, one from the last, and copies them along the diagonals.

::: algorithm alg:jor-exp-block (Exponential of a Jordan block)
1. set $c_0 = e^{\lambda t}$
2. for $j = 1, \dots, k - 1$, set $c_j = c_{j-1} \cdot t / j$
3. for each $i \leq j'$, set entry $(i, j')$ to $c_{j' - i}$, and set the other entries to $0$
:::

```go file=examples/A2/jordan/jordan.go region=expblock
c := make([]float64, n) // c[k] = t^k e^(λt) / k!
c[0] = math.Exp(lambda * t)
for k := 1; k < n; k++ {
    c[k] = c[k-1] * t / float64(k)
}
e := make([][]float64, n)
for i := range n {
    e[i] = make([]float64, n)
    for j := i; j < n; j++ {
        e[i][j] = c[j-i]
    }
}
```

The test in `examples/A2/jordan` compares the result with the partial sums of the series @eq:dyn-exp. @fig:jor-exp-entries draws the entries for $\lambda = -1$. Each one rises at first, since the factor $t^j$ grows, and then falls to $0$, since $e^{-t}$ wins.

::: figure fig:jor-exp-entries {fig=a2-jor-exp-entries width=0.8}
The entries $t^j e^{-t} / j!$ of $e^{t J_4(-1)}$, for $j = 0, 1, 2, 3$. The entry for $j$ has its maximum at $t = j$. All four tend to $0$.
:::

::: example ex:jor-degenerate-node (The degenerate node)
For $\mathbf{x}' = J_2(\lambda) \mathbf{x}$, that is $x_1' = \lambda x_1 + x_2$ and $x_2' = \lambda x_2$, the theorem gives
$$ \mathbf{x}(t) = e^{\lambda t} \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix} \mathbf{x}(0), \qquad x_1(t) = e^{\lambda t} (x_1(0) + t\, x_2(0)), \quad x_2(t) = e^{\lambda t} x_2(0). $$
For $\lambda < 0$, each solution tends to $\mathbf{0}$, and each solution off the $x_1$ axis comes in tangent to that axis, the one line of eigenvectors. This is the degenerate node of @fig:jor-degenerate-node. A diagonalizable matrix with a double eigenvalue $\lambda < 0$ has $e^{tA} = e^{\lambda t} I$, and its solutions go straight in.
:::

::: figure fig:jor-degenerate-node {fig=a2-jor-degenerate-node width=0.6}
Solutions of $\mathbf{x}' = J_2(-1)\mathbf{x}$. There is one line of eigenvectors, the $x_1$ axis. Each solution off it turns, and comes in to $\mathbf{0}$ tangent to the axis.
:::

The entries of $J^m$ and $e^{tJ}$ give the stability test for each matrix. A1 proved it for diagonalizable matrices only (@prop:stability).

::: corollary cor:jor-stability (Stability for each matrix)
Let $A$ be a real or complex $n \times n$ matrix.

1. The system $\mathbf{x}' = A\mathbf{x}$ is stable exactly when each eigenvalue of $A$ has a negative real part.
2. The iteration $\mathbf{u}_{k+1} = A\mathbf{u}_k$ is stable exactly when each eigenvalue of $A$ has $|\lambda| < 1$. In that case $A^m \to 0$.
:::

::: proof
Write $A = S J S^{-1}$ over $\mathbb{C}$ (@cor:jor-complex). Then $e^{tA} \to 0$ exactly when $e^{tJ} \to 0$, and $A^m \to 0$ exactly when $J^m \to 0$.

Part 1. Let each eigenvalue have $\operatorname{Re} \lambda < 0$. The entries of $e^{tJ}$ are $0$ or $t^j e^{\lambda t} / j!$, with $|t^j e^{\lambda t}| = t^j e^{t \operatorname{Re} \lambda} \to 0$ as $t \to \infty$. So $e^{tA} \to 0$, and each solution $e^{tA} \mathbf{x}_0$ tends to $\mathbf{0}$ (@thm:linear-ode). Conversely, let $A \mathbf{v} = \lambda \mathbf{v}$ with $\mathbf{v} \neq \mathbf{0}$ and $\operatorname{Re} \lambda \geq 0$. Then $e^{\lambda t} \mathbf{v}$ is a solution with $|e^{\lambda t}| \geq 1$, so it does not tend to $\mathbf{0}$. If $A$ is real and $\mathbf{v}$ is not, the real and imaginary parts of $e^{\lambda t} \mathbf{v}$ are real solutions, and they do not both tend to $\mathbf{0}$.

Part 2. Let each $|\lambda| < 1$. An entry of $J^m$ is $0$ or $\binom{m}{j} \lambda^{m-j}$ with $j < n$, and $\binom{m}{j} |\lambda|^{m-j} \leq m^j |\lambda|^{m-j} \to 0$, since a geometric sequence with ratio less than $1$ beats each power of $m$. So $A^m \to 0$. Conversely, if $A\mathbf{v} = \lambda \mathbf{v}$ with $|\lambda| \geq 1$, then $\mathbf{u}_m = \lambda^m \mathbf{v}$ does not tend to $\mathbf{0}$.
:::

The Jordan form changes the speed, not the limit. The solutions decay like $t^{k-1} e^{t \operatorname{Re} \lambda}$, where $k$ is the size of the largest block, and a large block can make a solution grow for a long time before it decays (@fig:jor-exp-entries). For an eigenvalue with $\operatorname{Re} \lambda = 0$, a block of size $1$ gives bounded solutions, and a block of size $2$ or more gives solutions that grow like $t^{k-1}$.

::: proposition prop:jor-det-exp (Determinant of an exponential)
For each complex $n \times n$ matrix $A$, $\det e^A = e^{\operatorname{tr} A}$. In particular $e^A$ is invertible.
:::

::: proof
Write $A = S J S^{-1}$. Then $e^A = S e^J S^{-1}$, so $\det e^A = \det e^J$. By @thm:jor-exp-block with $t = 1$, $e^J$ is upper triangular with the diagonal entries $e^{\lambda_1}, \dots, e^{\lambda_n}$, where the $\lambda_i$ are the eigenvalues of $A$ with their multiplicities. So $\det e^J = e^{\lambda_1 + \dots + \lambda_n} = e^{\operatorname{tr} J} = e^{\operatorname{tr} A}$, since similar matrices have the same trace.
:::

## The real Jordan form

A real matrix with a non-real eigenvalue has no real Jordan form in the sense of @def:jor-form, since its form has non-real entries. A1 solved this for $2 \times 2$ matrices with the rotation-scaling block $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ (@prop:eig-real-form). The same idea works for each block.

::: definition def:jor-real-form (Real Jordan block, real Jordan form)
Let $a, b$ be real with $b \neq 0$, let $C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, and let $k \geq 1$. The **real Jordan block** $C_k(a, b)$ is the $2k \times 2k$ matrix with $k$ copies of $C$ on its block diagonal, $I_2$ in each block position $(i, i+1)$, and $0$ elsewhere. A **real Jordan form** is a block diagonal matrix whose blocks are Jordan blocks $J_k(\lambda)$ with $\lambda$ real and real Jordan blocks $C_k(a, b)$.
:::

::: theorem thm:jor-real (The real Jordan form)
Each real square matrix $A$ is similar, by a real invertible matrix, to a real Jordan form. Each pair of blocks $J_k(a - bi)$ and $J_k(a + bi)$ in the complex Jordan form of $A$ becomes one block $C_k(a, b)$.
:::

::: proof
Since $A$ is real, conjugation sends a chain $\mathbf{v}_1, \dots, \mathbf{v}_k$ of $A - \lambda I$ to a chain $\bar{\mathbf{v}}_1, \dots, \bar{\mathbf{v}}_k$ of $A - \bar\lambda I$, and it sends $G_\lambda$ onto $G_{\bar\lambda}$. So we can take a Jordan basis in which the chains for $\bar \lambda$ are the conjugates of the chains for $\lambda$, and the chains for real eigenvalues are real. For a pair with $\lambda = a - bi$, write $\mathbf{v}_j = \mathbf{x}_j + i \mathbf{y}_j$. The equation $A \mathbf{v}_j = \lambda \mathbf{v}_j + \mathbf{v}_{j-1}$ splits into real and imaginary parts:
$$ A \mathbf{x}_j = a \mathbf{x}_j + b \mathbf{y}_j + \mathbf{x}_{j-1}, \qquad A \mathbf{y}_j = -b \mathbf{x}_j + a \mathbf{y}_j + \mathbf{y}_{j-1}. $$
So in the vectors $\mathbf{x}_1, \mathbf{y}_1, \dots, \mathbf{x}_k, \mathbf{y}_k$ the matrix of $A$ is $C_k(a, b)$. These $2k$ vectors span the same complex space as the two chains, since $\mathbf{x}_j = (\mathbf{v}_j + \bar{\mathbf{v}}_j)/2$ and $\mathbf{y}_j = (\mathbf{v}_j - \bar{\mathbf{v}}_j)/(2i)$. So the new list is still a basis of $\mathbb{C}^n$, and its vectors are real. A real list that is independent over $\mathbb{C}$ is independent over $\mathbb{R}$, so it is a basis of $\mathbb{R}^n$.
:::

For a block $C_k(a, b)$ the solutions of $\mathbf{x}' = A\mathbf{x}$ combine the spiral of @prop:dyn-rotation with the factors $t^j$. @fig:jor-real-blocks shows the case $k = 2$.

::: figure fig:jor-real-blocks {fig=a2-jor-real-blocks panels=2 width=1.0}
Left: the pattern of the real Jordan block $C_2(a, b)$, with two rotation-scaling blocks $C$ on the diagonal and $I_2$ above them. Right: the first two coordinates of the solution of $\mathbf{x}' = C_2(-0.3, 2)\,\mathbf{x}$ with $\mathbf{x}(0) = e_3$. The factor $t e^{-0.3 t}$ makes the spiral grow at first, and then shrink to $\mathbf{0}$.
:::

::: check chk:jor-functions
Compute $J_2(\lambda)^{10}$ and $e^{t J_2(0)}$. Is $\mathbf{x}' = J_2(0) \mathbf{x}$ stable? Are its solutions bounded?
:::
