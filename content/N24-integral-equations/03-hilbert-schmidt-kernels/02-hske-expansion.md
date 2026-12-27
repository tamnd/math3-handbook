---
title: Expansions
---

This section writes the expansions of N7 for kernels. In the whole chapter $I$ and $J$ are bounded closed intervals, $y$ is in $I$ and $x$ is in $J$. The operator $K \colon L^2(I) \to L^2(J)$ has the kernel $k \in L^2(J \times I)$. The scalar product $\langle f, g \rangle = \int \overline{f} g$ is linear in the second place, as in N7. So the adjoint $K^* \colon L^2(J) \to L^2(I)$ is $(K^* g)(y) = \int_J \overline{k(x, y)} \, g(x) \, dx$.

By @thm:cst-hilbert-schmidt-kernel such operators are exactly the Hilbert-Schmidt operators, and $\lVert K \rVert_{\mathrm{HS}} = \lVert k \rVert$. N7 states this for $I = J = [0, 1]$. The general case follows, since $f \mapsto \sqrt{|I|} \, f(a + |I| t)$ is a unitary map from $L^2(I)$ to $L^2[0, 1]$ for $I = [a, a + |I|]$. So $K$ is compact and has singular values $s_1 \ge s_2 \ge \cdots > 0$. There can be finitely many of them, and $s_n \to 0$ if there are infinitely many. Let $e_n \in L^2(I)$ be the orthonormal functions with $K^* K e_n = s_n^2 e_n$, and let $\tilde e_n = K e_n / s_n \in L^2(J)$. The Schmidt expansion (@thm:cst-schmidt) says that
$$ K f = \sum_n s_n \, \langle e_n, f \rangle \, \tilde e_n , \qquad K e_n = s_n \tilde e_n , \qquad K^* \tilde e_n = s_n e_n . $$ {#eq:hske-schmidt-operator}

::: proposition prop:hske-kernel-expansion (Singular value expansion) {lean="none: the library has no integral operators with a kernel in L2 and no Schmidt expansion"}
Let $k \in L^2(J \times I)$, and let $s_n$, $e_n$ and $\tilde e_n$ be as above.

1. In $L^2(J \times I)$,
$$ k(x, y) = \sum_n s_n \, \tilde e_n(x) \, \overline{e_n(y)} , \qquad \lVert k \rVert^2 = \sum_n s_n^2 , \qquad \Big\lVert k - \sum_{n \le N} s_n \tilde e_n \overline{e_n} \Big\rVert^2 = \sum_{n > N} s_n^2 . $$ {#eq:hske-expansion}
2. Let $k = \sum_n t_n \, a_n(x) \, \overline{b_n(y)}$ in $L^2(J \times I)$ with orthonormal functions $a_n \in L^2(J)$, orthonormal functions $b_n \in L^2(I)$ and numbers $t_1 \ge t_2 \ge \cdots > 0$. Then $t_n = s_n$ for all $n$.
3. If $k$ is continuous, then all $e_n$ and $\tilde e_n$ can be taken continuous. For each $f \in L^2(I)$ the series $K f = \sum_n s_n \langle e_n, f \rangle \tilde e_n$ then converges absolutely and uniformly on $J$.
:::

::: proof
*Part 1.* The products $w_n(x, y) = \tilde e_n(x) \overline{e_n(y)}$ are orthonormal in $L^2(J \times I)$, by Fubini's theorem. By @prop:cst-hs-compact, $\sum s_n^2 = \lVert K \rVert_{\mathrm{HS}}^2 = \lVert k \rVert^2 < \infty$. So $h = \sum s_n w_n$ converges in $L^2(J \times I)$. Let $H$ be the operator with the kernel $h$. The operator with the kernel $w_n$ is $f \mapsto \langle e_n, f \rangle \tilde e_n$, and $\lVert H - \sum_{n \le N} s_n \langle e_n, \cdot \rangle \tilde e_n \rVert \le \lVert h - \sum_{n \le N} s_n w_n \rVert \to 0$. So $H f = \sum s_n \langle e_n, f \rangle \tilde e_n = K f$ for each $f$. Two kernels of the same operator are equal almost everywhere (@thm:cst-hilbert-schmidt-kernel), and so $k = h$. The other two formulas are Parseval's identity for the orthonormal $w_n$.

*Part 2.* As in part 1, $K f = \sum t_n \langle b_n, f \rangle a_n$ and $K^* g = \sum t_n \langle a_n, g \rangle b_n$. So $K^* K f = \sum t_n^2 \langle b_n, f \rangle b_n$. Thus $K^* K b_n = t_n^2 b_n$, and $K^* K f = 0$ for each $f$ that is orthogonal to all $b_n$. Such a self-adjoint operator has the nonzero eigenvalues $t_n^2$, counted with multiplicity, and no others.

*Part 3.* The function $k$ is uniformly continuous. By the Cauchy-Schwarz inequality
$$ |(K f)(x) - (K f)(x')| \le \Big( \int_I |k(x, y) - k(x', y)|^2 \, dy \Big)^{1/2} \lVert f \rVert , $$
so $K f$ is continuous for each $f \in L^2(I)$. The same holds for $K^*$. So $\tilde e_n = K e_n / s_n$ and $e_n = K^* \tilde e_n / s_n$ are equal almost everywhere to continuous functions, and we take these. For fixed $x$ the numbers $s_n \overline{\tilde e_n(x)} = \int_I \overline{k(x, y) e_n(y)} \, dy$ are the scalar products of $e_n$ with the function $y \mapsto \overline{k(x, y)}$. Bessel's inequality gives $\sum_n s_n^2 |\tilde e_n(x)|^2 \le \int_I |k(x, y)|^2 \, dy \le C^2$ with a constant $C$ for all $x$. So
$$ \sum_{n > N} |s_n \langle e_n, f \rangle \tilde e_n(x)| \le C \Big( \sum_{n > N} |\langle e_n, f \rangle|^2 \Big)^{1/2} , $$
and this tends to 0, uniformly in $x$. The sum of the series is a continuous function. It is equal to $K f$ in $L^2(J)$, so also at each point.
:::

The series @eq:hske-expansion is the **singular value expansion of a kernel**. Part 2 is useful, since it lets us read the singular values from a series that we know already.

If $I = J$ and $k$ is Hermitian, that is $k(x, y) = \overline{k(y, x)}$, then $K$ is self-adjoint. The spectral theorem (@thm:cst-spectral) gives orthonormal eigenfunctions $e_n$ with real eigenvalues $\mu_n \ne 0$. Then $s_n = |\mu_n|$ and $\tilde e_n = e_n$ or $-e_n$, with the sign of $\mu_n$, and the expansion is
$$ k(x, y) = \sum_n \mu_n \, e_n(x) \, \overline{e_n(y)} . $$ {#eq:hske-hermitian}
The series converges in $L^2$ of the square. For a continuous kernel without negative eigenvalues it converges also uniformly. This is Mercer's theorem (@thm:cst-mercer).

::: example ex:hske-one-product (The kernel $k(x, y) = x$)
Let $k(x, y) = x$ on $[0, 1]^2$. This is one product. The functions $e_1(y) = 1$ and $\tilde e_1(x) = \sqrt3 \, x$ have the norm 1, and
$$ x = \frac{1}{\sqrt3} \cdot \sqrt3 \, x \cdot 1 . $$
So by part 2 the only singular value is $s_1 = \frac{1}{\sqrt3} = 0.577$. The operator is $(K f)(x) = x \int_0^1 f(y) \, dy$, and an eigenfunction for an eigenvalue $\mu \ne 0$ is a multiple of $x$. Since $K$ maps the function $x$ to $\frac12 x$, the only nonzero eigenvalue is $\frac12$. For a kernel that is not Hermitian the two lists can be different.
:::

::: example ex:hske-min-expansion (Two kernels with sines and cosines)
The kernel $\min(x, y)$ has the expansion of @prop:cst-min-kernel, with $\omega_n = (n - \frac12) \pi$:
$$ \min(x, y) = \sum_{n=1}^\infty \frac{1}{\omega_n^2} \cdot \sqrt2 \sin(\omega_n x) \cdot \sqrt2 \sin(\omega_n y) . $$
@fig:hske-modes shows the first four eigenfunctions. At $x = y = 1$ all sines are $\pm 1$, and we find $\sum_{n \ge 1} \frac{1}{(2n - 1)^2} = \frac{\pi^2}{8}$.

The operator of integration, $(V f)(x) = \int_0^x f(y) \, dy$ on $L^2[0, 1]$, has the kernel $v(x, y) = 1$ for $y < x$ and $v(x, y) = 0$ for $y > x$. By @prop:cst-volterra-norm, $e_n = \sqrt2 \cos(\omega_n y)$ and $s_n = \frac{1}{\omega_n}$. Then $\tilde e_n = V e_n / s_n = \sqrt2 \sin(\omega_n x)$, and
$$ v(x, y) = \sum_{n=1}^\infty \frac{2}{\omega_n} \sin(\omega_n x) \cos(\omega_n y) \quad \text{in } L^2([0, 1]^2) . $$
The singular values are $0.6366$, $0.2122$, $0.1273$, $0.0909$ and so on. But $V$ has no eigenvalue at all (@ex:sptr-volterra-no-eigenvalue).
:::

::: figure fig:hske-modes {fig=n24-hske-modes width=0.72}
The first four eigenfunctions $\sqrt2 \sin((n - \frac12) \pi x)$ of the kernel $\min(x, y)$. The eigenfunction number $n$ has $n - 1$ zeros between 0 and 1.
:::

## How to compute them

::: algorithm alg:hske-singular (Singular values of a kernel)
**Input:** a continuous kernel $k$, a quadrature rule for $J$ with nodes $x_i$ and weights $w_i > 0$, and a rule for $I$ with nodes $y_j$ and weights $w'_j > 0$. There are at least as many nodes $x_i$ as $y_j$.

**Output:** approximate singular values $s_n$, and the values $\tilde e_n(x_i)$ and $e_n(y_j)$.

1. Form the matrix $A$ with the entries $a_{ij} = \sqrt{w_i} \, k(x_i, y_j) \sqrt{w'_j}$.
2. Find the singular values $s_n$ of $A$, with orthonormal vectors $\mathbf{u}_n$ and $\mathbf{v}_n$ such that $A \mathbf{v}_n = s_n \mathbf{u}_n$.
3. Put $\tilde e_n(x_i) = (\mathbf{u}_n)_i / \sqrt{w_i}$ and $e_n(y_j) = (\mathbf{v}_n)_j / \sqrt{w'_j}$.
:::

The square roots make the sums right: $\sum_j w'_j |e_n(y_j)|^2 = \sum_j |(\mathbf{v}_n)_j|^2 = 1$ is the rule for $\int_I |e_n|^2 = 1$. In the package `examples/N24/schmidt`, step 2 is done with rotations of pairs of columns.

```go file=examples/N24/schmidt/schmidt.go region=singular
a := make([][]float64, len(in.X)) // a[j] is column j
for j, y := range in.X {
    a[j] = make([]float64, len(out.X))
    for i, x := range out.X {
        a[j][i] = math.Sqrt(out.W[i]) * k(x, y) * math.Sqrt(in.W[j])
    }
}
left, s, right := SVD(a)
for n := range s {
    for i := range left[n] {
        left[n][i] /= math.Sqrt(out.W[i])
    }
    for j := range right[n] {
        right[n][j] /= math.Sqrt(in.W[j])
    }
}
```

For the midpoint rule with $n$ equal cells in each direction, $A$ is more than an approximation. Let $k_\square$ be the kernel that has on each cell of the square the value of $k$ at its centre. Then the singular values of $A$ are exactly those of the operator with the kernel $k_\square$, by part 2 of @prop:hske-kernel-expansion with step functions $a_n$ and $b_n$. In @sec:hske-schmidt we shall see that the error of each singular value is at most $\lVert k - k_\square \rVert$, and this tends to 0 for a continuous $k$. For $\min(x, y)$ and 10, 20, 40 and 80 cells the error of $s_1$ is $8.3 \cdot 10^{-4}$, $2.1 \cdot 10^{-4}$, $5.2 \cdot 10^{-5}$ and $1.3 \cdot 10^{-5}$. For the Gaussian kernel we used a Gauss rule with 30 nodes. Singular values below $10^{-15} s_1$ are only rounding errors.

## The equation of the second kind

For a Hermitian kernel the eigenfunctions solve $u - \lambda K u = g$. N7 has this for continuous kernels (@thm:cst-hilbert-schmidt-solution), and the proof for $k \in L^2(I \times I)$ is short. If $u$ is a solution, then the scalar product with $e_n$ gives $(1 - \lambda \mu_n) \langle e_n, u \rangle = \langle e_n, g \rangle$. If $\lambda \mu_n \ne 1$ for all $n$, we know $\langle e_n, u \rangle$, and $u = g + \lambda K u$ becomes
$$ u = g + \lambda \sum_n \frac{\mu_n}{1 - \lambda \mu_n} \, \langle e_n, g \rangle \, e_n . $$ {#eq:hske-second-kind}
Since $\mu_n \to 0$, the numbers $\frac{1}{1 - \lambda \mu_n}$ are bounded. So the series converges in $L^2(I)$, and a computation of its coefficients shows that $u$ is a solution. The operator $g \mapsto u - g$ is $\lambda$ times the integral operator with the kernel $\sum_n \frac{\mu_n}{1 - \lambda \mu_n} e_n(x) \overline{e_n(y)}$. If $\lambda \mu_m = 1$ for some $m$, then $g$ must be orthogonal to all $e_m$ with $\lambda \mu_m = 1$, and then the solution is not unique.

::: example ex:hske-resonance (A load near resonance)
Let $k = \min(x, y)$ and $g = 1$. A solution of $u - \lambda K u = 1$ satisfies $-u'' = \lambda u$ with $u(0) = 1$ and $u'(1) = 0$. So for $\lambda > 0$
$$ u(x) = \frac{\cos(\sqrt\lambda \, (1 - x))}{\cos \sqrt\lambda} , \qquad u(1) = \frac{1}{\cos \sqrt\lambda} . $$
This gives $u(1) = 1.8508$ for $\lambda = 1$, then $6.4126$ for $\lambda = 2$ and $46.293$ for $\lambda = 2.4$. The solution grows without a bound as $\lambda \to \frac{1}{\mu_1} = \frac{\pi^2}{4} = 2.4674$. There $\langle e_1, 1 \rangle = \int_0^1 \sqrt2 \sin(\frac\pi2 y) \, dy = \frac{2 \sqrt2}{\pi} \ne 0$, and the equation has no solution.
:::

## A string on springs

Eigenvalues of a differential equation are also eigenvalues of an integral operator. This gives bounds for them without a formula for the solutions.

::: proposition prop:hske-potential (Eigenvalues with a potential) {lean="none: the library has no eigenvalues of boundary value problems"}
Let $q \colon [0, 1] \to \mathbb{R}$ be continuous. The numbers $\lambda$ for which
$$ -u'' + q u = \lambda u , \qquad u(0) = u(1) = 0 , $$ {#eq:hske-potential}
has a solution $u \in C^2[0, 1]$ with $u \ne 0$ form a sequence $\lambda_1 < \lambda_2 < \cdots$ with $\lambda_n \to \infty$. For each $n$ the solutions form a space of dimension 1, and
$$ n^2 \pi^2 + \min q \le \lambda_n \le n^2 \pi^2 + \max q . $$ {#eq:hske-potential-bounds}
In particular $|\lambda_n - n^2 \pi^2| \le \max |q|$.
:::

::: proof
We make the operator $-u'' + qu$ positive by a shift of $q$, invert it, compare the inverse with the inverses for two constant potentials, and use the min-max principle.

*Step 1: a shift.* Let $p = q - \min q$ and $c = \max q - \min q$, so $0 \le p \le c$. Then $\lambda$ belongs to $q$ exactly when $\lambda - \min q$ belongs to $p$. So we must prove that the eigenvalues for $p$ are a sequence with $n^2 \pi^2 \le \lambda_n \le n^2 \pi^2 + c$.

*Step 2: the inverse.* Let $G$ be the operator on $L^2[0, 1]$ with the kernel $\min(x, y) - xy$, and let $D$ be the set of all $u \in C^1[0, 1]$ such that $u(0) = u(1) = 0$ and $u'$ is absolutely continuous with $u'' \in L^2[0, 1]$. For $f \in L^2[0, 1]$ and $u = G f$,
$$ u(x) = (1 - x) \int_0^x y f(y) \, dy + x \int_x^1 (1 - y) f(y) \, dy , \qquad u'(x) = - \int_0^x y f(y) \, dy + \int_x^1 (1 - y) f(y) \, dy , $$
so $u \in D$ and $-u'' = f$. If $u, \tilde u \in D$ have the same second derivative, then $u - \tilde u$ is affine with the value 0 at both ends, so it is 0. Thus $G$ is a bijection from $L^2[0, 1]$ to $D$, and its inverse is $u \mapsto -u''$.

For $u \in L^2[0, 1]$ and $f \in L^2[0, 1]$ the equation $u + G(pu) = G f$ means $u = G(f - pu)$. So it holds exactly when $u \in D$ and $-u'' + pu = f$. The operator $u \mapsto G(pu)$ is compact. If $u + G(pu) = 0$, then $-u'' + pu = 0$, and partial integration of $\bar u (-u'' + p u)$ gives $\int_0^1 (|u'|^2 + p |u|^2) = 0$. So $u' = 0$ and $u = 0$. By the Fredholm alternative (@thm:fred-alternative) $I + Gp$ has a bounded inverse, and $A_p = (I + G p)^{-1} G$ is compact. It is a bijection from $L^2[0, 1]$ to $D$, and $u = A_p f$ is the only $u \in D$ with $-u'' + pu = f$.

*Step 3: eigenvalues.* For $u, v \in D$ let
$$ Q_p(u, v) = \int_0^1 (\bar u' v' + p \bar u v) \, dx = \int_0^1 \overline{(-u'' + pu)} \, v \, dx = \int_0^1 \bar u \, (-v'' + pv) \, dx . $$
With $u = A_p f$ and $v = A_p g$ this says $\langle f, A_p g \rangle = Q_p(u, v) = \langle A_p f, g \rangle$. So $A_p$ is self-adjoint, and $\langle f, A_p f \rangle = Q_p(u, u) > 0$ for $f \ne 0$. By @thm:cst-spectral it has eigenvalues $\nu_1 \ge \nu_2 \ge \cdots > 0$, infinitely many since $A_p$ is injective, and $\nu_n \to 0$. The equation $A_p u = \nu u$ means that $u \in D$ and $-u'' + pu = \frac1\nu u$, and then $u'' = (p - \frac1\nu) u$ is continuous. By step 2, $\lambda = 0$ does not occur. So the numbers $\lambda$ for $p$ are the numbers $\frac{1}{\nu_n}$.

Let $u$ and $\tilde u$ be two nonzero solutions for the same $\lambda$. Some combination $w = \alpha u + \beta \tilde u$, with $\alpha$ and $\beta$ not both 0, has $w(0) = w'(0) = 0$. Then $w(x) = \int_0^x (x - t) (p(t) - \lambda) w(t) \, dt$, and $w = 0$ by the uniqueness for Volterra equations (@thm:cmap-volterra, for the real and the imaginary part). So each eigenspace has dimension 1, and all $\nu_n$ are different.

*Step 4: comparison.* Let $f \in L^2[0, 1]$, $u = A_p f$ and $v \in D$. Since $Q_p(u, v) = \langle f, v \rangle$ and $Q_p(u, u) = \langle f, A_p f \rangle$,
$$ 0 \le Q_p(v - u, v - u) = Q_p(v, v) - 2 \operatorname{Re} \langle f, v \rangle + \langle f, A_p f \rangle . $$
So $\langle f, A_p f \rangle$ is the largest value of $2 \operatorname{Re} \langle f, v \rangle - Q_p(v, v)$ for $v \in D$, and it is reached at $v = u$. The set $D$ does not depend on $p$. If we replace $p$ by the constant 0, then $Q_p(v, v)$ becomes smaller or stays, and if we replace it by $c$, it becomes larger or stays. Hence
$$ \langle f, A_c f \rangle \le \langle f, A_p f \rangle \le \langle f, A_0 f \rangle \qquad \text{for all } f \in L^2[0, 1] . $$
By the min-max principle (@thm:cst-min-max) $\nu_n(A_c) \le \nu_n(A_p) \le \nu_n(A_0)$. For the constant potential $c$ the solutions of $-u'' + cu = \lambda u$ with $u(0) = u(1) = 0$ are the multiples of $\sin n\pi x$, with $\lambda = n^2 \pi^2 + c$. So $\frac{1}{n^2 \pi^2 + c} \le \nu_n(A_p) \le \frac{1}{n^2 \pi^2}$, and this is the statement for $\lambda_n = \frac{1}{\nu_n}$.
:::

::: example ex:hske-potential (The potential $q(x) = 10x$)
The bounds say that $\lambda_n - n^2 \pi^2$ is between 0 and 10. The computed values are as follows.

| $n$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $\lambda_n$ | 14.7601 | 44.5109 | 93.8459 | 162.9256 | 251.7480 |
| $\lambda_n - n^2 \pi^2$ | 4.8905 | 5.0325 | 5.0195 | 5.0119 | 5.0079 |

The program writes $u = \sum_{m \le 60} c_m \sqrt2 \sin m \pi x$ and finds the eigenvalues of the matrix of $-u'' + 10 x u$ in this basis. The shifts are close to 5, the mean of $q$. The proposition gives only their size.
:::

::: check chk:hske-expansion
1. Let $k(x, y) = 1$ on $[0, 1]^2$. What is its singular value expansion?
2. A Hermitian kernel has the eigenvalue $-2$ with the normalized eigenfunction $e$. What are the matching $s$, $e_n$ and $\tilde e_n$?
3. Let $q = c$ be constant. Which of the bounds in @eq:hske-potential-bounds are equalities?
:::
