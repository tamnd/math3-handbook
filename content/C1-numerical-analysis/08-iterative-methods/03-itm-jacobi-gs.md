---
title: Jacobi and Gauss-Seidel
---

Look at one equation of the model problem, at the grid point $(i, j)$:
$$ 4 u_{ij} - u_{i - 1, j} - u_{i + 1, j} - u_{i, j - 1} - u_{i, j + 1} = h^{2} f_{ij} . $$
The simplest method solves each equation for its own unknown, with the current guesses in place of the neighbours. The second method uses each new value as soon as it is known.

## The Jacobi iteration

Write $A = D - L - U$, where $D$ is the diagonal of $A$, $-L$ is the part below the diagonal and $-U$ the part above it. For the model problem, $D = (4/h^{2}) I$, and $L$ and $U$ hold the entries $1/h^{2}$ that link a point to its neighbours before and after it in the row by row order.

::: definition def:itm-jacobi (Jacobi iteration)
Let $A$ have a nonzero diagonal. The **Jacobi iteration** is the iteration of the splitting $M = D$, $N = L + U$:
$$ x_{k + 1} = D^{-1} \bigl( (L + U) x_k + b \bigr) , \qquad (x_{k + 1})_i = \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j \ne i} a_{ij} (x_k)_j \Bigr) . $$ {#eq:itm-jacobi}
Its iteration matrix is $G_J = D^{-1}(L + U) = I - D^{-1} A$.
:::

::: lean def:itm-jacobi
:::

Each new entry uses only the old vector, so all entries can be computed at once. For the model problem, the new value is the mean of the four old neighbours plus $h^{2} f_{ij}/4$:

```go file=examples/C1/iterative/iterative.go region=jacobi
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        k := i*m + j
        s := h2 * b[k]
        if i > 0 {
            s += old[k-m]
        }
        if i < m-1 {
            s += old[k+m]
        }
        if j > 0 {
            s += old[k-1]
        }
        if j < m-1 {
            s += old[k+1]
        }
        x[k] = s / 4 // all four neighbours from the previous step
    }
}
```

Example: for
$$ A = \begin{pmatrix} 4 & -1 & 0 \\ -1 & 4 & -1 \\ 0 & -1 & 4 \end{pmatrix} , \qquad b = \begin{pmatrix} 3 \\ 2 \\ 3 \end{pmatrix} , \qquad x_0 = 0 , $$
the solution is $(1, 1, 1)$. Jacobi gives $x_1 = (0.75, 0.5, 0.75)$, then $x_2 = (0.875, 0.875, 0.875)$, then $x_3 = (0.96875, 0.9375, 0.96875)$. The error falls by about the factor $\rho(G_J) = \sqrt{2}/4 \approx 0.35$ per step.

Non-example: the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ is invertible, but the Jacobi iteration is not defined for it, because $D = 0$ is not invertible. Exchange the two rows first.

When does Jacobi converge? One easy case is the [diagonally dominant]{.idx} matrices of Chapter 7 (@def:dls-diagonally-dominant).

::: theorem thm:itm-jacobi-dominant (Jacobi converges for diagonally dominant matrices)
If $A$ is strictly diagonally dominant by rows, then $\lVert G_J \rVert_\infty < 1$, and the Jacobi iteration converges for every start, with $\lVert e_k \rVert_\infty \le \lVert G_J \rVert_\infty^{k} \lVert e_0 \rVert_\infty$.
:::

::: proof
The entries of $G_J = I - D^{-1} A$ are $0$ on the diagonal and $-a_{ij}/a_{ii}$ off it. The $\infty$-norm is the largest row sum of the absolute values (@prop:man-norm-formulas):
$$ \lVert G_J \rVert_\infty = \max_i \sum_{j \ne i} \frac{\lvert a_{ij} \rvert}{\lvert a_{ii} \rvert} < 1 , $$
by strict dominance. Then $\lVert e_k \rVert_\infty = \lVert G_J^{k} e_0 \rVert_\infty \le \lVert G_J \rVert_\infty^{k} \lVert e_0 \rVert_\infty$.
:::

::: lean thm:itm-jacobi-dominant
:::

::: pitfall pit:itm-weak-dominance
The model problem is not strictly diagonally dominant. At a point with four inner neighbours, $\lvert a_{ii} \rvert = 4/h^{2}$ is equal to the sum of the other entries, and the theorem gives only $\lVert G_J \rVert_\infty = 1$. Jacobi does converge on the model problem, but we need the eigenvalues to see it. Positive definite matrices are no help in general either: Jacobi can diverge on a symmetric positive definite matrix (@exr:itm-jacobi-spd-diverges).
:::

## The Gauss-Seidel iteration

The Jacobi sweep throws away information. When it reaches the unknown $x_i$, it has already computed new values of $x_1, \dots, x_{i - 1}$, but it uses the old ones.

::: definition def:itm-gauss-seidel (Gauss-Seidel iteration)
Let $A$ have a nonzero diagonal. The **Gauss-Seidel iteration** is the iteration of the splitting $M = D - L$, $N = U$:
$$ (x_{k + 1})_i = \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j < i} a_{ij} (x_{k + 1})_j - \sum_{j > i} a_{ij} (x_k)_j \Bigr) , \qquad i = 1, \dots, n . $$ {#eq:itm-gauss-seidel}
Its iteration matrix is $G_{GS} = (D - L)^{-1} U$.
:::

::: lean def:itm-gauss-seidel
:::

In matrix form, $(D - L) x_{k + 1} = U x_k + b$, a lower triangular system. In practice we overwrite $x$ in place and need only one vector. The result depends on the order of the unknowns. The Go code of the next section with $\omega = 1$ is Gauss-Seidel in the row by row order.

Example: on the $3 \times 3$ system above, Gauss-Seidel gives $x_1 = (0.75, 0.6875, 0.921875)$ and $x_2 = (0.921875, 0.9609375, 0.990234375)$. The error after two steps is about $0.08$, against $0.125$ for Jacobi.

Non-example: Gauss-Seidel is not a symmetric method. For symmetric $A$ its $M = D - L$ is not symmetric, and a sweep in the reverse order gives a different result. A forward sweep followed by a backward sweep is the [symmetric Gauss-Seidel]{.idx} method.

::: proposition prop:itm-gauss-seidel-spd (Gauss-Seidel converges for positive definite matrices) {lean="none: the proof needs the energy norm of a positive definite matrix and the spectral radius of a matrix, and it is long"}
If $A$ is real symmetric positive definite, then $\rho(G_{GS}) < 1$, and the Gauss-Seidel iteration converges for every start.
:::

::: proof
Since $A$ is symmetric, $U = L^{\mathsf T}$. The diagonal entries $a_{ii} = e_i^{\mathsf T} A e_i$ are positive. Let $\lambda$ be an eigenvalue of $G_{GS} = (D - L)^{-1} L^{\mathsf T}$ with a complex eigenvector $v \ne 0$. Then $L^{\mathsf T} v = \lambda (D - L) v$. Multiply by $v^{*}$ from the left and put
$$ \delta = v^{*} D v > 0 , \qquad \alpha = v^{*} L v = a + \mathrm{i} c . $$
Since $L$ is real, $v^{*} L^{\mathsf T} v = \overline{v^{*} L v} = \bar{\alpha}$, and so $\bar{\alpha} = \lambda (\delta - \alpha)$. Also
$$ v^{*} A v = v^{*} (D - L - L^{\mathsf T}) v = \delta - \alpha - \bar{\alpha} = \delta - 2a > 0 , $$
because $A$ is positive definite. In particular $\delta - a > a$, and $\delta - \alpha \ne 0$, since $\delta - \alpha = 0$ would mean $a = \delta$ and $\delta - 2a = -\delta < 0$. So $\lambda = \bar{\alpha} / (\delta - \alpha)$, and
$$ \lvert \lambda \rvert^{2} = \frac{a^{2} + c^{2}}{(\delta - a)^{2} + c^{2}} . $$
The numerator is less than the denominator if and only if $a^{2} < (\delta - a)^{2}$, that is, $\delta(\delta - 2a) > 0$. Both factors are positive, so $\lvert \lambda \rvert < 1$.
:::

## Rates on the model problem

For the model problem we can find both spectral radii exactly, from a property of the row by row order. Give the point $(i, j)$ the [level]{.idx} $s = i + j$. A neighbour that comes before $(i, j)$ in the order, $(i - 1, j)$ or $(i, j - 1)$, has level $s - 1$, and a neighbour that comes after it has level $s + 1$. So $L$ links each level to the one below, and $U$ links it to the one above.

::: proposition prop:itm-model-rates (Jacobi and Gauss-Seidel on the model problem) {lean="none: the proof needs all the eigenvalues of the model problem, and this library has only some of them"}
For the model problem with $h = 1/(m + 1)$, in the row by row order,
$$ \rho(G_J) = \cos \pi h , \qquad \rho(G_{GS}) = \cos^{2} \pi h . $$
More precisely, every nonzero eigenvalue of $G_{GS}$ is the square of an eigenvalue of $G_J$.
:::

::: proof
Jacobi: $G_J = I - \frac{h^{2}}{4} A_2$ has the eigenvectors $v_{kl}$ of @prop:itm-laplacian-eigen and the eigenvalues
$$ 1 - \sin^{2} \frac{k\pi h}{2} - \sin^{2} \frac{l\pi h}{2} = \frac{\cos k\pi h + \cos l\pi h}{2} , $$
by $2 \sin^{2} t = 1 - \cos 2t$. The largest absolute value is at $k = l = 1$ and at $k = l = m$, where it is $\cos \pi h$, since $\cos m\pi h = -\cos \pi h$.

Gauss-Seidel: put $B_L = D^{-1} L$ and $B_U = D^{-1} U$, so that $G_J = B_L + B_U$. For a number $t \ne 0$ let $S_t$ be the diagonal matrix with the entry $t^{s}$ at a point of level $s$. Entry $(p, q)$ of $S_t^{-1} B_L S_t$ is $t^{-s_p} (B_L)_{pq} t^{s_q}$. It is not zero only if $s_q = s_p - 1$, and then it equals $t^{-1} (B_L)_{pq}$. In the same way $S_t^{-1} B_U S_t = t B_U$, so
$$ S_t^{-1} (B_L + B_U) S_t = t^{-1} B_L + t B_U . $$
Thus $t^{-1} B_L + t B_U$ has the same eigenvalues as $G_J$ for every $t \ne 0$.

Now let $\lambda \ne 0$ and choose $t$ with $t^{2} = \lambda$. Since $\lambda I - G_{GS} = (D - L)^{-1} \bigl( \lambda (D - L) - U \bigr)$, the number $\lambda$ is an eigenvalue of $G_{GS}$ exactly when $\lambda I - \lambda B_L - B_U$ is singular. The formula above with $t^{-1}$ in place of $t$ shows that
$$ \lambda B_L + B_U = t \, (t B_L + t^{-1} B_U) = t \, S_{1/t}^{-1} G_J S_{1/t} , $$
so $\lambda I - \lambda B_L - B_U$ is similar to $t (t I - G_J)$. Hence $\lambda \ne 0$ is an eigenvalue of $G_{GS}$ exactly when $t$ is an eigenvalue of $G_J$. With $t = -1$ the formula shows that $-G_J$ is similar to $G_J$, so the eigenvalues of $G_J$ come in pairs $\pm \mu$, and the choice of the square root does not matter. So the nonzero eigenvalues of $G_{GS}$ are the numbers $\mu^{2}$, and the largest is $\cos^{2} \pi h$.
:::

Matrices with the level property are called [consistently ordered]{.idx}. The red-black order, which numbers all points with even $i + j$ first, is also consistently ordered, and the result holds for it too.

For small $h$, $\cos \pi h \approx 1 - \frac{\pi^{2} h^{2}}{2}$ and $\cos^{2} \pi h \approx 1 - \pi^{2} h^{2}$. One Gauss-Seidel step is worth two Jacobi steps. By @eq:itm-steps, eight digits take about $3.7/h^{2}$ Jacobi steps. For $m = 16$, $h = 1/17$, the formula gives 1,073 steps, and the Go code takes 1,064 Jacobi steps and 533 Gauss-Seidel steps to reduce the residual by $10^{8}$.

Why are the methods slow? @fig:itm-smoothing shows Jacobi on the one-dimensional problem, where $G_J = I - \frac{h^{2}}{2} A_1$ multiplies the mode $\sin k\pi x$ by $\cos k\pi h$. The fast wiggles die in a few steps. The smooth part of the error, with $k = 1$, has the factor $\cos \pi h \approx 1 - \pi^{2} h^{2}/2$, and it hardly moves.

::: figure fig:itm-smoothing {fig=c1-itm-smoothing width=0.95}
The Jacobi iteration on the one-dimensional model problem with $m = 63$ and $b = 0$, so that $x_k$ is the error. The start is $\sin \pi x + 0.5 \sin 10\pi x + 0.4 \sin 25\pi x$; the grey curve is $\sin \pi x$. After 5 steps the mode $k = 25$ has the factor $\cos^{5}(25\pi/64) < 0.01$, and after 50 steps the mode $k = 10$ is gone too, but the smooth mode keeps $\cos^{50}(\pi/64) > 0.94$ of its size.
:::

A method that removes the rough part of the error quickly is called a [smoother]{.idx}. [Multigrid]{.idx} methods correct the remaining smooth error on a coarser grid, where it looks rough.

::: pitfall pit:itm-jacobi-high-modes
Jacobi does not damp all rough modes. In @fig:itm-smoothing the modes with $k$ near $m$ have the factor $\cos k\pi h \approx -1$, and they change sign at each step but keep their size. For use as a smoother one takes the [damped Jacobi]{.idx} method $x_{k + 1} = x_k + \frac{2}{3} D^{-1}(b - A x_k)$, whose factors $1 - \frac{2}{3}(1 - \cos k\pi h)$ lie in $[-\frac{1}{3}, \frac{1}{3}]$ for all $k > m/2$.
:::

::: check chk:itm-jacobi-gs
1. Do one Jacobi step and one Gauss-Seidel step for $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} x = \begin{pmatrix} 3 \\ 3 \end{pmatrix}$ from $x_0 = 0$.
2. Why can the Jacobi sweep run in parallel while the Gauss-Seidel sweep in the row by row order cannot?
3. About how many Gauss-Seidel steps does the model problem with $h = 1/101$ need for eight digits?
:::
