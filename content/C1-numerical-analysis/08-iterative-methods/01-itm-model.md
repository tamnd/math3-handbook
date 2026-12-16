---
title: The model problem
---

Take a string of length 1, fixed at both ends, under a load $f(x)$. Its displacement $u$ solves $-u'' = f$ on $(0, 1)$ with $u(0) = u(1) = 0$. Put $m$ points $x_j = jh$ inside the interval, with $h = 1/(m + 1)$, and replace $u''(x_j)$ by the second central difference of Chapter 6. The unknowns $u_j \approx u(x_j)$ then solve the $m$ equations
$$ \frac{-u_{j - 1} + 2 u_j - u_{j + 1}}{h^{2}} = f(x_j) , \qquad j = 1, \dots, m , \qquad u_0 = u_{m + 1} = 0 . $$ {#eq:itm-1d}
By @prop:qdr-central-error the equations are accurate to order $h^{2}$. In one dimension the Thomas algorithm of Chapter 7 solves them in $8m$ flops; in two and three dimensions the systems are much harder.

## The discrete Laplacian

On the unit square, the Poisson equation $-\Delta u = -u_{xx} - u_{yy} = f$ with $u = 0$ on the boundary describes a membrane under a load, or the steady temperature of a heated plate. Use the grid points $(jh, ih)$ with $1 \le i, j \le m$, and the central difference in each direction.

::: definition def:itm-discrete-laplacian (Discrete Laplacian)
Let $m \ge 1$ and $h = 1/(m + 1)$. The one-dimensional **discrete Laplacian** is the $m \times m$ matrix
$$ A_1 = \frac{1}{h^{2}} \begin{pmatrix} 2 & -1 & & \\ -1 & 2 & \ddots & \\ & \ddots & \ddots & -1 \\ & & -1 & 2 \end{pmatrix} . $$
The two-dimensional discrete Laplacian is the matrix $A_2$ of order $n = m^{2}$ that maps the grid values $u_{ij}$, $1 \le i, j \le m$, to
$$ (A_2 u)_{ij} = \frac{4 u_{ij} - u_{i - 1, j} - u_{i + 1, j} - u_{i, j - 1} - u_{i, j + 1}}{h^{2}} , $$ {#eq:itm-five-point}
where $u_{ij} = 0$ when $i$ or $j$ is 0 or $m + 1$. The system $A_2 u = f$, with $f_{ij} = f(jh, ih)$, is the [model problem]{.idx} of this chapter.
:::

The formula @eq:itm-five-point is the five-point [stencil]{.idx}: the weight 4 at the point and $-1$ at its four neighbours. If we number the unknowns row by row, with $u_{ij}$ in place $(i - 1) m + j$, then $A_2$ is block tridiagonal:
$$ A_2 = \frac{1}{h^{2}} \begin{pmatrix} T & -I & & \\ -I & T & \ddots & \\ & \ddots & \ddots & -I \\ & & -I & T \end{pmatrix} , \qquad T = \begin{pmatrix} 4 & -1 & & \\ -1 & 4 & \ddots & \\ & \ddots & \ddots & -1 \\ & & -1 & 4 \end{pmatrix} , $$
with $m$ blocks of order $m$. @fig:itm-laplacian shows the stencil and the pattern for $m = 4$. In the language of Chapter 7, $A_2$ is a band matrix with bandwidths $p = q = m$, and it has at most five nonzero entries in a row.

::: figure fig:itm-laplacian {fig=c1-itm-laplacian width=0.85}
(a) The five-point stencil of @eq:itm-five-point. (b) The nonzero pattern of $h^{2} A_2$ for $m = 4$, numbered row by row: the diagonal (accent) is 4, the other marked entries are $-1$, and the lines separate the $4 \times 4$ blocks.
:::

An iterative method does not need the matrix as an array. It needs a function that computes $y = A_2 x$. The Go method `Apply` of the type `Grid` reads the stencil directly from the grid:

```go file=examples/C1/iterative/iterative.go region=laplacian-2d
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        k := i*m + j
        v := 4 * x[k]
        if i > 0 {
            v -= x[k-m] // the neighbour below
        }
        if i < m-1 {
            v -= x[k+m] // the neighbour above
        }
        if j > 0 {
            v -= x[k-1] // the neighbour on the left
        }
        if j < m-1 {
            v -= x[k+1] // the neighbour on the right
        }
        y[k] = s * v
    }
}
```

Example: for $m = 1{,}000$ the model problem has $n = 10^{6}$ unknowns, and one product costs about $6n = 6 \cdot 10^{6}$ flops and no storage beyond the two vectors.

Non-example: the matrix $\frac{1}{h^{2}} \operatorname{tridiag}(-1, 2, -1)$ with $-1$ added in the two corners, which belongs to a periodic string, is not a discrete Laplacian in the sense of @def:itm-discrete-laplacian. It is singular: every row sums to 0, so the vector of ones is in its kernel.

## Eigenvalues and eigenvectors

The model problem is one of the few large matrices whose eigenvalues we know in closed form.

::: proposition prop:itm-laplacian-eigen (Eigenvalues of the discrete Laplacian)
Let $h = 1/(m + 1)$.

1. For $k = 1, \dots, m$ the vector $v_k$ with entries $(v_k)_j = \sin(jk\pi h)$ is an eigenvector of $A_1$ with the eigenvalue $\lambda_k = \frac{4}{h^{2}} \sin^{2} \frac{k\pi h}{2}$. These are all the eigenvalues, and $0 < \lambda_1 < \dots < \lambda_m$.
2. For $1 \le k, l \le m$ the grid function $v_{kl}$ with the values $\sin(jk\pi h) \sin(il\pi h)$ is an eigenvector of $A_2$ with the eigenvalue $\lambda_k + \lambda_l$. These are all the eigenvalues of $A_2$.
3. $A_1$ and $A_2$ are symmetric positive definite, and both have the condition number $\kappa_2 = \cot^{2} \frac{\pi h}{2}$, so $\kappa_2 \approx \frac{4}{\pi^{2} h^{2}}$ as $h \to 0$.
:::

::: proof
1. Put $\theta = k\pi h$. The identity $\sin((j - 1)\theta) + \sin((j + 1)\theta) = 2 \sin(j\theta) \cos\theta$ gives
$$ -\sin((j - 1)\theta) + 2 \sin(j\theta) - \sin((j + 1)\theta) = (2 - 2\cos\theta) \sin(j\theta) = 4 \sin^{2} \tfrac{\theta}{2} \, \sin(j\theta) . $$
For $j = 1$ the first term is $\sin 0 = 0$, and for $j = m$ the last term is $\sin((m + 1)k\pi h) = \sin(k\pi) = 0$. So the identity is row $j$ of $h^{2} A_1 v_k = 4 \sin^{2}(\theta/2) v_k$ for every $j$, including the first and the last row, where $A_1$ has only two entries. The vector $v_k$ is not zero, since $(v_k)_1 = \sin(k\pi h) > 0$. The angles $k\pi h/2$ lie in $(0, \pi/2)$, where $\sin^{2}$ is increasing, so the $m$ eigenvalues are distinct and positive, and they are all the eigenvalues of the $m \times m$ matrix $A_1$.

2. The five-point formula is the sum of the one-dimensional formula in $j$ (along a row of the grid) and in $i$ (along a column): $(A_2 u)_{ij} = h^{-2}(2u_{ij} - u_{i, j - 1} - u_{i, j + 1}) + h^{-2}(2u_{ij} - u_{i - 1, j} - u_{i + 1, j})$. For $u = v_{kl}$ the first part is $\lambda_k v_{kl}$ by item 1 applied in $j$ with $i$ fixed, and the second is $\lambda_l v_{kl}$. The $m^{2}$ vectors $v_{kl}$ are orthogonal, because the $v_k$ are eigenvectors of the symmetric matrix $A_1$ for distinct eigenvalues, and $v_{kl}$ is the product of $v_k$ in $j$ and $v_l$ in $i$. So they are a basis of $\mathbb{R}^{n}$, and there are no other eigenvalues.

3. Both matrices are symmetric with positive eigenvalues, so they are positive definite, and $\kappa_2$ is the largest eigenvalue over the smallest. For $A_1$ this is $\sin^{2}(m\pi h/2) / \sin^{2}(\pi h/2)$. Since $m\pi h/2 = \pi/2 - \pi h/2$, the numerator is $\cos^{2}(\pi h/2)$, and the quotient is $\cot^{2}(\pi h/2)$. For $A_2$ the quotient is $2\lambda_m / 2\lambda_1$, the same number. Finally $\cot x \approx 1/x$ for small $x$.
:::

@fig:itm-eigenvectors shows three eigenvectors for $m = 7$. The smooth vectors, with small $k$, have small eigenvalues. The vector with $k = m$ changes sign from each point to the next and has the largest eigenvalue. In the language of Chapter 5, the eigenvectors are the discrete sine waves, and the index $k$ is a frequency.

::: figure fig:itm-eigenvectors {fig=c1-itm-eigenvectors width=0.95}
The eigenvectors $v_1$, $v_2$ and $v_7$ of $A_1$ for $m = 7$, $h = 1/8$: the grid values (accent) lie on the curves $\sin(k\pi x)$, and the hollow points are the boundary values 0. Under each panel is $\lambda_k h^{2} = 4 \sin^{2}(k\pi/16)$. The smooth vector has the smallest eigenvalue, and the vector that zigzags from point to point has the largest.
:::

Example: for the opening grid, $m = 64$ and $h = 1/65$. The smallest eigenvalue of $A_2$ is $\frac{8}{h^{2}} \sin^{2} \frac{\pi h}{2} \approx 2\pi^{2} \approx 19.7$, the largest is about $8/h^{2} \approx 33{,}800$, and $\kappa_2 = \cot^{2}(\pi/130) \approx 1{,}712$. For $m = 1{,}000$, $\kappa_2 \approx 4 \cdot 10^{5}$. The condition number grows like $h^{-2}$: halving $h$ multiplies it by 4.

::: pitfall pit:itm-not-near-singular
The large condition number does not mean that $A_2$ is nearly singular. The smallest eigenvalue tends to $2\pi^{2}$, not to 0. The growth of $\kappa$ comes from the largest eigenvalue $8/h^{2}$, which belongs to the zigzag vectors that the differential equation does not care about. These eigenvalues do, however, set the speed of the simple iterations below.
:::

## Why not elimination?

Band Cholesky costs about $n p^{2}$ flops for the bandwidth $p$, and the factor fills the band (@prop:dls-band-lu, @fig:dls-laplacian-fill). In two dimensions $p = m = n^{1/2}$: the factor has $n^{3/2}$ entries and costs $n^{2}$ flops, which for $m = 1{,}000$ means 8 gigabytes and $10^{12}$ flops. In three dimensions the bandwidth is $m^{2} = n^{2/3}$, the factor has $n^{5/3}$ entries and costs $n^{7/3}$ flops. Better orders reduce the fill, but they do not remove it.

An iterative method stores a few vectors of length $n$ and does about $10n$ flops per step. The rest of this chapter is about the number of steps.

::: check chk:itm-model
1. How many unknowns and how many nonzero entries does $A_2$ have for $m = 100$?
2. For $m = 1$, what are $A_1$ and $A_2$, and what are their eigenvalues?
3. By about what factor does $\kappa_2(A_2)$ grow when $h$ is divided by 10?
:::
