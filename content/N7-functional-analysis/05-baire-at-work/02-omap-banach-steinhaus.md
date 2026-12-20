---
title: The Banach-Steinhaus theorem
---

Many methods of analysis approximate an operator $T$ by simpler operators $T_n$: partial sums of a series, quadrature rules for an integral, finite matrices for an integral operator. The method works when $T_n x \to T x$ for each $x$. This section shows that the norms of the $T_n$ decide it.

::: definition def:omap-strong-convergence (Strong convergence)
Let $X$ and $Y$ be normed spaces, and let $T_n, T \in B(X, Y)$. The sequence $(T_n)$ converges strongly to $T$ if $T_n x \to T x$ for each $x \in X$. It converges in norm to $T$ if $\lVert T_n - T \rVert \to 0$.
:::

Convergence in norm gives strong convergence, since $\lVert T_n x - T x \rVert \le \lVert T_n - T \rVert \lVert x \rVert$. The converse is false. Let $L$ be the left shift $(x_1, x_2, \ldots) \mapsto (x_2, x_3, \ldots)$ on $\ell^2$. Then $\lVert L^n x \rVert^2 = \sum_{k > n} x_k^2 \to 0$ for each $x$, so $L^n \to 0$ strongly. But $L^n e_{n+1} = e_1$, so $\lVert L^n \rVert = 1$ for each $n$.

::: theorem thm:omap-banach-steinhaus (Banach-Steinhaus theorem)
Let $X$ and $Y$ be Banach spaces, and let $T_n \in B(X, Y)$. These two conditions are equivalent.

1. The sequence $T_n x$ converges for each $x \in X$.
2. $\sup_n \lVert T_n \rVert < \infty$, and $T_n x$ converges for each $x$ in a dense subset $D$ of $X$.

If they hold, then $T x = \lim_n T_n x$ defines an operator $T \in B(X, Y)$ with $\lVert T \rVert \le \liminf_n \lVert T_n \rVert$, and $T_n \to T$ strongly.
:::

::: proof
If condition 1 holds, the sequence $(T_n x)$ is bounded for each $x$, and @thm:baire-uniform-boundedness bounds the norms. Condition 2 follows with $D = X$.

Let condition 2 hold with $C = \sup_n \lVert T_n \rVert$. Let $x \in X$ and $\varepsilon > 0$, and choose $d \in D$ with $\lVert x - d \rVert < \varepsilon$. Then
$$ \lVert T_n x - T_m x \rVert \le \lVert T_n (x - d) \rVert + \lVert T_n d - T_m d \rVert + \lVert T_m (d - x) \rVert \le 2 C \varepsilon + \lVert T_n d - T_m d \rVert . $$
The last term is less than $\varepsilon$ for large $m$ and $n$. So $(T_n x)$ is a Cauchy sequence, and it converges since $Y$ is complete. The limit $T$ is linear, and $\lVert T x \rVert = \lim_n \lVert T_n x \rVert \le \liminf_n \lVert T_n \rVert \, \lVert x \rVert$.
:::

The inequality for $\lVert T \rVert$ can be strict: the powers $L^n$ of the left shift have norm $1$ and the limit $0$. The proof of 2 from 1 uses the completeness of $X$, and the proof of 1 from 2 uses the completeness of $Y$. In condition 2 the set $D$ can be replaced by a set whose linear span is dense, since the set of the $x$ for which $T_n x$ converges is a subspace. This is the form of the theorem that Banach and Steinhaus proved in 1927, and it is the **Banach-Steinhaus theorem**.

## Fourier partial sums

Let $C_{2\pi}$ be the Banach space of the continuous functions $f$ on $[-\pi, \pi]$ with $f(-\pi) = f(\pi)$, with the max norm, and let $S_n f$ be the $n$th partial sum of the Fourier series of $f$. N3 showed that $f \mapsto S_n f(0)$ has the norm $L_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} |D_n|$ (@prop:baire-lebesgue-constants). A translation of $f$ moves the point $0$ to any other point, so $\lVert S_n \rVert = L_n$ as an operator on $C_{2\pi}$. The partial sums converge on the trigonometric polynomials, which are dense by @cor:sw-trigonometric. But $L_n \ge \frac{4}{\pi^2} \log(n + 1)$ by @eq:baire-lebesgue-constants. So by @thm:omap-banach-steinhaus, $S_n f$ does not converge uniformly for some $f \in C_{2\pi}$. The next algorithm computes $L_n$.

::: algorithm alg:omap-lebesgue (Lebesgue constants)
1. given $n \ge 1$ and an even number $m$ of steps
2. the zeros $t_j = 2 \pi j / (2n + 1)$ of $D_n(t) = \sin((n + \frac12) t) / \sin \frac{t}{2}$ cut $[0, \pi]$ into pieces where $D_n$ has one sign
3. integrate $|D_n|$ over each piece by Simpson's rule with $m$ steps
4. return the sum of the integrals divided by $\pi$
:::

```go file=examples/N7/baire/baire.go region=lebesgue
total := 0.0
for j := 0; j <= n; j++ {
    a := 2 * math.Pi * float64(j) / float64(2*n+1)
    b := math.Min(2*math.Pi*float64(j+1)/float64(2*n+1), math.Pi)
    h := (b - a) / float64(m)
    s := math.Abs(dirichlet(n, a)) + math.Abs(dirichlet(n, b))
    for i := 1; i < m; i++ {
        c := 2.0
        if i%2 == 1 {
            c = 4
        }
        s += c * math.Abs(dirichlet(n, a+float64(i)*h))
    }
    total += s * h / 3
}
return total / math.Pi
```

It gives $L_{10} = 2.2234$, $L_{100} = 3.1388$ and $L_{1000} = 4.0702$. The constants grow like $\frac{4}{\pi^2} \log n$. They grow slowly, but without bound.

Averages of the partial sums behave better. By @eq:baire-dirichlet-kernel and a translation, $S_k f(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x - t) D_k(t) \, dt$. The Fejér means $\sigma_n f = (S_0 f + \dots + S_n f)/(n + 1)$ have the same form with the kernel $K_n = (D_0 + \dots + D_n)/(n + 1)$. The identity $2 \sin \frac{t}{2} \sin (k + \frac12) t = \cos k t - \cos (k + 1) t$ makes the sum telescope, and
$$ K_n(t) = \frac{1}{n + 1} \, \frac{\sin^2 \big( (n + 1) t / 2 \big)}{\sin^2 (t/2)} \ge 0 . $$
Since $K_n \ge 0$ and $\frac{1}{2\pi} \int_{-\pi}^{\pi} K_n = 1$, we get $\lVert \sigma_n \rVert = 1$. On the trigonometric polynomials the means converge, since $\sigma_n \cos k x = \big( 1 - \frac{k}{n + 1} \big) \cos k x$ for $k \le n$, and the same holds for $\sin k x$. So by @thm:omap-banach-steinhaus, $\sigma_n f \to f$ uniformly for each $f \in C_{2\pi}$. This is Fejér's theorem. The partial sums fail because their norms grow, and the means succeed because their norms stay at $1$. @fig:omap-kernels compares the two kernels.

::: figure fig:omap-kernels {fig=n7-omap-kernels width=0.95}
The Dirichlet kernel $D_8$ (left) and the Fejér kernel $K_8$ (right) on the same scale. The negative waves of $D_n$ make the mean of $|D_n|$ grow with $n$. The kernel $K_n$ is positive, so the mean of $|K_n|$ is $1$.
:::

## Quadrature rules

A quadrature rule replaces $\int_0^1 f$ by a sum $Q f = \sum_{j=0}^{m} w_j f(x_j)$, with nodes $x_0 < \dots < x_m$ in $[0, 1]$ and real weights $w_j$. A sequence of rules $Q_n$, with $m_n + 1$ nodes $x_{n, j}$ and weights $w_{n, j}$, converges if $Q_n f \to \int_0^1 f$ for each $f \in C[0, 1]$.

::: proposition prop:omap-quadrature (Pólya's theorem)
The rules $Q_n$ converge if and only if

1. $\sup_n \sum_j |w_{n, j}| < \infty$, and
2. $Q_n p \to \int_0^1 p$ for each polynomial $p$.
:::

::: proof
The rule $Q_n$ is a functional on $C[0, 1]$ with $|Q_n f| \le \sum_j |w_{n, j}| \, \lVert f \rVert_\infty$. Let $f$ be the piecewise linear function with $f(x_{n, j}) = \operatorname{sign} w_{n, j}$, constant on $[0, x_{n, 0}]$ and on $[x_{n, m_n}, 1]$. Then $\lVert f \rVert_\infty \le 1$ and $Q_n f = \sum_j |w_{n, j}|$. So $\lVert Q_n \rVert = \sum_j |w_{n, j}|$. The polynomials are dense in $C[0, 1]$ by @thm:sw-weierstrass, and @thm:omap-banach-steinhaus with $Y = \mathbb{R}$ and $T f = \int_0^1 f$ gives the result.
:::

If the weights are positive and $Q_n 1 = 1$, then $\sum_j |w_{n, j}| = Q_n 1 = 1$, and condition 1 holds. The Gauss rules have positive weights, and the rule with $n$ nodes is exact for the polynomials of degree less than $2n$ (@exr:omap-polya-1933). So the Gauss rules converge for each continuous $f$. The closed Newton-Cotes rule with $n + 1$ nodes uses the equally spaced nodes $j/n$, and it is exact for the polynomials of degree at most $n$. So it satisfies condition 2. Its weights come from the next algorithm.

::: algorithm alg:omap-weights (Newton-Cotes weights)
1. given $n \ge 1$
2. for each $j = 0, \dots, n$, multiply out the Lagrange polynomial $\ell_j(x) = \prod_{i \ne j} (n x - i)/(j - i)$ with exact fractions
3. return $w_j = \int_0^1 \ell_j$, from $\int_0^1 x^k = 1/(k + 1)$
:::

```go file=examples/N7/baire/baire.go region=weights
w := make([]*big.Rat, n+1)
for j := 0; j <= n; j++ {
    // the coefficients of the Lagrange polynomial, lowest degree first
    p := []*big.Rat{big.NewRat(1, 1)}
    for i := 0; i <= n; i++ {
        if i == j {
            continue
        }
        // multiply by (x - i/n) / (j/n - i/n) = (n x - i) / (j - i)
        q := make([]*big.Rat, len(p)+1)
        for k := range q {
            q[k] = new(big.Rat)
        }
        d := big.NewRat(1, int64(j-i))
        for k, c := range p {
            t := new(big.Rat).Mul(c, d)
            q[k+1].Add(q[k+1], new(big.Rat).Mul(t, big.NewRat(int64(n), 1)))
            q[k].Sub(q[k], new(big.Rat).Mul(t, big.NewRat(int64(i), 1)))
        }
        p = q
    }
    // integrate over [0, 1]: x^k gives 1/(k + 1)
    w[j] = new(big.Rat)
    for k, c := range p {
        w[j].Add(w[j], new(big.Rat).Mul(c, big.NewRat(1, int64(k+1))))
    }
}
return w
```

For $n \le 12$ the weights are negative exactly for $n = 8$ and $n \ge 10$. With $9$ nodes the middle weight is $-\frac{454}{2835}$, as @fig:omap-quadrature shows. The sums $\sum_j |w_j|$ are $1.4512$ for $n = 8$, $3.0648$ for $n = 10$, $7.5317$ for $n = 12$, $58.46$ for $n = 16$, $544.18$ for $n = 20$ and $5626.4$ for $n = 24$. Pólya proved that the Newton-Cotes rules do not converge for some continuous $f$, although they are exact for more and more polynomials [@polya1933]. By @prop:omap-quadrature this means that the sums $\sum_j |w_{n, j}|$ are not bounded, as the numbers above suggest.

::: figure fig:omap-quadrature {fig=n7-omap-quadrature width=0.95}
The weights of the closed Newton-Cotes rules (solid) with $9$ and $11$ nodes on $[0, 1]$, and of the Gauss rules (dashed) with the same numbers of nodes. The Newton-Cotes weights change sign, and their absolute values grow. The Gauss weights are positive.
:::

## Weakly bounded sets and bilinear maps

The principle also applies to families that are not sequences of operators. A set $A$ in a normed space $X$ is weakly bounded if $\sup_{x \in A} |f(x)| < \infty$ for each $f \in X^*$.

::: proposition prop:omap-weakly-bounded (Weakly bounded sets are bounded)
Let $X$ be a normed space. Each weakly bounded set $A \subseteq X$ is bounded.
:::

::: proof
Let $J \colon X \to X^{**}$ be the canonical embedding (@def:hahn-bidual). Each $J x$ is a bounded functional on the dual $X^*$, which is a Banach space by @prop:bop-dual-complete. For each $f \in X^*$, $\sup_{x \in A} |(J x)(f)| = \sup_{x \in A} |f(x)| < \infty$. So @thm:baire-uniform-boundedness on $X^*$ gives $\sup_{x \in A} \lVert J x \rVert < \infty$. By @prop:hahn-bidual-isometry, $\lVert J x \rVert = \lVert x \rVert$.
:::

The space $X$ need not be complete, since the Baire argument takes place in $X^*$. The norming functionals of @thm:hahn-norming enter through the equation $\lVert J x \rVert = \lVert x \rVert$. In particular, a sequence $(x_n)$ such that $f(x_n)$ converges for each $f \in X^*$ is bounded. For example, the unit vectors $e_n$ of $\ell^2$ have $f(e_n) \to 0$ for each $f \in (\ell^2)^*$, since $f(e_n) = \langle y, e_n \rangle = y_n$ for some $y \in \ell^2$ by @thm:hilb-riesz-frechet. They are bounded, as the proposition says, but no subsequence converges in norm, since $\lVert e_n - e_m \rVert = \sqrt2$ for $n \ne m$.

::: proposition prop:omap-bilinear (Separately continuous bilinear maps)
Let $X$ be a Banach space, let $Y$ and $Z$ be normed spaces, and let $B \colon X \times Y \to Z$ be bilinear. Let $x \mapsto B(x, y)$ be bounded for each $y$, and $y \mapsto B(x, y)$ be bounded for each $x$. Then there is a constant $C$ with $\lVert B(x, y) \rVert \le C \lVert x \rVert \lVert y \rVert$, and $B$ is continuous.
:::

::: proof
For $\lVert y \rVert \le 1$ let $T_y x = B(x, y)$. For a fixed $x$, $\lVert T_y x \rVert \le \lVert B(x, \cdot) \rVert$ for all these $y$. By @thm:baire-uniform-boundedness, $C = \sup_{\lVert y \rVert \le 1} \lVert T_y \rVert$ is finite. So $\lVert B(x, y) \rVert \le C \lVert x \rVert$ for $\lVert y \rVert \le 1$, and the bound follows by scaling. Then $B(x, y) - B(x_0, y_0) = B(x - x_0, y) + B(x_0, y - y_0)$ tends to $0$ as $(x, y) \to (x_0, y_0)$.
:::

::: check chk:omap-banach-steinhaus
1. On $\ell^2$ let $T_n x = x_n e_1$. Does $T_n$ converge strongly? In norm?
2. A sequence of rules has $Q_n 1 = 1$, $\sum_j |w_{n, j}| \le 3$, and $Q_n$ is exact for the polynomials of degree at most $n$. Does it converge for each continuous $f$?
3. Where does the proof of @prop:omap-weakly-bounded use that $X^*$ is complete?
:::
