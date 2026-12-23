---
title: Computing with forms
---

By part 1 of @thm:qfrm-representation, $9.6397238440$ is $\inf \{ q_U(u) : u \in Q_U, \ \lVert u \rVert = 1 \}$. The infimum over simple functions inside $Q_U$ is an upper bound that needs no description of $D(-\Delta_U)$.

## Linear elements

Let $U$ be the L-shape and $\ell = 1/m$. The lines $x = j \ell$ and $y = k \ell$ cut $U$ into squares, and the diagonals from lower left to upper right cut them into triangles. Let $V_\ell$ be the continuous functions on $\mathbb{R}^2$ linear on each triangle and $0$ outside $U$, with the basis of hat functions $\varphi_p$, $1$ at one inner mesh point $p$ and $0$ at the others.

Each $u \in V_\ell$ lies in $Q_U$. On a triangle $T$, $u$ has a constant gradient $g_T$, and for $\psi \in C_c^\infty(\mathbb{R}^2)$ the divergence theorem gives
$$ \int u \, \partial_i \psi = \sum_T \Big( \int_{\partial T} u \psi \nu_i \, dS - \int_T g_{T,i} \psi \Big) . $$
The two terms of an inner edge cancel, and $u = 0$ on $\partial U$. So the weak gradient of $u$ is $g_T$ on $T$, $u \in H^1(\mathbb{R}^2)$, and $u \in Q_U$ by part 2 of @lem:qfrm-lattice. For $u = \sum_p x_p \varphi_p$,
$$ q_U(u) = x^T K x , \quad \lVert u \rVert^2 = x^T M x , \qquad K_{pq} = \int \nabla \varphi_p \cdot \nabla \varphi_q , \quad M_{pq} = \int \varphi_p \varphi_q . $$
On the triangle with the corners $(0, 0)$, $(\ell, 0)$ and $(\ell, \ell)$ the hat functions $1 - x/\ell$, $(x - y)/\ell$ and $y/\ell$ have the gradients $(-1, 0)/\ell$, $(1, -1)/\ell$ and $(0, 1)/\ell$, and the area is $\ell^2/2$. Summing over the six triangles at a mesh point gives the five-point stencil:
$$ (K x)_p = 4 x_p - x_E - x_W - x_N - x_S , \qquad (M x)_p = \frac{\ell^2}{2} x_p + \frac{\ell^2}{12} (x_E + x_W + x_N + x_S + x_{NE} + x_{SW}) , $$
with the neighbours $E$, $W$, $N$, $S$ of $p$ and $NE$, $SW$ along the diagonals, and $x = 0$ on $\partial U$. The mass matrix follows from $\int_T \varphi_p \varphi_q = \frac{|T|}{12} (1 + \delta_{pq})$.

## Upper bounds that decrease

The smallest eigenvalue $\lambda_\ell$ of $K x = \lambda M x$ is the minimum of $x^T K x / x^T M x$, so
$$ \lambda_\ell = \min_{u \in V_\ell, \, u \ne 0} \frac{q_U(u)}{\lVert u \rVert^2} \ge \lambda_1 , $$
since $V_\ell \subset Q_U$. Halving $\ell$ cuts each triangle into four, so $V_\ell \subset V_{\ell/2}$ and $\lambda_{\ell/2} \le \lambda_\ell$. The bounds converge to $\lambda_1$: for $\psi \in C_c^\infty(U)$, the function $I_\ell \psi \in V_\ell$ with the values of $\psi$ at the mesh points has $\lVert \nabla (\psi - I_\ell \psi) \rVert_\infty \le C \ell \lVert D^2 \psi \rVert_\infty$, so $\limsup \lambda_\ell \le q_U(\psi) / \lVert \psi \rVert^2$, and $C_c^\infty(U)$ is a form core. Chapter 9 does the same for the $k$-th eigenvalue.

::: algorithm alg:qfrm-fem-eigen (The first eigenvalue by finite elements)
1. input: the mesh width $\ell = 1/m$, a tolerance $\tau$
2. mark the mesh points inside $U$; the vectors live on them, and are $0$ at the others
3. let $x = (1, \dots, 1)$ and $\lambda = \infty$
4. repeat: scale $x$ so that $x^T M x = 1$, and put $\rho = x^T K x$
5. if $|\lambda - \rho| < \tau \rho$, return $\rho$ and $x$; else set $\lambda = \rho$
6. solve $K y = M x$ by conjugate gradients, starting from $x / \lambda$, and set $x = y$
:::

This is inverse iteration with $K^{-1} M$, whose largest eigenvalue is $1 / \lambda_\ell$, and conjugate gradients need only the products of the stencil. Since $K^{-1}$ and $M$ have entries $\ge 0$, the theorem of Perron and Frobenius gives a first eigenvector $e \ge 0$ with $e \ne 0$. Then $e^T M x > 0$ for $x = (1, \dots, 1)$, so $e$ is not $M$-orthogonal to the starting vector. Each step reduces the error of the eigenvector by the factor $\lambda_\ell / \lambda_{2,\ell}$, about $9.64 / 15.20$ for the L-shape.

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

The table gives the results of `examples/N12/forms` for the L-shape and the unit square, with the first eigenvalue $2\pi^2 \approx 19.73921$ (@ex:qfrm-box). The rate is $\log_2 \big( (\lambda_{4\ell} - \lambda_{2\ell}) / (\lambda_{2\ell} - \lambda_\ell) \big)$, which needs no exact value.

| $\ell$ | L-shape: $\lambda_\ell$ | error | rate | square: $\lambda_\ell$ | error | rate |
| --- | --- | --- | --- | --- | --- | --- |
| $1/8$ | $9.91655$ | $0.27683$ | | $20.50555$ | $0.76634$ | |
| $1/16$ | $9.72837$ | $0.08865$ | | $19.92979$ | $0.19058$ | |
| $1/32$ | $9.66982$ | $0.03009$ | $1.68$ | $19.78679$ | $0.04758$ | $2.01$ |
| $1/64$ | $9.65042$ | $0.01069$ | $1.59$ | $19.75110$ | $0.01189$ | $2.00$ |
| $1/128$ | $9.64366$ | $0.00393$ | $1.52$ | $19.74218$ | $0.00297$ | $2.00$ |

On the square the error falls like $\ell^2$. On the L-shape the rate decreases towards the rate $\frac43$ of the corner (@fig:qfrm-fem). The error of the eigenvalue is about the square of the distance in energy from the eigenfunction to $V_\ell$. Near the corner a linear function on a triangle of size $\ell$ is at the distance $\ell^{2/3}$ in energy from $r^{2/3} \sin \frac{2\theta}3$.

::: figure fig:qfrm-fem {fig=n12-qfrm-fem width=0.95}
(a) The mesh of width $\ell = \frac14$ on the L-shape, with its $33$ mesh points inside $U$. (b) The error $\lambda_\ell - \lambda_1$ against $\ell$ on logarithmic axes, for the L-shape and the unit square, with the slopes $\frac43$ and $2$.
:::

::: check chk:qfrm-computing
1. Why are all the numbers $\lambda_\ell$ in the table above the exact values, and why do they decrease down each column?
2. Compute the stiffness matrix of one triangle of the mesh, and check that the hat functions at the ends of a diagonal do not interact.
:::
