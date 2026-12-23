---
title: The Fredholm alternative
---

For a square matrix, injective and onto are the same property, by the rank-nullity theorem. In infinite dimension this fails: the right shift is injective and not onto, and the left shift is onto and not injective. This section proves that for $z - T$, with $T$ compact and $z \ne 0$, the two properties agree again. @fig:fred-alternative shows the two cases.

::: figure fig:fred-alternative {fig=n7-fred-alternative width=0.95}
The two cases of the Fredholm alternative for $z - T$. Left: the kernel is $\{0\}$, and $z - T$ maps $X$ onto $X$. Right: the kernel has dimension $n \ge 1$, and the range is a closed subspace of codimension $n$. The functionals that vanish on the range are the kernel of $z - T'$.
:::

::: theorem thm:fred-alternative (Fredholm alternative)
Let $X$ be a Banach space, let $T \in B(X)$ be compact, and let $z \in \mathbb{K}$ with $z \ne 0$.

1. $z - T$ is injective if and only if it is onto. In this case its inverse is bounded.
2. $\dim \ker(z - T) = \dim \ker(z - T')$, and this number is finite.
:::

::: lean thm:fred-alternative
:::

This is the **Fredholm alternative**: either $(z - T) x = y$ has exactly one solution for each $y$, or the homogeneous equation $(z - T) x = 0$ has a nonzero solution.

::: proof
Take $z = 1$, and use the chains $N_k$ and $R_k$ of Section 9.4.

1. Let $I - T$ be injective, and suppose that $R_1 \ne X$. Each power $(I - T)^k$ is injective. It maps $X$ onto $R_k$ and $R_1$ onto $R_{k+1}$. Since $R_1 \ne X$, we get $R_{k+1} \ne R_k$ for each $k$, against @prop:fred-chains. Conversely, let $I - T$ be onto, and suppose that $x_1 \ne 0$ lies in $N_1$. Since each power of $I - T$ is onto, there are $x_k$ with $(I - T)^{k-1} x_k = x_1$. Then $x_k \in N_k$ and $x_k \notin N_{k-1}$, so the chain of kernels never stops, again against @prop:fred-chains. The inverse is bounded by @thm:omap-bounded-inverse.
2. By @thm:fred-schauder, $T'$ is compact on the Banach space $X^*$. So $n = \dim \ker(I - T)$ and $m = \dim \ker(I - T')$ are finite by @thm:fred-riesz. Suppose that $n < m$. Let $x_1, \dots, x_n$ be a basis of $\ker(I - T)$, and take $f_1, \dots, f_n \in X^*$ with $f_i(x_j) = 1$ for $i = j$ and $0$ otherwise (@prop:hahn-finite-complemented). Let $g_1, \dots, g_m$ be a basis of $\ker(I - T')$. The map $y \mapsto (g_1(y), \dots, g_m(y))$ from $X$ to $\mathbb{K}^m$ is onto. Otherwise its range lies in the kernel of a nonzero functional $(a_i) \mapsto \sum_i c_i a_i$ on $\mathbb{K}^m$, and then $\sum_i c_i g_i = 0$. So there are $y_1, \dots, y_m$ with $g_i(y_j) = 1$ for $i = j$ and $0$ otherwise. Put
$$ T_1 x = T x + \sum_{i=1}^{n} f_i(x) \, y_i , $$
a compact operator by @prop:fred-ideal. Let $x - T_1 x = 0$. Then $(I - T) x = \sum_i f_i(x) y_i$. For $j \le n$, apply $g_j$. Since $g_j((I - T) x) = ((I - T') g_j)(x) = 0$, we get $f_j(x) = 0$. So $(I - T) x = 0$, and $x = \sum_i f_i(x) x_i = 0$. By part 1, $I - T_1$ is onto, so $(I - T_1) x = y_{n+1}$ for some $x$. Apply $g_{n+1}$: the left side gives $0 - \sum_{i \le n} f_i(x) g_{n+1}(y_i) = 0$, and the right side gives $1$. This contradiction shows $m \le n$.

Apply this to the compact operator $T'$ on $X^*$: $\dim \ker(I - T'') \le m$. The canonical embedding $J$ satisfies $T'' J = J T$, as in the proof of @thm:fred-schauder, so $J$ maps $\ker(I - T)$ into $\ker(I - T'')$, and it is injective. So $n \le m$.
:::

## Solvability

Let $R$ be the range of $I - T$. A functional $f$ vanishes on $R$ exactly when $f(x - T x) = 0$ for each $x$, that is, when $f - T' f = 0$. So the annihilator $R^0$ is $\ker(I - T')$.

::: proposition prop:fred-solvability (Solvability)
Let $X$ be a Banach space, let $T \in B(X)$ be compact, and let $z \ne 0$.

1. The equation $(z - T) x = y$ has a solution if and only if $f(y) = 0$ for each $f \in X^*$ with $T' f = z f$.
2. The range of $z - T$ has the codimension $\dim \ker(z - T)$.
:::

::: proof
Take $z = 1$. The range $R$ is closed by @thm:fred-riesz.

1. If $y \in R$, then $f(y) = 0$ for $f \in R^0$. If $y \notin R$, then $\operatorname{dist}(y, R) > 0$, and @prop:hahn-distance gives an $f \in R^0$ with $f(y) \ne 0$.
2. Let $x_1, \dots, x_k$ be linearly independent modulo $R$. On $E = R + \operatorname{span}(x_1, \dots, x_k)$ the functional $\varphi_i(r + \sum_j a_j x_j) = a_i$ is bounded. It is the composition of the quotient map onto $E/R$, a normed space of dimension $k$ since $R$ is closed, with a coordinate. Extend each $\varphi_i$ to $X$ by @thm:hahn-norming. The extensions are $k$ linearly independent elements of $R^0$. So the codimension of $R$ is at most $\dim R^0$, which is finite by @thm:fred-alternative. Now let the codimension be $k$, with $X = R \oplus \operatorname{span}(x_1, \dots, x_k)$. Each $f \in R^0$ is fixed by $f(x_1), \dots, f(x_k)$, so $\dim R^0 \le k$. Thus the codimension is $\dim R^0 = \dim \ker(I - T') = \dim \ker(I - T)$.
:::

::: lean prop:fred-solvability
:::

On a Hilbert space, read through the Riesz-Fréchet theorem as in Section 9.3, the functionals $f$ with $T' f = z f$ are the $\langle h, \cdot \rangle$ with $T^* h = \bar z h$. So part 1 of @prop:fred-solvability asks that $\langle h, y \rangle = 0$ for these $h$. For the operator $A$ of Section 9.1 on $L^2[0, 1]$, the adjoint $A^*$ has the kernel $y x$, so $A^* = A$. For $z = \frac13$ the kernel of $\frac13 - A^*$ is spanned by $x$. So $f - 3 A f = g$ has a solution if and only if $\int_0^1 y \, g(y) \, dy = 0$, as Section 9.1 found. For $g = 2 - 3 x$ the condition holds, since $\int_0^1 (2 y - 3 y^2) \, dy = 1 - 1 = 0$, and the solutions are $f = 2 + t x$ for $t \in \mathbb{K}$. For $g = 1$ it fails.

## Continuous kernels

Fredholm's equations have a continuous kernel $k$ on $[0, 1]^2$, and continuous functions. Take real scalars. Let $T$ be the integral operator of $k$ on $C[0, 1]$, compact by @thm:asc-integral-operator, and let $\lambda \ne 0$. The equation $f - \lambda T f = g$ is $(z - T) f = z g$ with $z = 1/\lambda$. A signed Radon measure $\nu$ lies in $\ker(I - \lambda T')$ when
$$ \nu(f) = \lambda \int_0^1 \!\! \int_0^1 k(x, y) f(y) \, dy \, d\nu(x) = \int_0^1 f(y) \, \psi(y) \, dy , \qquad \psi(y) = \lambda \int_0^1 k(x, y) \, d\nu(x) , $$
for each $f$. The second form uses Fubini's theorem (@thm:fub-fubini) for the positive and the negative part of $\nu$. The function $\psi$ is continuous, since $k$ is uniformly continuous. So $\nu$ has the density $\psi$, and then $\psi(y) = \lambda \int_0^1 k(x, y) \, \psi(x) \, dx$. Conversely, each continuous solution $\psi$ of this transposed equation gives the element $\psi \, dy$ of $\ker(I - \lambda T')$. With @thm:fred-alternative and @prop:fred-solvability this proves Fredholm's form of the alternative. Either $f - \lambda T f = g$ has exactly one continuous solution for each continuous $g$. Or the homogeneous equation has $n \ge 1$ linearly independent solutions, the transposed homogeneous equation has $n$ as well, and $f - \lambda T f = g$ is solvable exactly when $\int_0^1 g \psi = 0$ for each solution $\psi$ of the transposed equation. N3 promised in Chapters 8 and 10 that this book treats Fredholm's theory for each $\lambda$. Section 9.6 shows that the exceptional values of $\lambda$ form a set with no finite limit point.

## Numerical solution

Nyström solved such equations in 1930 by replacing the integral with a quadrature rule [@nystrom1930]. With nodes $x_j$ and weights $w_j$, the equation at the nodes becomes a linear system for the values $f_j \approx f(x_j)$.

::: algorithm alg:fred-nystrom (Nyström's method)
1. given $\lambda$, the kernel $k$, the function $g$, and a quadrature rule with nodes $x_1, \dots, x_n$ and weights $w_1, \dots, w_n$ on $[0, 1]$
2. solve the linear system $f_i - \lambda \sum_j w_j \, k(x_i, x_j) \, f_j = g(x_i)$ for $i = 1, \dots, n$; if it is singular, report it
3. return the function $f(x) = g(x) + \lambda \sum_j w_j \, k(x, x_j) \, f_j$
:::

```go file=examples/N7/fredholm/fredholm.go region=nystrom
n := len(r.X)
a := make([][]float64, n)
b := make([]float64, n)
for i := range n {
    a[i] = make([]float64, n)
    for j := range n {
        a[i][j] = -lambda * r.W[j] * k(r.X[i], r.X[j])
    }
    a[i][i] += 1
    b[i] = g(r.X[i])
}
f, err := solve(a, b)
if err != nil {
    return nil, err
}
interp := func(x float64) float64 {
    s := g(x)
    for j := range n {
        s += lambda * r.W[j] * k(x, r.X[j]) * f[j]
    }
    return s
}
```

Step 3 agrees with $f_i$ at the nodes. For the kernel $x y$, $g = 1$ and the trapezoid rule with $n$ equally spaced nodes and step $h = 1/(n - 1)$, the method can be solved by hand. The rule integrates $y$ exactly and gives $\frac13 + \frac{h^2}{6}$ for $\int_0^1 y^2 \, dy$. So the Nyström solution is $1 + \lambda c_n x$ with $c_n = \frac12 / \big( 1 - \lambda (\frac13 + \frac{h^2}{6}) \big)$. @fig:fred-nystrom compares it with the exact solution for $\lambda = 2$.

::: figure fig:fred-nystrom {fig=n7-fred-nystrom width=0.95}
Left: the Nyström solutions with the trapezoid rule on $4$, $8$ and $16$ nodes for the kernel $x y$, $g = 1$ and $\lambda = 2$, against the exact solution $1 + 3 x$. Right: the error at $x = 1$ against the number of nodes, on logarithmic scales. The values at $x = 1$ are $4.375$, $4.0625$ and about $4.0134$.
:::

::: check chk:fred-alternative
1. Let $T$ be compact on $X$ and $z \ne 0$. Suppose that $(z - T) x = 0$ has only the solution $x = 0$. Is $z - T'$ onto $X^*$?
2. In the example with $A$, for which constants $a$ is $f - 3 A f = a + x$ solvable?
3. In Nyström's method with the trapezoid rule for the kernel $x y$ and $\lambda = 2$, for which numbers $n$ of nodes is the linear system singular?
:::
