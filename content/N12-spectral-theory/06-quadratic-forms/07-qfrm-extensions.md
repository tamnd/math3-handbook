---
title: Other extensions
---

Closed forms with the same expression and larger domains give other self-adjoint extensions (@fig:qfrm-extensions).

::: example ex:qfrm-interval-forms (Three forms for one expression)
On $L^2(0, 1)$ consider three forms with the expression $\int_0^1 |u'|^2$.

1. *Dirichlet.* $q_D(u) = \int_0^1 |u'|^2$ on $H_0^1(0, 1)$. Its operator is $A_D$, by @ex:qfrm-friedrichs-interval.
2. *Neumann.* $q_N(u) = \int_0^1 |u'|^2$ on $H^1(0, 1)$. The form norm is the graph norm of the closed operator $-i \frac{d}{dx}$ on $H^1(0, 1)$, so $q_N$ is closed. If $q_N(u, v) = \langle u, f \rangle$ for all $u \in H^1(0, 1)$, then $u \in C_c^\infty(0, 1)$ gives $-v'' = f$, so $v \in H^2(0, 1)$ (@lem:sadj-weak-derivative), and parts for general $u$ leave $\overline{u(1)} v'(1) - \overline{u(0)} v'(0) = 0$: the Neumann operator of @sec:sadj-extensions, with the natural condition $v'(0) = v'(1) = 0$.
3. *Robin.* $q_h(u) = \int_0^1 |u'|^2 + h \big( |u(0)|^2 + |u(1)|^2 \big)$ on $H^1(0, 1)$, for real $h$. By @eq:ubd-ftc, $|u(0)| \le |u(x)| + \delta^{1/2} \lVert u' \rVert$ for $x \le \delta \le 1$, and averaging over $x \in [0, \delta]$ gives $|u(0)|^2 \le 2\delta \lVert u' \rVert^2 + \frac{2}{\delta} \lVert u \rVert^2$. With $2\delta = \varepsilon$,
$$ |u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \frac{4}{\varepsilon} \lVert u \rVert^2 \qquad (0 < \varepsilon \le 2) , $$ {#eq:qfrm-trace-bound}
and the same at $1$. With $\varepsilon = 1 / (4|h|)$ for $|h| \ge \frac18$, $q_h(u) \ge \frac12 \lVert u' \rVert^2 - 32 h^2 \lVert u \rVert^2$, and with $\varepsilon = 2$ for $|h| < \frac18$, $q_h(u) \ge \frac12 \lVert u' \rVert^2 - 4|h| \lVert u \rVert^2$; in both cases $q_h(u) \ge -(32 h^2 + 1) \lVert u \rVert^2$. So $q_h$ is bounded below, with a form norm equivalent to that of $H^1(0, 1)$, and closed. Parts as in item 2 leave $\overline{u(1)} (v'(1) + h v(1)) - \overline{u(0)} (v'(0) - h v(0)) = 0$, the Robin conditions $v'(0) = h v(0)$ and $v'(1) = -h v(1)$ of @sec:sadj-extensions.

For $h \ge 0$ the forms are ordered: $q_D = q_h$ on $H_0^1(0, 1)$, and $q_h \ge q_N$ on $H^1(0, 1)$. By part 1 of @thm:qfrm-representation, $0 = \lambda_1(q_N) \le \lambda_1(q_h) \le \lambda_1(q_D) = \pi^2$, and $\lambda_1(q_h)$ increases with $h$. By @alg:sadj-robin-eigenvalues, $\lambda_1(q_h)$ is $6.9047$ for $h = 10$ and $9.4865$ for $h = 100$.
:::

::: figure fig:qfrm-extensions {fig=n12-qfrm-extensions width=0.95}
First eigenfunctions of self-adjoint extensions of $-\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, normalized in $L^2$. (a) The Dirichlet function $\sqrt 2 \sin \pi x$, the Robin functions for $h = 1$ and $h = 10$, and the Neumann constant $1$. (b) The Krein extension: the eigenvalue $0$ has the two eigenfunctions $1$ and $\sqrt{12} (x - \frac12)$.
:::

On a box $R$ the Robin form $\int_R |\nabla u|^2 + h \int_{\partial R} |u|^2 \, dS$, on functions smooth up to the boundary, is closable: @eq:qfrm-trace-bound on each segment parallel to an axis bounds $\int_{\partial R} |u|^2$ by $\varepsilon \lVert \nabla u \rVert^2 + C_\varepsilon \lVert u \rVert^2$. With $\varepsilon |h| \le \frac12$ the form norm is therefore equivalent to the norm $(\lVert \nabla u \rVert^2 + \lVert u \rVert^2)^{1/2}$ of $H^1(R)$, so the boundary term extends continuously to the closure of these functions in $H^1(R)$, and the extended form is closed there. If $\varphi_j$ is a Robin eigenfunction of $(0, a_j)$ with the eigenvalue $\lambda_j$, then $v(x) = \prod_j \varphi_j(x_j)$ has $q(u, v) = \langle u, (\lambda_1 + \cdots + \lambda_n) v \rangle$ by parts, and part 4 of @thm:qfrm-representation makes $v$ an eigenfunction.

## The smallest extension

For self-adjoint $B, C \ge 0$ write $B \le C$ if $Q(C) \subset Q(B)$ and $q_B(u) \le q_C(u)$ for $u \in Q(C)$, where $q_B$ and $q_C$ are the closed forms.

::: theorem thm:qfrm-krein (The Krein extension)
Let $S$ be a densely defined symmetric operator with $S \ge c > 0$. There is a self-adjoint extension $A_K \ge 0$ of $S$ such that every self-adjoint extension $B \ge 0$ of $S$ satisfies $A_K \le B \le A_F$. Its domain is the direct sum $D(A_K) = D(\bar S) + \ker S^*$, and $A_K (x + k) = \bar S x$.
:::

This operator is the **Krein extension** of $S$ [@krein1947]; we do not prove the theorem. The nonnegative self-adjoint extensions of $S$ are exactly the operators between $A_K$ and $A_F$, and $\ker A_K = \ker S^*$.

::: example ex:qfrm-krein-interval (The Krein extension on an interval)
Let $S = -\frac{d^2}{dx^2}$ on $C_c^\infty(0, 1)$, with $S \ge \pi^2$. By @sec:sadj-extensions, $D(\bar S)$ is the set of $u \in H^2(0, 1)$ with $u(0) = u'(0) = u(1) = u'(1) = 0$, and $\ker S^*$ is spanned by $1$ and $x$. A function $s + a + b x$ with $s \in D(\bar S)$ has $u'(0) = u'(1) = b = u(1) - u(0)$, so
$$ D(A_K) = \{ u \in H^2(0, 1) : u'(0) = u'(1) = u(1) - u(0) \} , $$
both sides of codimension $2$ in $H^2(0, 1)$. The eigenvalue $0$ has the eigenfunctions $1$ and $x$. The other even eigenfunctions are $\cos 2\pi j (x - \frac12)$ with the eigenvalues $4\pi^2 j^2$, and the odd ones are $\sin k (x - \frac12)$ with $\tan \frac k2 = \frac k2$, first at $k \approx 8.9868$. So the spectrum begins $0, 0, 39.478, 80.763, 157.914$, while that of $A_F = A_D$ begins at $\pi^2$ (@fig:qfrm-friedrichs).
:::

## Computing the Robin eigenvalues

The form computes the Robin eigenvalues of @alg:sadj-robin-eigenvalues with no formula for the eigenfunctions. The continuous functions on $[0, 1]$ linear on each $[x_{i-1}, x_i]$, $x_i = i/N$, lie in $H^1(0, 1)$. In the basis of hat functions the form and the inner product are the stiffness matrix $K$ and the mass matrix $M$. With $\ell = 1/N$,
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

By Sylvester's law of inertia, the number of negative pivots of $K - \sigma M$ is the number of eigenvalues of $K x = \lambda M x$ below $\sigma$. Since the hat functions lie in $H^1(0, 1)$, these eigenvalues are at least the bound $-32 h^2 - 1$ of the form.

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

For $h = 10$ the first eigenvalue is $6.90468$, and the code gives $6.92022$, $6.90856$, $6.90565$ and $6.90492$ for $N = 16, 32, 64, 128$: the error falls by a factor near $4$ each time $N$ doubles.

::: check chk:qfrm-extensions
1. Show that the Krein form of @ex:qfrm-krein-interval is $\int_0^1 |u'|^2 - |u(1) - u(0)|^2$ on $D(A_K)$, and that it is $\ge 0$.
2. Why does the Neumann condition not appear in the form domain of $q_N$, while the Dirichlet condition appears in that of $q_D$?
:::
