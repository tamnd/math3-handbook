---
title: The spectral radius
---

In A2 the [[spectral-radius|spectral radius]] $\rho(A)$ of a complex matrix is the largest modulus of its eigenvalues, and Gelfand's formula computes it as the limit of $\lVert A^k \rVert^{1/k}$ (@thm:man-gelfand). This section extends the formula to a bounded operator $T$ on a complex Banach space $X \ne \{0\}$. By @thm:sptr-closed-bounded and @thm:sptr-nonempty, $\sigma(T)$ is compact and not empty. So the spectral radius of $T$,
$$ r(T) = \max \{ |z| : z \in \sigma(T) \} , $$
exists, and $r(T) \le \lVert T \rVert$. We write $r(T)$, since the proof below uses the letter $\rho$ for a radius.

## Polynomials in an operator

For a polynomial $p(z) = c_0 + c_1 z + \dots + c_d z^d$ with complex coefficients, let $p(T) = c_0 I + c_1 T + \dots + c_d T^d$. The spectrum of $p(T)$ is found from that of $T$.

::: proposition prop:sptr-polynomial-mapping (Polynomials and the spectrum)
For each polynomial $p$ with complex coefficients,
$$ \sigma(p(T)) = p(\sigma(T)) = \{ p(z) : z \in \sigma(T) \} . $$
:::

::: proof
If $p$ is a constant $c$, then $p(T) = c I$, and both sides are $\{c\}$, since $\sigma(T)$ is not empty. Let $p$ have the degree $d \ge 1$, and fix $w \in \mathbb{C}$. Factor $p(z) - w = c (z - z_1) \cdots (z - z_d)$ with $c \ne 0$. Then
$$ p(T) - w = c \, (T - z_1) \cdots (T - z_d) , $$
and the factors commute. If no $z_j$ lies in $\sigma(T)$, each factor has a bounded inverse, and so has the product. Then $w \notin \sigma(p(T))$.

Now let $z_j \in \sigma(T)$ for some $j$, and suppose that $p(T) - w$ has a bounded inverse $B$. Write $p(T) - w = (T - z_j) C = C (T - z_j)$, where $C$ is $c$ times the product of the other factors. Then $(T - z_j)(C B) = I$ and $(B C)(T - z_j) = I$. So $T - z_j$ has a left and a right inverse. They are equal, and $T - z_j$ has the bounded inverse $C B$, against $z_j \in \sigma(T)$. So $w \in \sigma(p(T))$ exactly when $p(z_j) = w$ for some $z_j \in \sigma(T)$.
:::

::: lean prop:sptr-polynomial-mapping
:::

This is the **spectral mapping theorem** for polynomials. For example, $\sigma(T^n) = \{ z^n : z \in \sigma(T) \}$. Since $\sigma(T^n)$ lies in the disc of radius $\lVert T^n \rVert$, each $z \in \sigma(T)$ has $|z|^n \le \lVert T^n \rVert$.

## Gelfand's formula

::: theorem thm:sptr-gelfand (Gelfand's formula)
Let $X \ne \{0\}$ be a complex Banach space, and let $T \in B(X)$. Then
$$ r(T) = \lim_{n \to \infty} \lVert T^n \rVert^{1/n} = \inf_{n \ge 1} \lVert T^n \rVert^{1/n} . $$
:::

::: proof
By the remark above, $r(T) \le \lVert T^n \rVert^{1/n}$ for each $n \ge 1$. So $r(T) \le \inf_n \lVert T^n \rVert^{1/n} \le \liminf_n \lVert T^n \rVert^{1/n}$. It remains to show that $\limsup_n \lVert T^n \rVert^{1/n} \le \rho$ for each $\rho > r(T)$.

Fix $x \in X$, $f \in X^*$ and $n \ge 0$. The resolvent set contains the open set $\Omega = \{ z : |z| > r(T) \}$. On $\Omega$ let $h(z) = z^{n+1} f(R(z) x)$. By @lem:sptr-cauchy-riemann and the product rule, $h$ satisfies the Cauchy-Riemann equations on $\Omega$. Let $r > \lVert T \rVert$ and $r > \rho$. For $|z| = r$, @eq:sptr-neumann gives the series
$$ h(z) = \sum_{k=0}^{\infty} f(T^k x) \, z^{n-k} , $$
which converges uniformly on the circle, since $|f(T^k x)| \le \lVert f \rVert \lVert T \rVert^k \lVert x \rVert$. The mean of $z^{n-k}$ on the circle is $1$ for $k = n$ and $0$ for $k \ne n$. So the mean of $h$ on the circle of radius $r$ is $f(T^n x)$.

By part 2 of @lem:sptr-cauchy-riemann, the mean of $h$ on the circle of radius $\rho$ is also $f(T^n x)$. The resolvent is continuous on this circle, so $C_\rho = \max_{|z| = \rho} \lVert R(z) \rVert$ is finite. Thus
$$ |f(T^n x)| \le \rho^{n+1} \max_{|z| = \rho} |f(R(z) x)| \le C_\rho \, \rho^{n+1} \lVert f \rVert \lVert x \rVert . $$
Take the largest value over the $f$ with $\lVert f \rVert \le 1$. By the complex form of @cor:hahn-separates-points (@exr:hahn-complex-real) it is $\lVert T^n x \rVert$, so $\lVert T^n \rVert \le C_\rho \rho^{n+1}$. Then $\lVert T^n \rVert^{1/n} \le (C_\rho \rho)^{1/n} \rho \to \rho$.
:::

::: lean thm:sptr-gelfand
:::

This is the **spectral radius formula** of Gelfand. For a matrix it is @thm:man-gelfand, and this keeps the promise of A2, Section 14.6.

## The shift and the Volterra operator

The right shift keeps the norm, so $\lVert S^n \rVert = 1$ for each $n$, and $r(S) = 1$. This agrees with $\sigma(S) = \overline{\mathbb{D}}$ (@prop:sptr-shift).

::: proposition prop:sptr-volterra (The spectrum of $V$)
The Volterra operator $V$ on $L^2[0, 1]$ has no eigenvalues, and $\sigma(V) = \sigma_c(V) = \{0\}$. So $r(V) = 0$.
:::

::: proof
By @prop:bop-volterra-powers, $\lVert V^n \rVert \le 1/n!$, and $(1/n!)^{1/n} \to 0$. By @thm:sptr-gelfand, $r(V) = 0$, so $\sigma(V) \subseteq \{0\}$. By @thm:sptr-nonempty, $\sigma(V) = \{0\}$. @ex:sptr-volterra-no-eigenvalue shows that $V$ has no eigenvalue. Its range is dense and not all of $L^2[0, 1]$, by @prop:bop-volterra-range. So $0 \in \sigma_c(V)$.
:::

::: lean prop:sptr-volterra
:::

This keeps the promise of Chapter 3: the limit of $\lVert V^n \rVert^{1/n}$ is the spectral radius of $V$, and the spectrum of $V$ is $\{0\}$. @fig:sptr-gelfand compares the estimates $\lVert V^n \rVert^{1/n}$ with $\lVert S^n \rVert^{1/n} = 1$. Each $z \ne 0$ is in the resolvent set of $V$. So the equation $(z - V) f = g$ has exactly one solution $f \in L^2[0, 1]$ for each $g$, as @thm:bop-volterra-inverse found with $z = 1/\lambda$.

::: figure fig:sptr-gelfand {fig=n7-sptr-gelfand width=0.75}
The estimates $\lVert V^n \rVert^{1/n}$ for $n = 1, \dots, 20$ (dots), computed from a discretized $V$, with the bound $(1/n!)^{1/n}$ of @prop:bop-volterra-powers (line), and the constant estimates $\lVert S^n \rVert^{1/n} = 1$ of the right shift (circles). The estimates for $V$ fall towards $r(V) = 0$, and the first one is $\lVert V \rVert = 2/\pi$.
:::

## Estimates from the powers

The formula gives a method to estimate the spectral radius of a matrix from the norms of its powers.

::: algorithm alg:sptr-radius (Estimates of the spectral radius)
1. given a complex $m \times m$ matrix $A$ and a number $N$ of powers
2. set $P = A$
3. for $n = 1, \dots, N$: return $e_n = \lVert P \rVert^{1/n}$, with the norm of @alg:sptr-resolvent, and replace $P$ by $P A$
:::

```go file=examples/N7/spectrum/spectrum.go region=radius
e := make([]float64, nmax)
p := a
for n := 1; n <= nmax; n++ {
    e[n-1] = math.Pow(Norm(p), 1/float64(n))
    p = Mul(p, a)
}
```

For $A = \begin{pmatrix} 1/2 & 1 \\ 0 & 1/2 \end{pmatrix}$ the spectral radius is $\frac12$. The estimates are $e_{10} \approx 0.675$, $e_{100} \approx 0.527$ and $e_{400} \approx 0.508$. They decrease slowly, since $A^n$ has the entry $n \, 2^{1-n}$ above the diagonal, and $n^{1/n} \to 1$ slowly.

::: check chk:sptr-radius
1. Find $\sigma(T^2 + T)$ for the right shift $T = S$, and for $T = M$.
2. Let $T$ be nilpotent, $T^m = 0$ for some $m$. Find $\sigma(T)$.
3. Find $r(2 S^*)$ and $r(M)$ from the formula, and compare with the spectra of Section 8.3.
:::
