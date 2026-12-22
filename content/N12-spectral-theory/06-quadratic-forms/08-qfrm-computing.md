---
title: Computing with forms
---

The number $9.6397238440$ of @sec:qfrm-opening is a value of the form, $\lambda_1 = \inf \{ q_U(u) : u \in Q_U, \ \lVert u \rVert = 1 \}$ by part 1 of @thm:qfrm-representation. To compute it we need no description of $D(-\Delta_U)$. We take the infimum over a space of simple functions inside $Q_U$ instead, and the answer is an upper bound.

## Linear elements

Let $U = (-1, 1)^2 \setminus [0, 1] \times [-1, 0]$ be the L-shape, and let $\ell = 1/m$ for an integer $m \ge 1$. The lines $x = j \ell$ and $y = k \ell$ cut $U$ into squares of side $\ell$, and the diagonal from the lower left to the upper right corner cuts each square into two triangles. Let $V_\ell$ be the set of continuous functions on $\mathbb{R}^2$ that are linear on each triangle and $0$ outside $U$. A function in $V_\ell$ is fixed by its values at the mesh points inside $U$, and the hat function $\varphi_p$, with the value $1$ at the mesh point $p$ and $0$ at the others, gives a basis.

Each $u \in V_\ell$ lies in $Q_U$. On a triangle $T$ the function $u$ has a constant gradient $g_T$. For $\psi \in C_c^\infty(\mathbb{R}^2)$ the divergence theorem on each triangle gives
$$ \int u \, \partial_i \psi = \sum_T \Big( \int_{\partial T} u \psi \nu_i \, dS - \int_T g_{T,i} \psi \Big) . $$
An inner edge belongs to two triangles with opposite normals, and $u$ is continuous, so its two terms cancel. On an edge in $\partial U$ the function $u$ is $0$. So the weak gradient of $u$ is the function equal to $g_T$ on $T$, and $u \in H^1(\mathbb{R}^2)$. It is real, continuous, has bounded support and is $0$ outside $U$, so $u \in Q_U$ by part 2 of @lem:qfrm-lattice.

The form and the inner product on $V_\ell$ are two matrices. For $u = \sum_p x_p \varphi_p$,
$$ q_U(u) = x^T K x , \quad \lVert u \rVert^2 = x^T M x , \qquad K_{pq} = \int \nabla \varphi_p \cdot \nabla \varphi_q , \quad M_{pq} = \int \varphi_p \varphi_q . $$
On a triangle with the corners $(0, 0)$, $(\ell, 0)$ and $(\ell, \ell)$ the three hat functions are $1 - x/\ell$, $(x - y)/\ell$ and $y/\ell$, with the gradients $(-1, 0)/\ell$, $(1, -1)/\ell$ and $(0, 1)/\ell$. The area is $\ell^2/2$, so the first and the third hat functions do not interact, and each other pair gives $-\frac12$. Six triangles meet at a mesh point, and the sum is the five-point stencil:
$$ (K x)_p = 4 x_p - x_E - x_W - x_N - x_S , \qquad (M x)_p = \frac{\ell^2}{2} x_p + \frac{\ell^2}{12} (x_E + x_W + x_N + x_S + x_{NE} + x_{SW}) , $$
where $E$, $W$, $N$ and $S$ are the four neighbours of $p$, $NE$ and $SW$ are the neighbours along the diagonals, and $x = 0$ at the mesh points on $\partial U$. The mass matrix follows from $\int_T \varphi_p \varphi_q = \frac{|T|}{12} (1 + \delta_{pq})$.

## Upper bounds that decrease

Let $\lambda_\ell$ be the smallest eigenvalue of $K x = \lambda M x$. It is the minimum of $x^T K x / x^T M x$, and so
$$ \lambda_\ell = \min_{u \in V_\ell, \, u \ne 0} \frac{q_U(u)}{\lVert u \rVert^2} \ge \lambda_1 , $$
since $V_\ell \subset Q_U$. Halving $\ell$ cuts each triangle into four triangles of the finer mesh, so $V_\ell \subset V_{\ell/2}$ and $\lambda_{\ell/2} \le \lambda_\ell$. The upper bounds decrease. They converge to $\lambda_1$: for $\psi \in C_c^\infty(U)$, the function $I_\ell \psi \in V_\ell$ with the values of $\psi$ at the mesh points satisfies $\lVert \nabla (\psi - I_\ell \psi) \rVert_\infty \le C \ell \lVert D^2 \psi \rVert_\infty$, by Taylor's formula on each triangle. So $\limsup \lambda_\ell \le q_U(\psi) / \lVert \psi \rVert^2$, and $C_c^\infty(U)$ is a form core. Chapter 9 shows the same for the $k$-th eigenvalue, with the min-max principle in place of the minimum.

::: algorithm alg:qfrm-fem-eigen (The first eigenvalue by finite elements)
1. input: the mesh width $\ell = 1/m$, a tolerance $\tau$
2. mark the mesh points inside $U$; the vectors live on them, and are $0$ at the others
3. let $x = (1, \dots, 1)$ and $\lambda = \infty$
4. repeat: scale $x$ so that $x^T M x = 1$, and put $\rho = x^T K x$
5. if $|\lambda - \rho| < \tau \rho$, return $\rho$ and $x$; else set $\lambda = \rho$
6. solve $K y = M x$ by conjugate gradients, starting from $x / \lambda$, and set $x = y$
:::

This is inverse iteration with the matrix $K^{-1} M$, whose largest eigenvalue is $1 / \lambda_\ell$. The matrices $K$ and $M$ are symmetric and positive definite, and the conjugate gradient method needs only the products $K p$, which the stencil gives without storing $K$. The matrix $K^{-1}$ has positive entries, since $K$ is a positive definite matrix with off-diagonal entries $\le 0$ and a connected graph of nonzero entries, and $M$ has entries $\ge 0$. So the first eigenvector has positive entries, and the starting vector is not orthogonal to it. Each step reduces the error of the eigenvector by the factor $\lambda_\ell / \lambda_{2,\ell}$, about $9.64 / 15.20$ for the L-shape, and the error of $\rho$ by its square.

```go file=examples/N12/forms/forms.go region=inverse
for it := 0; it < 500; it++ {
    g.Mass(x, mx)
    s := math.Sqrt(dot(x, mx))
    for i := range x {
        x[i] /= s
        mx[i] /= s
    }
    g.Stiff(x, kx)
    rq := dot(x, kx) // x^T M x = 1
    if math.Abs(lambda-rq) < tol*rq {
        return rq, x
    }
    lambda = rq
    // solve K y = M x, starting from x / lambda
    y := make([]float64, n)
    for i := range y {
        y[i] = x[i] / lambda
    }
    g.CG(mx, y, 1e-10)
    x = y
}
```

## The corner slows the convergence

The table gives the results of `examples/N12/forms` for the L-shape and the unit square, whose first eigenvalue is $2\pi^2 \approx 19.73921$ by @ex:qfrm-box. The errors use $9.6397238440$ and $2\pi^2$. The rate is $\log_2 \big( (\lambda_{4\ell} - \lambda_{2\ell}) / (\lambda_{2\ell} - \lambda_\ell) \big)$, computed from the values alone, so it can be found without the exact value.

| $\ell$ | L-shape: $\lambda_\ell$ | error | rate | square: $\lambda_\ell$ | error | rate |
| --- | --- | --- | --- | --- | --- | --- |
| $1/8$ | $9.91655$ | $0.27683$ | | $20.50555$ | $0.76634$ | |
| $1/16$ | $9.72837$ | $0.08865$ | | $19.92979$ | $0.19058$ | |
| $1/32$ | $9.66982$ | $0.03009$ | $1.68$ | $19.78679$ | $0.04758$ | $2.01$ |
| $1/64$ | $9.65042$ | $0.01069$ | $1.59$ | $19.75110$ | $0.01189$ | $2.00$ |
| $1/128$ | $9.64366$ | $0.00393$ | $1.52$ | $19.74218$ | $0.00297$ | $2.00$ |

On the square the first eigenfunction $2 \sin \pi x \sin \pi y$ is smooth, and the error falls like $\ell^2$. On the L-shape the measured rate decreases from $1.68$ to $1.52$, towards the rate $\frac43$ of the corner, and the error at $\ell = \frac1{128}$, with $48641$ unknowns, is still larger than on the square. The eigenfunction behaves like $r^{2/3} \sin \frac{2\theta}3$ at the inner corner (@sec:qfrm-opening). The error of the eigenvalue is about the square of the distance in energy from the eigenfunction to $V_\ell$, and near the corner a linear function on a triangle of size $\ell$ is at the distance $\ell^{2/3}$ in energy from $r^{2/3} \sin \frac{2\theta}3$. Fox, Henrici and Moler [@foxhenricimoler1967] got the value $9.6397238440$ in a different way: they used the functions $J_{2k/3}(\sqrt\lambda r) \sin \frac{2k\theta}3$, which satisfy the equation exactly and carry the corner in them, and fitted the boundary condition at points of the boundary.

::: figure fig:qfrm-fem {fig=n12-qfrm-fem width=0.95}
(a) The mesh of width $\ell = \frac14$ on the L-shape, with its $33$ mesh points inside $U$; the hat functions at these points span $V_\ell$. (b) The error $\lambda_\ell - \lambda_1$ against $\ell$ for $\ell = \frac18, \dots, \frac1{128}$, on logarithmic axes, for the L-shape and the unit square, with lines of the slopes $\frac43$ and $2$ for comparison. The square follows its line, and the L-shape bends slowly towards its line.
:::

::: check chk:qfrm-computing
1. Why are all the numbers $\lambda_\ell$ in the table above the exact values, and why do they decrease down each column?
2. Compute the stiffness matrix of one triangle of the mesh, and check that the hat functions at the ends of a diagonal do not interact.
:::
