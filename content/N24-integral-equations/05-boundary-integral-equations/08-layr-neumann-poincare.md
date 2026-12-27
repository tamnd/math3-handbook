---
title: The spectrum of the double layer operator
---

The operators $K$ and $K'$ are the two forms of the **Neumann-Poincaré operator** of $\Gamma$. Their eigenvalues tell us for which $\lambda$ the operator $K - \lambda$ is invertible, and how fast the iteration $\varphi \mapsto 2K\varphi - 2f$ converges, if it converges at all. For most curves $k(x, y) \ne k(y, x)$, so $K$ is not self-adjoint in $L^2(\Gamma)$. A second scalar product repairs this.

::: theorem thm:layr-symmetrization (Plemelj's symmetrization) {lean="none: the library has no layer potentials and no operator that is symmetric only for a second scalar product"}
1. On $C(\Gamma)$ we have $S_0 K' = K S_0$.
2. Let $\psi \in C(\Gamma)$ and $\int_\Gamma \psi \, ds = 0$. Then
$$ \int_\Gamma \psi \; \overline{S_0\psi} \, ds = \int_{\mathbb{R}^2} |\nabla S_0\psi|^2 \, dx , $$ {#eq:layr-energy}
and this number is positive if $\psi \ne 0$.
3. On the space $X_0' = \{ \psi \in C(\Gamma) : \int_\Gamma \psi \, ds = 0 \}$ the formula $\langle \varphi, \psi \rangle = \int_\Gamma \varphi \; \overline{S_0\psi} \, ds$ is a scalar product. The operator $K'$ maps $X_0'$ into itself, and $\langle K'\varphi, \psi \rangle = \langle \varphi, K'\psi \rangle$ for $\varphi, \psi \in X_0'$.
:::

::: proof
*Part 1.* Let $\psi \in C(\Gamma)$ and $v = S_0\psi$. The function $v$ is harmonic in $\Omega$ with $\partial_n^{\mathrm{in}} v = K'\psi + \frac12 \psi$. By @thm:layr-representation
$$ v(x) = S_0 \big( K'\psi + \tfrac12 \psi \big)(x) - D(v|_\Gamma)(x) , \qquad x \in \Omega . $$
Let $x$ tend to a point of $\Gamma$. By @thm:layr-single-jump and @thm:layr-double-jump we get on $\Gamma$
$$ S_0\psi = S_0K'\psi + \tfrac12 S_0\psi - \big( K S_0\psi - \tfrac12 S_0\psi \big) , $$
and this is $S_0K'\psi = KS_0\psi$.

*Part 2.* Add the two identities in @eq:layr-energy-single. The terms with $K'\psi$ cancel, and the sum is $\int_{\mathbb{R}^2} |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \psi \, ds$, since $\Gamma$ has area 0. If this is 0, then $\nabla v = 0$ off $\Gamma$. So both normal derivatives of $v$ are 0, and their difference $\psi$ is 0.

*Part 3.* The kernel $\Phi(x - y)$ is real and symmetric, so $\langle \varphi, \psi \rangle = \overline{\langle \psi, \varphi \rangle}$, and part 2 says that $\langle \psi, \psi \rangle > 0$ for $\psi \ne 0$. If $\int_\Gamma \psi \, ds = 0$, then $\int_\Gamma K'\psi \, ds = 0$ by @eq:layr-adjoint-charge. The kernel of $K$ is real, so by @eq:layr-pairing and part 1
$$ \langle K'\varphi, \psi \rangle = \int_\Gamma \varphi \; K \overline{S_0\psi} \, ds = \int_\Gamma \varphi \; \overline{K S_0\psi} \, ds = \int_\Gamma \varphi \; \overline{S_0 K'\psi} \, ds = \langle \varphi, K'\psi \rangle .$$
:::

This method is **Plemelj's symmetrization**. The scalar product measures the energy of the field of a charge density. The space $X_0'$ is not complete for this scalar product, so we cannot use the spectral theorem for compact self-adjoint operators at once. We do not need it. The spectral theory of compact operators in $C(\Gamma)$ gives the eigenvalues, and the scalar product gives their position.

::: theorem thm:layr-spectrum (The spectrum of $K$) {lean="none: the library has no layer potentials"}
The operators $K$ and $K'$ on $C(\Gamma)$ have the same eigenvalues $\lambda \ne 0$, with eigenspaces of the same finite dimension.

1. All eigenvalues of $K$ and of $K'$ are real and are in the interval $[-\frac12, \frac12)$.
2. The eigenvalue $-\frac12$ is simple: the null space of $K + \frac12$ has dimension 1, and $(K + \frac12)^2$ has the same null space. The same is true for $K'$.
3. If $\lambda \ne 0$ is another eigenvalue, then $(K - \lambda)^2$ and $K - \lambda$ have the same null space. The same is true for $K'$.
:::

::: proof
The first statement is part 1 of @thm:fdet-alternative for the kernel $\frac{1}{\lambda} k$.

*Part 1.* Let $K'\psi = \lambda\psi$ with $\psi \ne 0$ and $\lambda \ne -\frac12$. We integrate over $\Gamma$ and use @eq:layr-adjoint-charge. This gives $(\lambda + \frac12) \int_\Gamma \psi \, ds = 0$, so the total charge is 0. Let $v = S_0\psi$ and $E = \int_\Gamma \bar v \, \psi \, ds$. By @eq:layr-energy-single
$$ \int_\Omega |\nabla v|^2 \, dx = \big( \lambda + \tfrac12 \big) E , \qquad \int_{\Omega'} |\nabla v|^2 \, dx = \big( \tfrac12 - \lambda \big) E , $$ {#eq:layr-two-energies}
and $E > 0$ by @eq:layr-energy. So $\lambda + \frac12$ and $\frac12 - \lambda$ are real and not negative. By @thm:layr-dirichlet, step 3 of its proof, $\frac12$ is no eigenvalue. So $-\frac12 < \lambda < \frac12$. This proves the claim for $K'$ and for each eigenvalue $\lambda \ne 0$ of $K$, and 0 is in the interval.

*Part 2 for $K'$.* The null space of $K' + \frac12$ has dimension 1 by @thm:layr-neumann. Let $(K' + \frac12)^2 \psi = 0$ and $\eta = (K' + \frac12)\psi$. Then $\eta = a\psi_0$ for a number $a$. By @eq:layr-adjoint-charge $\int_\Gamma \eta \, ds = 0$. So $a = 0$ and $\eta = 0$.

*Part 3 for $K'$.* Let $(K' - \lambda)^2 \psi = 0$. We integrate and get $(-\frac12 - \lambda)^2 \int_\Gamma \psi \, ds = 0$, so $\psi \in X_0'$. Then $\eta = (K' - \lambda)\psi$ is in $X_0'$ too. Since $\lambda$ is real, part 3 of @thm:layr-symmetrization gives $\langle \eta, \eta \rangle = \langle (K' - \lambda)^2 \psi, \psi \rangle = 0$. So $\eta = 0$.

*From $K'$ to $K$.* We have $(K - \lambda)^2 = \lambda^2 (I - L)$ with $L = \frac2\lambda K - \frac{1}{\lambda^2} K^2$. The operator $L$ has a continuous kernel. The transposed kernel belongs to $\frac2\lambda K' - \frac{1}{\lambda^2} K'^2$. So the null spaces of $(K - \lambda)^2$ and $(K' - \lambda)^2$ have the same dimension by @thm:fdet-alternative, and so do those of $K - \lambda$ and $K' - \lambda$. The two dimensions for $K'$ are equal, so the two for $K$ are equal. The null space of $K - \lambda$ is contained in that of $(K - \lambda)^2$, so they are the same space.
:::

The proof also explains the number $\lambda$. By @eq:layr-two-energies $\lambda + \frac12$ is the part of the energy of $v$ that is inside $\Gamma$. If the energy is equal on both sides, then $\lambda = 0$. On a circle this is always so (@exr:layr-circle-spectrum).

## The ellipse

::: proposition prop:layr-ellipse (The eigenvalues for an ellipse) {lean="none: the library has no layer potentials"}
Let $\Gamma$ be the ellipse $\gamma(t) = (a \cos t, b \sin t)$ with $a \ge b > 0$, and let $q = \frac{a - b}{a + b}$. As functions of $t$,
$$ K 1 = - \tfrac12 , \qquad K \cos nt = - \tfrac12 q^n \cos nt , \qquad K \sin nt = \tfrac12 q^n \sin nt , \qquad n \ge 1 . $$ {#eq:layr-ellipse-spectrum}
There are no other eigenvalues $\lambda \ne 0$.
:::

::: proof
Put $a = (1 + q) c$ and $b = (1 - q) c$ with $c = \frac{a + b}{2}$. Then $ab = (1 - q^2) c^2$, $a^2 + b^2 = 2(1 + q^2) c^2$ and $a^2 - b^2 = 4q c^2$. So the kernel @eq:layr-ellipse-kernel is $p(t + \tau)$ with
$$ p(\theta) = - \frac{1}{4\pi} \cdot \frac{1 - q^2}{1 - 2q \cos\theta + q^2} = - \frac{1}{4\pi} \Big( 1 + 2 \sum_{n \ge 1} q^n \cos n\theta \Big) . $$ {#eq:layr-ellipse-fourier}
The second form is the real part of the geometric series $1 + 2\sum_{n \ge 1} z^n = \frac{1 + z}{1 - z}$ for $z = q e^{i\theta}$, and it converges uniformly, since $0 \le q < 1$. We insert it in $\int_0^{2\pi} p(t + \tau) \, \varphi(\tau) \, d\tau$. For $\varphi = \cos n\tau$ only the term with the same $n$ is not 0, and
$$ \int_0^{2\pi} \cos n(t + \tau) \, \cos n\tau \, d\tau = \pi \cos nt , \qquad \int_0^{2\pi} \cos n(t + \tau) \, \sin n\tau \, d\tau = - \pi \sin nt . $$
This gives @eq:layr-ellipse-spectrum.

Let $K\varphi = \lambda\varphi$, where $\lambda \ne 0$ is not in the list. The kernel $p(t + \tau)$ is symmetric in $t$ and $\tau$. So for $e = \cos nt$ or $\sin nt$ with the eigenvalue $\mu$ we have $\lambda \int \varphi e \, dt = \int (K\varphi) e \, dt = \int \varphi (Ke) \, dt = \mu \int \varphi e \, dt$. Hence all Fourier coefficients of $\varphi$ are 0, and $\varphi = 0$.
:::

::: example ex:layr-ellipse-eigenvalues (The ellipse with the half axes 2 and 1)
Here $q = \frac13$, and the eigenvalues are $-\frac12$, $\pm\frac16$, $\pm\frac{1}{18}$, $\pm\frac{1}{54}$, and so on. For the negative eigenvalues the field of an eigenfunction of $K'$ has less energy inside than outside, and for the positive ones it has more. For a circle $q = 0$, and only $-\frac12$ and 0 remain. For $b \to 0$ all eigenvalues tend to $\pm\frac12$, and the limit is no longer a closed curve (@fig:layr-spectrum).
:::

::: figure fig:layr-spectrum {fig=n24-layr-spectrum width=0.8}
The eigenvalues $\pm\frac12 q^n$ for $n = 1, \dots, 8$ and the eigenvalue $-\frac12$ for the ellipses with $a = 1$, as functions of $b$. At $b = 1$ all others are 0. The dots are at $b = \frac12$, where they are $\pm\frac16$, $\pm\frac1{18}$ and $\pm\frac1{54}$.
:::

For other curves the program computes the eigenvalues. It uses the symmetrization in the form of matrices. If $c(\Gamma) < 1$, then the operator $S_0$ is positive (@exr:layr-positive). So for large $N$ its matrix $M$ is positive definite, and $M = LL^{\mathsf T}$ with a triangular matrix $L$. The matrix $L^{-1}(MK')L^{-\mathsf T}$ has the eigenvalues of the matrix $K'$. It is symmetric up to the error of the rule, and the program takes its symmetric part. The condition on the capacity costs nothing, since $K$ does not change when the curve is made smaller.

```go file=examples/N24/layers/spectrum.go region=spectrum
// Spectrum returns the eigenvalues of the discretized Neumann-Poincare
// operator, in rising order. The capacity of the curve must be less than 1.
// Then for many nodes the matrix m of S_0 is positive definite, m = l l^T. The
// matrix l^{-1} (S_0 K') l^{-T} has the eigenvalues of K'. It is symmetric up
// to the error of the rule, and jacobi takes its symmetric part.
func (q Nodes) Spectrum() []float64 {
    m := q.LogMatrix()
    n := len(m)
    b := make([][]float64, n)
    for i := range b {
        b[i] = make([]float64, n)
        for j := range b[i] {
            for k := range n {
                b[i][j] += m[i][k] * q.Speed[k] * q.Kernel(j, k) * q.W[j] / q.Speed[j]
            }
        }
    }
    l := cholesky(m)
    forward(l, b)
    b = transpose(b)
    forward(l, b)
    return jacobi(b)
}
```

For the star with $r = 1 + .3 \cos 5\theta$ the program finds $-\frac12$, two double eigenvalues $\pm .2863$ and two double eigenvalues $\pm .2433$, then the double eigenvalues $\pm .0749$, the simple ones $\pm .0693$ and the double ones $\pm .0644$. The numbers come in pairs $\pm\lambda$, as for the ellipse.

## Neumann's series

If $\Omega$ is convex, then for $x, y \in \Gamma$ the vector $x - y$ points to the inner side of the tangent line at $y$, so $k(x, y) \le 0$. The kernel $-2k(x, y)$ is not negative, and its integral over $y$ is 1. So $-2K\varphi$ is an average of the values of $\varphi$. Carl Neumann saw this, and he solved the Dirichlet problem by averages of averages. The equation $\varphi = 2K\varphi - 2f$ suggests the series $\varphi = -2 \sum_j (2K)^j f$. But $2K$ has the eigenvalue $-1$ with constant eigenfunctions, and for $f = 1$ the terms are $-2, +2, -2, \dots$. So we take a constant out of $f$ first. The right constant is
$$ m(f) = \int_\Gamma f \psi_0 \, ds , $$ {#eq:layr-mean}
the value at infinity of the bounded solution outside (@thm:layr-exterior).

::: theorem thm:layr-neumann-series (Neumann's series) {lean="none: the library has no layer potentials"}
Let $q_\Gamma$ be the largest value of $2|\lambda|$ over the eigenvalues $\lambda \ne -\frac12$ of $K$, or 0 if there is no such $\lambda$. Then $q_\Gamma < 1$. For $f \in C(\Gamma)$ the solution of $(K - \frac12)\varphi = f$ is
$$ \varphi = - m(f) - 2 \sum_{j = 0}^\infty (2K)^j \big( f - m(f) \big) . $$ {#eq:layr-neumann-series}
For each $\rho$ with $q_\Gamma < \rho < 1$ there is a number $A$ such that the error of the sum up to $j = J$ is at most $A \rho^J \lVert f \rVert$ on $\Gamma$, for all $f$ and $J$.
:::

::: proof
By part 1 of @thm:layr-spectrum all eigenvalues $\lambda \ne -\frac12$ satisfy $2|\lambda| < 1$. By @thm:fred-spectrum only finitely many satisfy $2|\lambda| \ge \varepsilon$ for a given $\varepsilon > 0$. So there is a largest value $q_\Gamma$, and it is less than 1.

Let $X_0 = \{ h \in C(\Gamma) : m(h) = 0 \}$. This is a closed subspace of $C(\Gamma)$. By @eq:layr-pairing
$$ m(Kh) = \int_\Gamma (Kh) \, \psi_0 \, ds = \int_\Gamma h \, K'\psi_0 \, ds = - \tfrac12 \, m(h) , $$
so $K$ maps $X_0$ into itself. Let $T$ be the restriction of $2K$ to $X_0$. It is a compact operator on the Banach space $X_0$. By @thm:fred-spectrum each $z \ne 0$ in its spectrum is an eigenvalue of $T$, so $\frac z2$ is an eigenvalue of $K$ with an eigenfunction in $X_0$. It is not $-\frac12$, since the eigenfunctions of $-\frac12$ are the constants, and $m(1) = 1$. So the spectral radius of $T$ is at most $q_\Gamma$. By Gelfand's formula (@thm:sptr-gelfand) $\lVert T^j \rVert \le A_1 \rho^j$ for all $j$, with some number $A_1$.

Now let $h = f - m(f)$. Then $h \in X_0$, and the series $\varphi_0 = -2 \sum_{j \ge 0} T^j h$ converges in $X_0$. It satisfies $\varphi_0 - T\varphi_0 = -2h$, so $(K - \frac12)\varphi_0 = h$. And $(K - \frac12)(-m(f)) = m(f)$. So $\varphi = \varphi_0 - m(f)$ solves $(K - \frac12)\varphi = f$. The rest of the series after $j = J$ is at most $2 A_1 \sum_{j > J} \rho^j \lVert h \rVert$, and $\lVert h \rVert \le (1 + \int_\Gamma \psi_0 \, ds) \lVert f \rVert = 2 \lVert f \rVert$.
:::

::: example ex:layr-neumann-series (Neumann's series on the ellipse)
Let $f = e^{x_1} \cos x_2$ on the ellipse with the half axes 2 and 1. The equilibrium density has $\psi_0 \, ds = \frac{dt}{2\pi}$, so $m(f)$ is the mean of $f(\gamma(t))$ over a period, and $m(f) = 1.902910$. The table has the largest error of the sum up to $j = J$ at the nodes.

| $J$ | 0 | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| error | 1.80 | .512 | .162 | .0532 | .0176 | .00587 | $2.4 \cdot 10^{-5}$ | $4.1 \cdot 10^{-10}$ |

Each step divides the error by almost 3. This agrees with $q_\Gamma = 2 \cdot \frac16 = \frac13$. If we do not take $m(f)$ out, then the iteration $\varphi_{j+1} = 2K\varphi_j - 2f$ from $\varphi_0 = 0$ has the errors 3.70, 2.42, 2.07, 1.96, 1.92, 1.91 for $j = 1, \dots, 6$. They tend to $m(f)$ and not to 0, because the iteration goes to and fro between $\varphi + m(f)$ and $\varphi - m(f)$.
:::

The constant $m(f)$ has appeared in @sec:layr-neumann. For a density $\psi$ with the total charge 0 we have $m(S_0\psi) = \int_\Gamma (S_0\psi) \, \psi_0 \, ds = \int_\Gamma \psi \, (S_0\psi_0) \, ds = V \int_\Gamma \psi \, ds = 0$. So of all solutions of the inner Neumann problem $S_0\psi$ is the one with $m = 0$. This is why the program found $e^{x_1} \cos x_2 - 1.90291$ there.

::: check chk:layr-neumann-poincare
1. An ellipse has the half axes 3 and 1. Which are the three eigenvalues of $K$ with the largest modulus? By which factor does the error in Neumann's series fall in each step?
2. Let $\Gamma$ be a circle. How many terms of the series @eq:layr-neumann-series are not 0? Compare with @ex:layr-disc-poisson.
3. Where does the proof of part 1 of @thm:layr-spectrum use that the total charge of $\psi$ is 0?
:::
