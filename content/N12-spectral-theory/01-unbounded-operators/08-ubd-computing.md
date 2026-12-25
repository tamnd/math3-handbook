---
title: Computing with truncations
---

A computer sees an operator through a matrix. For the derivative on $[0, 1]$ the natural matrix is a difference quotient on a grid, and its eigenvalues are easy to find. This section shows what they say about the spectra of @prop:ubd-spectrum-examples, and where they mislead.

## The difference matrices

Let $N \ge 1$, let $x_j = j / N$, and let a vector $u = (u_1, \dots, u_N)$ hold values at $x_1, \dots, x_N$. For $\alpha \in \mathbb{C}$ let $D_\alpha$ be the $N \times N$ matrix with
$$ (D_\alpha u)_j = N (u_j - u_{j-1}) , \qquad j = 1, \dots, N , \qquad u_0 = \alpha u_N . $$ {#eq:ubd-difference}
This is the derivative with the condition $u(0) = \alpha u(1)$. For $\alpha = 0$ it is the operator $A_0$, and for $\alpha = 1$ it is $A_{per}$. The matrix $D_0$ has $N$ on the diagonal and $-N$ below it, and $D_\alpha$ has the extra entry $-N \alpha$ in the corner $(1, N)$.

::: proposition prop:ubd-difference-eigenvalues (Eigenvalues of the difference matrices)
1. $D_0$ has the single eigenvalue $N$, with the single eigenvector $e_N$ up to multiples. $D_0 - N$ is nilpotent: $(D_0 - N)^N = 0 \ne (D_0 - N)^{N-1}$.
2. For $\alpha \ne 0$, let $r$ be an $N$-th root of $\alpha$ and $\omega = e^{2 \pi i / N}$. The eigenvalues of $D_\alpha$ are
$$ \lambda_k = N (1 - r \omega^k) , \qquad k = 0, \dots, N - 1 , $$ {#eq:ubd-difference-eigenvalues}
with the eigenvectors $v_j = (r \omega^k)^{-j}$.
:::

::: proof
1. $D_0 - N = -N S$, where $S$ is the shift $S e_j = e_{j+1}$, $S e_N = 0$. So $(D_0 - N)^m = (-N)^m S^m$, which is $0$ for $m = N$ and not for $m = N - 1$. The kernel of $S$ is spanned by $e_N$.
2. Let $q = r \omega^k$, so $q^N = \alpha$, and $v_j = q^{-j}$ for $j = 0, \dots, N$. Then $v_0 = 1 = \alpha q^{-N} = \alpha v_N$, so $v$ satisfies the boundary condition, and $N (v_j - v_{j-1}) = N (1 - q) v_j$. The $N$ numbers $q$ are different, so these are $N$ eigenvalues of the $N \times N$ matrix.
:::

The two parts look alike for small $\alpha$, and they are not. For $D_1$, @eq:ubd-difference-eigenvalues gives $\lambda_k = N (1 - e^{2 \pi i k / N})$, the points of the circle of radius $N$ about $N$, and a Taylor expansion gives
$$ \lambda_k = -2 \pi i k + \frac{2 \pi^2 k^2}{N} + O\Big( \frac{k^3}{N^2} \Big) . $$ {#eq:ubd-periodic-error}
So for fixed $k$ the eigenvalues approach $-2 \pi i k$, and with $N - k$ in place of $k$ also $2 \pi i k$: the spectrum $2 \pi i \mathbb{Z}$ of $A_{per}$. For $D_0$ the only eigenvalue is $N$, which runs off to infinity, consistent with the empty spectrum of $A_0$.

::: algorithm alg:ubd-difference-spectrum (Eigenvalues of the difference matrix)
1. input: the size $N$ and the number $\alpha$
2. set $r = \alpha^{1/N}$, the principal root, with $r = 0$ for $\alpha = 0$
3. for $k = 0, \dots, N - 1$: set $\omega_k = e^{2 \pi i k / N}$ and $\lambda_k = N (1 - r \omega_k)$
4. return $\lambda_0, \dots, \lambda_{N-1}$
:::

```go file=examples/N12/unbounded/unbounded.go region=spectrum
r := cmplx.Pow(alpha, complex(1/float64(n), 0))
for k := 0; k < n; k++ {
    w := cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n))
    eig[k] = complex(float64(n), 0) * (1 - r*w)
}
```

The tests check these formulas against the matrices, and @eq:ubd-periodic-error to $1\%$ for $N = 64, 512$ and $k \le 3$. @fig:ubd-truncation shows both spectra for $N = 8, 16, 32$.

::: figure fig:ubd-truncation {fig=n12-ubd-truncation width=0.9}
The eigenvalues of $D_1$ (dots) and of $D_0$ (squares) for $N = 8, 16, 32$. Those of $D_1$ lie on the circle of radius $N$ about $N$ and near $0$ approach the points $2 \pi i k$ (crosses). The eigenvalue $N$ of $D_0$ sits at the center, which is also a point of the circle for $N / 2$.
:::

## The resolvent of the matrix

The eigenvalue $N$ of $D_0$ says nothing about $A_0$. The resolvent does. The inverse of $D_0$ is $\frac1N$ times the lower triangular matrix of ones, a Riemann sum for the Volterra operator, so $(z - D_0)^{-1}$ should approximate the resolvent @eq:ubd-volterra-resolvent of $A_0$ for $z$ away from $N$. Its norm is the largest singular value, the square root of the largest eigenvalue of $R^* R$, which the power method finds. Each step solves two triangular systems, forward for $R = (z - D_0)^{-1}$ and backward for $R^*$, and costs $O(N)$.

::: algorithm alg:ubd-resolvent-norm (Norm of the discrete resolvent)
1. input: the size $N$, a point $z \ne N$ and the number $m$ of steps
2. set $x = (1, \dots, 1)/\sqrt N$
3. repeat $m$ times: solve $(z - D_0) y = x$ forward; solve $(z - D_0)^* w = y$ backward; set $s = \lVert y \rVert$ and $x = w / \lVert w \rVert$
4. return $s$, the estimate of $\lVert (z - D_0)^{-1} \rVert$
:::

```go file=examples/N12/unbounded/unbounded.go region=resolvent
for it := 0; it < iters; it++ {
    y := solve(z, x)        // y = R x
    w := solveAdjoint(z, y) // w = R^* R x
    s = norm(y)             // |R x| for the unit vector x
    nw := complex(norm(w), 0)
    for j := range x {
        x[j] = w[j] / nw
    }
}
```

At $z = 0$ the norm is $1 / (2 N \sin \frac{\pi}{4N + 2})$, and the algorithm returns it to $10^{-9}$. It tends to $2/\pi$, the norm of the Volterra operator, and is $0.636931$ for $N = 1024$. For $N = 4096$ the output matches the norm of the continuous resolvent of @fig:ubd-resolvent to $0.5\%$ for $\operatorname{Re} z$ from $-1$ to $3$, on and off the real line.

::: pitfall
Eigenvalues of non-normal matrices are unstable. Change the corner entry of $D_0$ from $0$ to $-N \alpha$ with $\alpha = 10^{-16}$, below the rounding error of a double. By @eq:ubd-difference-eigenvalues the eigenvalue $N$ splits into $N$ eigenvalues at the distance $N |\alpha|^{1/N}$ from $N$, about $10.1$ for $N = 32$, so a numerical eigenvalue routine may return such points for $D_0$. A change $E$ of the matrix changes $R(z)$ by at most about $\lVert R(z) \rVert^2 \lVert E \rVert$, which is tiny where $\lVert R(z) \rVert$ is moderate. Trust the resolvent, not the eigenvalues.
:::

::: check chk:ubd-computing
1. Why must every $N \times N$ matrix have an eigenvalue, while $A_0$ has none?
2. Compute $\lambda_k$ of @eq:ubd-difference-eigenvalues for $N = 4$ and $\alpha = 1$.
3. Where are the eigenvalues of $D_\alpha$ for $\alpha = e$, and what do they approach as $N \to \infty$?
:::
