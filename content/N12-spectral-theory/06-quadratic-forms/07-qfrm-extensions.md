---
title: Other extensions
---

The Friedrichs extension is one self-adjoint extension among many. Other closed forms with the same expression and larger domains give the others, and the boundary conditions then come out of the forms.

::: example ex:qfrm-interval-forms (Three forms for one expression)
On $L^2(0, 1)$ consider three forms with the expression $\int_0^1 |u'|^2$.

1. *Dirichlet.* $q_D(u) = \int_0^1 |u'|^2$ on $H_0^1(0, 1)$. Its operator is $A_D$, by @ex:qfrm-friedrichs-interval.
2. *Neumann.* $q_N(u) = \int_0^1 |u'|^2$ on $H^1(0, 1)$. The form norm is the graph norm of the closed operator $-i \frac{d}{dx}$ on $H^1(0, 1)$ of Chapter 1, so $q_N$ is closed. Let $v$ be in the domain of its operator, with $q_N(u, v) = \langle u, f \rangle$ for all $u \in H^1(0, 1)$. Test functions $u \in C_c^\infty(0, 1)$ give $-v'' = f$ in the sense of distributions, so $v \in H^2(0, 1)$ by @lem:sadj-weak-derivative. An integration by parts for general $u$ leaves $\overline{u(1)} v'(1) - \overline{u(0)} v'(0) = 0$, so $v'(0) = v'(1) = 0$. The operator is the Neumann operator of @sec:sadj-extensions, with the eigenvalues $(k\pi)^2$, $k \ge 0$. The domain of $q_N$ has no boundary condition, and the operator has one: a natural condition.
3. *Robin.* $q_h(u) = \int_0^1 |u'|^2 + h \big( |u(0)|^2 + |u(1)|^2 \big)$ on $H^1(0, 1)$, for real $h$. By @eq:ubd-ftc, $|u(0)| \le |u(x)| + \delta^{1/2} \lVert u' \rVert$ for $x \le \delta \le 1$, and averaging over $x \in [0, \delta]$ gives $|u(0)|^2 \le 2\delta \lVert u' \rVert^2 + \frac{2}{\delta} \lVert u \rVert^2$. With $2\delta = \varepsilon$,
$$ |u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \frac{4}{\varepsilon} \lVert u \rVert^2 \qquad (0 < \varepsilon \le 2) , $$ {#eq:qfrm-trace-bound}
and the same at $1$. With $\varepsilon = 1 / (4|h|)$ for $|h| \ge \frac18$, $q_h(u) \ge \frac12 \lVert u' \rVert^2 - 32 h^2 \lVert u \rVert^2$. So $q_h$ is bounded below, and its form norm is equivalent to the norm of $H^1(0, 1)$, so it is closed. The integration by parts of part 2 now leaves $\overline{u(1)} (v'(1) + h v(1)) - \overline{u(0)} (v'(0) - h v(0)) = 0$, the Robin conditions $v'(0) = h v(0)$ and $v'(1) = -h v(1)$ of @sec:sadj-extensions.

For $h \ge 0$ the forms are ordered: $q_D = q_h$ on $H_0^1(0, 1)$, and $q_h \ge q_N$ on $H^1(0, 1)$. By part 1 of @thm:qfrm-representation the lower bounds are ordered, $0 = \lambda_1(q_N) \le \lambda_1(q_h) \le \lambda_1(q_D) = \pi^2$, and $\lambda_1(q_h)$ increases with $h$. The values of @alg:sadj-robin-eigenvalues confirm it: the first three eigenvalues are $6.9047, 28.1677, 65.0787$ for $h = 10$, and $9.4865, 37.9473, 85.3867$ for $h = 100$, below $\pi^2, 4\pi^2, 9\pi^2 \approx 9.8696, 39.4784, 88.8264$. For $h = -10$ they are $-100.0181, -99.9818, 15.0716$: a negative $h$ lets the boundary pull the energy down, and the bound $-32 h^2 = -3200$ is far from sharp.
:::

::: figure fig:qfrm-extensions {fig=n12-qfrm-extensions width=0.95}
First eigenfunctions of self-adjoint extensions of $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, normalized in $L^2$. (a) The Dirichlet function $\sqrt 2 \sin \pi x$, the Robin functions for $h = 1$ and $h = 10$, and the Neumann constant $1$. The Robin functions are positive at the ends, with $u'(0) = h u(0)$, and approach the Dirichlet function as $h$ grows. (b) The Krein extension: the eigenvalue $0$ has the two eigenfunctions $1$ and $\sqrt{12} (x - \frac12)$.
:::

On a box $R$ the Robin form $\int_R |\nabla u|^2 + h \int_{\partial R} |u|^2 \, dS$ is first defined on the functions that are smooth up to the boundary. The bound @eq:qfrm-trace-bound on each segment parallel to an axis, integrated over the face, bounds $\int_{\partial R} |u|^2$ by $\varepsilon \lVert \nabla u \rVert^2 + C_\varepsilon \lVert u \rVert^2$. So the form norm is equivalent to the norm of $H^1(R)$, and the form is closable. If $\varphi_j$ is a Robin eigenfunction of $(0, a_j)$ with the eigenvalue $\lambda_j$, the product $v(x) = \prod_j \varphi_j(x_j)$ satisfies $\partial_\nu v + h v = 0$ on each face. An integration by parts gives $q(u, v) = \langle u, (\lambda_1 + \cdots + \lambda_n) v \rangle$ for smooth $u$, and by continuity for all $u$ in the closure. By part 4 of @thm:qfrm-representation, $v$ is an eigenfunction of the operator with the eigenvalue $\lambda_1 + \cdots + \lambda_n$, as for the Dirichlet box.

## The smallest extension

The Friedrichs extension has the largest form among the nonnegative self-adjoint extensions. There is also a smallest one. For self-adjoint $B, C \ge 0$ write $B \le C$ if $Q(C) \subset Q(B)$ and $q_B(u) \le q_C(u)$ for $u \in Q(C)$, where $q_B$ and $q_C$ are the closed forms.

::: theorem thm:qfrm-krein (The Krein extension)
Let $S$ be a densely defined symmetric operator with $S \ge c > 0$. There is a self-adjoint extension $A_K \ge 0$ of $S$ such that every self-adjoint extension $B \ge 0$ of $S$ satisfies $A_K \le B \le A_F$. Its domain is the direct sum $D(A_K) = D(\bar S) + \ker S^*$, and $A_K (x + k) = \bar S x$.
:::

This operator is the **Krein extension** of $S$ [@krein1947]. We state the theorem and do not prove it. The nonnegative self-adjoint extensions of $S$ are exactly the operators between $A_K$ and $A_F$ in this order, and $\ker A_K = \ker S^*$.

::: example ex:qfrm-krein-interval (The Krein extension on an interval)
Let $S = -\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, with $S \ge \pi^2$. By @sec:sadj-extensions, $D(\bar S)$ is the set of $u \in H^2(0, 1)$ with $u(0) = u'(0) = u(1) = u'(1) = 0$, and $\ker S^*$ is spanned by $1$ and $x$. A function $s + a + b x$ with $s \in D(\bar S)$ has $u'(0) = u'(1) = b = u(1) - u(0)$, so
$$ D(A_K) = \{ u \in H^2(0, 1) : u'(0) = u'(1) = u(1) - u(0) \} , $$
both sides having codimension $2$ in $H^2(0, 1)$. The eigenvalue $0$ has the eigenfunctions $1$ and $x$. The conditions are symmetric under $x \mapsto 1 - x$. The even eigenfunctions are $\cos 2\pi j (x - \frac12)$ with the eigenvalues $4\pi^2 j^2$, and the odd ones are $\sin k (x - \frac12)$, where $k$ solves $\tan \frac k2 = \frac k2$. The first such root is $k \approx 8.9868$, with the eigenvalue $80.763$. So the spectrum begins $0, 0, 39.478, 80.763, 157.914$, while that of $A_F = A_D$ begins at $\pi^2$ (@fig:qfrm-friedrichs).
:::

## Computing the Robin eigenvalues

The form gives a second way to compute the Robin eigenvalues of @alg:sadj-robin-eigenvalues, one that works where no formula for the eigenfunctions exists. Take the continuous functions on $[0, 1]$ that are linear on each interval $[x_{i-1}, x_i]$, $x_i = i/N$, with the basis of hat functions. They lie in $H^1(0, 1)$, the form domain, and the form and the inner product on them are the stiffness matrix $K$ and the mass matrix $M$. With $\ell = 1/N$,
$$ K = \frac1\ell \operatorname{tridiag}(-1, 2, -1) + h (E_{00} + E_{NN}) , \qquad M = \frac\ell6 \operatorname{tridiag}(1, 4, 1) , $$
except that the two corner entries of the first matrix are $1/\ell$ and those of $M$ are $\ell/3$; here $E_{ii}$ is the matrix unit. By the Ritz principle of Chapter 9, the eigenvalues of $K x = \lambda M x$ are upper bounds for the Robin eigenvalues.

::: algorithm alg:qfrm-robin (Robin eigenvalues by finite elements)
1. input: the parameter $h$, the number $N$ of intervals, the index $k$ of the eigenvalue, a tolerance $\tau$
2. assemble the diagonals of $K$ and $M$ as above, of size $N + 1$
3. define $\operatorname{count}(\sigma)$: run the $L D L^T$ factorization of the tridiagonal matrix $K - \sigma M$, with $d_0 = a_0$ and $d_i = a_i - b_{i-1}^2 / d_{i-1}$, and return the number of $d_i < 0$
4. let $\mathrm{lo} = -32 h^2 - 1$ and $\mathrm{hi} = 1$; double $\mathrm{hi}$ until $\operatorname{count}(\mathrm{hi}) \ge k$
5. while $\mathrm{hi} - \mathrm{lo} > \tau$: let $\sigma = (\mathrm{lo} + \mathrm{hi})/2$; if $\operatorname{count}(\sigma) \ge k$ set $\mathrm{hi} = \sigma$, else set $\mathrm{lo} = \sigma$
6. return $\mathrm{hi}$, an upper bound for the $k$-th Robin eigenvalue up to $\tau$
:::

By Sylvester's law of inertia, the number of negative pivots of $K - \sigma M$ is the number of its negative eigenvalues, which is the number of eigenvalues of $K x = \lambda M x$ below $\sigma$. The lower bound $-32 h^2$ of the form also bounds the discrete problem, so the bracket in step 4 is valid.

```go file=examples/N12/forms/forms.go region=robinfem
lo, hi := -32*h*h-1, 1.0
for RobinCount(h, n, hi) < k {
    hi *= 2
}
for hi-lo > tol {
    s := (lo + hi) / 2
    if RobinCount(h, n, s) >= k {
        hi = s
    } else {
        lo = s
    }
}
return hi
```

For $h = 10$ the exact first eigenvalue is $6.90468$, and the code gives $6.92022$, $6.90856$, $6.90565$ and $6.90492$ for $N = 16, 32, 64, 128$. The errors $1.55 \cdot 10^{-2}$, $3.88 \cdot 10^{-3}$, $9.70 \cdot 10^{-4}$ and $2.43 \cdot 10^{-4}$ fall by a factor near $4$ each time $N$ doubles. For $h = -2$ the values $-5.74616$, $-5.75422$, $-5.75624$ and $-5.75675$ approach $-5.75692$ from above in the same way.

::: check chk:qfrm-extensions
1. Show that the Krein form of @ex:qfrm-krein-interval is $\int_0^1 |u'|^2 - |u(1) - u(0)|^2$ on $D(A_K)$, and that it is $\ge 0$.
2. Why does the Neumann condition not appear in the form domain of $q_N$, while the Dirichlet condition appears in that of $q_D$?
:::
