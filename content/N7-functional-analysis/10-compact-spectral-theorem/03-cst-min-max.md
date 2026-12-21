---
title: The min-max principle
---

For a symmetric matrix the largest eigenvalue is the maximum of the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh), and the theorem of Courant and Fischer gives each eigenvalue as a maximum of minima (@thm:man-courant-fischer). Both facts hold for the positive eigenvalues of a compact self-adjoint operator, and they give lower bounds from test functions.

In this section $T \in B(H)$ is compact and self-adjoint, and its Rayleigh quotient is
$$ R_T(x) = \frac{\langle x, T x \rangle}{\langle x, x \rangle} , \qquad x \ne 0 . $$
It is real. List the positive eigenvalues of $T$ in decreasing order, each as often as the dimension of its eigenspace, as $\mu_1^+ \ge \mu_2^+ \ge \cdots > 0$, with orthonormal eigenvectors $e_1^+, e_2^+, \ldots$. They are among the $\mu_n$ of @thm:cst-spectral. For $K$ all eigenvalues are positive, and $\mu_n^+ = \mu_n = 1/(n^2 \pi^2)$.

## The largest eigenvalue

::: proposition prop:cst-rayleigh-bound (The Rayleigh quotient and the largest eigenvalue)
Let $T \in B(H)$ be compact and self-adjoint, and suppose that $T$ has a positive eigenvalue. Then $R_T(x) \le \mu_1^+$ for each $x \ne 0$, with equality when $x$ is an eigenvector for $\mu_1^+$. So $\mu_1^+$ is the maximum of $R_T$.
:::

::: proof
Let $x \ne 0$. By @eq:cst-expansion, $\langle x, T x \rangle = \sum_n \mu_n |\langle e_n, x \rangle|^2$. Drop the terms with $\mu_n < 0$, and bound each $\mu_n > 0$ by $\mu_1^+$. Then Bessel's inequality gives $\langle x, T x \rangle \le \mu_1^+ \sum_n |\langle e_n, x \rangle|^2 \le \mu_1^+ \lVert x \rVert^2$. For $T x = \mu_1^+ x$ the quotient is $\mu_1^+$.
:::

So each test vector gives a lower bound for $\mu_1^+$. For $K$ take $f(x) = x (1 - x)$. Then $K f$ solves $-u'' = x - x^2$ with $u(0) = u(1) = 0$, so
$$ K f(x) = \frac{x - 2 x^3 + x^4}{12} , \qquad \langle f, f \rangle = \frac{1}{30} , \qquad \langle f, K f \rangle = \frac{17}{5040} . $$
Thus $R_K(f) = 17/168 = 0.1011905$, while $\mu_1 = 1/\pi^2 = 0.1013212$. The bound is low by $0.13$ percent, since $f$ lies close to the eigenvector $e_1 = \sqrt2 \sin(\pi x)$: the other eigenvectors carry less than $0.15$ percent of $\lVert f \rVert^2$. @fig:cst-rayleigh compares the two functions.

::: figure fig:cst-rayleigh {fig=n7-cst-rayleigh width=0.6}
The test function $4 x (1 - x)$ (solid) and the first eigenfunction $\sin(\pi x)$ of $K$ (dashed), scaled to agree at $x = \frac12$. The two curves differ by at most $0.06$, and $4 x (1 - x)$ lies above $\sin(\pi x)$.
:::

## The min-max principle

The second eigenvalue is the maximum of $R_T$ on the vectors orthogonal to $e_1^+$, but this needs $e_1^+$. The form of Courant and Fischer needs no eigenvector.

::: theorem thm:cst-min-max (The min-max principle)
Let $T \in B(H)$ be compact and self-adjoint, let $n \ge 1$, and suppose that $T$ has at least $n$ positive eigenvalues, counted with multiplicity. Then
$$ \mu_n^+ = \max_{\dim E = n} \; \min_{x \in E, \, x \ne 0} R_T(x) , $$ {#eq:cst-min-max}
where $E$ runs over the subspaces of $H$ of dimension $n$. The maximum is attained at the span of $e_1^+, \dots, e_n^+$.
:::

@exr:cst-min-max-proof gives the proof, along the lines of @thm:man-courant-fischer, with @eq:cst-expansion in place of the eigenvector basis of $\mathbb{C}^n$. The theorem is the **min-max principle for compact operators**. For $-T$ it gives the negative eigenvalues in the same way.

## Rayleigh-Ritz bounds

Restrict the subspaces $E$ of @eq:cst-min-max to subspaces of a fixed space $E_m$ of dimension $m$. The maximum can only go down. On $E_m$ the problem is one for a symmetric $m \times m$ matrix, and the result is a lower bound for each of the first $m$ eigenvalues.

::: algorithm alg:cst-rayleigh-ritz (Rayleigh-Ritz bounds)
Let $\varphi_1, \dots, \varphi_m$ be a basis of $E_m$. Form the Gram matrix $G_{ij} = \langle \varphi_i, \varphi_j \rangle$ and the matrix $A_{ij} = \langle \varphi_i, T \varphi_j \rangle$. Factor $G = L L^{\mathsf T}$ by Cholesky, and find the eigenvalues $\rho_1 \ge \cdots \ge \rho_m$ of the symmetric matrix $C = L^{-1} A L^{-\mathsf T}$. If $T$ has at least $j$ positive eigenvalues and $\rho_j > 0$, then $\rho_j \le \mu_j^+$.

```go file=examples/N7/compactspec/compactspec.go region=rayleigh-ritz
g := make([][]float64, m)
a := make([][]float64, m)
for i := range m {
    g[i] = make([]float64, m)
    a[i] = make([]float64, m)
    for j := range m {
        g[i][j] = integral(phi[i], phi[j])
        a[i][j] = integral(phi[i], applyK(phi[j]))
    }
}
l := cholesky(g)
c := lowerSolve(l, transpose(lowerSolve(l, a)))
vals, _ := Jacobi(c)
```
:::

The bound holds for this reason. For $x = \sum_i c_i \varphi_i$ the Rayleigh quotient is $R_T(x) = c^{\mathsf T} A c / c^{\mathsf T} G c$, and with $d = L^{\mathsf T} c$ it equals $d^{\mathsf T} C d / d^{\mathsf T} d$. By @thm:man-courant-fischer for $C$, $\rho_j$ is the maximum of the minimum of $R_T$ over the $j$-dimensional subspaces of $E_m$. These are among the subspaces in @eq:cst-min-max, so $\rho_j \le \mu_j^+$.

For $K$ the program uses the polynomials $\varphi_j = x^j (1 - x)$, $j = 1, \dots, m$. Then $K \varphi_j$ is a polynomial, and the entries of $G$ and $A$ are exact integrals of polynomials. For $m = 1$ the bound is $17/168$ again. For $m = 4$ the program gives these values.

| $j$ | $\rho_j$ for $m = 4$ | $\mu_j = 1/(j^2 \pi^2)$ |
|---|---|---|
| 1 | 0.101321135 | 0.101321184 |
| 2 | 0.025328922 | 0.025330296 |
| 3 | 0.010800077 | 0.011257909 |
| 4 | 0.005806609 | 0.006332574 |

Each $\rho_j$ is below $\mu_j$. The first bound is correct to six digits (error $5 \cdot 10^{-8}$), and the bounds get worse as $j$ grows, since polynomials of low degree cannot follow the zeros of $\sin(j \pi x)$.

The eigenvalues of $C$ come from Jacobi's method. Each plane rotation $J$ puts a zero in the place $(p, q)$ of $J^{\mathsf T} B J$, and it lowers the sum of the squares of the entries off the diagonal by $2 b_{pq}^2$.

::: algorithm alg:cst-jacobi (Jacobi's method)
For each place $p < q$ with $b_{pq} \ne 0$, let $\theta = (b_{qq} - b_{pp}) / (2 b_{pq})$, let $t$ be the root of smaller modulus of $t^2 + 2 \theta t - 1 = 0$, and let $c = 1/\sqrt{t^2 + 1}$ and $s = t c$. Replace $B$ by $J^{\mathsf T} B J$ and $W$ by $W J$, where $J$ is the rotation by $c$ and $s$ in the plane of the coordinates $p$ and $q$, and $W$ starts as the identity. Repeat the sweeps until the entries off the diagonal are negligible.

```go file=examples/N7/compactspec/compactspec.go region=jacobi
theta := (b[q][q] - b[p][p]) / (2 * b[p][q])
t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
if theta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
s := t * c
rotate(b, v, p, q, c, s)
```
:::

::: check chk:cst-min-max
1. Compute $R_K(f)$ for $f = 1$. Is it a lower bound for $1/\pi^2$, and how good is it?
2. Let $T$ be the diagonal operator $T x = (x_1, -x_2/2, x_3/3, -x_4/4, \ldots)$ on $\ell^2$, with $T e_k = (-1)^{k+1} e_k / k$. Find $\mu_1^+$ and $\mu_2^+$.
3. Why does the Rayleigh-Ritz bound $\rho_1$ never decrease when $E_m$ grows?
:::
