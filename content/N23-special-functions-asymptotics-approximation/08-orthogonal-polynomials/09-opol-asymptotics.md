---
title: Large degree, and computing
---

## Legendre polynomials of large degree

The proof of @prop:opol-legendre-spacing compared $\sqrt{\sin\theta} \; P_n(\cos\theta)$ with a sine function of the frequency $n + \frac12$. Now we find the amplitude and the phase. @fig:opol-legendre shows the result for the degree 20.

::: theorem thm:opol-legendre-asymptotic (Legendre polynomials of large degree) {lean="none: Mathlib has no asymptotic forms of the Legendre polynomials"}
Let $0 < \varepsilon < \frac\pi2$. There is a number $C$ that depends only on $\varepsilon$ such that for all $n \ge 1$ and all $\theta \in [\varepsilon, \pi - \varepsilon]$
$$ \Big| P_n(\cos\theta) - \sqrt{\frac{2}{\pi n \sin\theta}} \; \cos \Big( \big( n + \tfrac12 \big) \theta - \frac\pi4 \Big) \Big| \le \frac{C}{n^{3/2}} . $$ {#eq:opol-legendre-asymptotic}
:::

The integral of Laplace is an integral of the kind of @sec:sdpt-stationary, with end points that contribute. The theorems there have a fixed exponent, and here $\theta$ is a parameter. So we make the estimates by hand and see that they are uniform.

::: proof
*A new form of the integral.* In @prop:sdpt-legendre-integral we take $x = \cos\theta$ and $r = i \sin\theta$. With $v$ for the cosine in the integral,
$$ P_n(\cos\theta) = \frac1\pi \int_{-1}^1 \frac{(\cos\theta + i v \sin\theta)^n}{\sqrt{1 - v^2}} \, dv = \frac2\pi \operatorname{Re} \int_0^1 \frac{(\cos\theta + i v \sin\theta)^n}{\sqrt{1 - v^2}} \, dv , $$
since $-v$ gives the complex conjugate. We put $v = 1 - u$. Then $\cos\theta + iv\sin\theta = e^{i\theta} (1 - qu)$ with $q = i \sin\theta \, e^{-i\theta}$, and
$$ P_n(\cos\theta) = \frac2\pi \operatorname{Re} \big( e^{in\theta} A \big) , \qquad A = \int_0^1 \frac{(1 - qu)^n}{\sqrt{u (2 - u)}} \, du . $$ {#eq:opol-legendre-endpoint}
Here $|q| = \sin\theta \le 1$ and $\operatorname{Re} q = \sin^2\theta \ge \sigma$ with $\sigma = \sin^2\varepsilon$. For $0 \le u \le 1$
$$ |1 - qu|^2 = \cos^2\theta + (1 - u)^2 \sin^2\theta = 1 - u(2 - u) \sin^2\theta \le 1 - \sigma u \le e^{-\sigma u} . $$ {#eq:opol-legendre-decay}

*Three replacements.* We compare $A$ with $\int_0^\infty e^{-nqu} \, \frac{du}{\sqrt{2u}}$. All constants below depend only on $\sigma$.

1. For $0 < u \le 1$ we have $0 \le \frac{1}{\sqrt{u(2 - u)}} - \frac{1}{\sqrt{2u}} \le \sqrt u$. So the change of the root costs at most
$$ \int_0^\infty \sqrt u \; e^{-n\sigma u/2} \, du = \Gamma \big( \tfrac32 \big) \Big( \frac{2}{n\sigma} \Big)^{3/2} . $$
2. We replace $(1 - qu)^n$ by $e^{-nqu}$. Both $|1 - qu|$ and $|e^{-qu}|$ are at most $e^{-\sigma u/2}$. For $\operatorname{Re} z \ge 0$ we have $|e^{-z} - 1 + z| \le \frac{|z|^2}{2}$. From $|a^n - b^n| \le n \, |a - b| \max(|a|, |b|)^{n-1}$ we get
$$ \big| (1 - qu)^n - e^{-nqu} \big| \le \frac{n u^2}{2} \, e^{-(n-1)\sigma u/2} \le n u^2 e^{-n\sigma u/2} . $$
So this costs at most $n \int_0^\infty u^{3/2} e^{-n\sigma u/2} \, du = n \, \Gamma(\frac52) \big( \frac{2}{n\sigma} \big)^{5/2}$, again a constant times $n^{-3/2}$.
3. We replace the end 1 of the interval by $\infty$. This costs at most $\int_1^\infty e^{-n\sigma u} \, du = \frac{e^{-n\sigma}}{n\sigma}$, which is smaller than a constant times $n^{-3/2}$.

*The main term.* For $\operatorname{Re} s > 0$ we have $\int_0^\infty e^{-su} \frac{du}{\sqrt u} = \sqrt{\pi/s}$ with the principal root. So
$$ A = \sqrt{\frac{\pi}{2nq}} + O(n^{-3/2}) $$
uniformly. We have $q = \sin\theta \, e^{i(\pi/2 - \theta)}$ and $|\frac\pi2 - \theta| < \frac\pi2$, so $q^{-1/2} = (\sin\theta)^{-1/2} e^{i(\theta/2 - \pi/4)}$. With @eq:opol-legendre-endpoint the main term is
$$ \frac2\pi \sqrt{\frac{\pi}{2n \sin\theta}} \; \operatorname{Re} e^{i(n\theta + \theta/2 - \pi/4)} = \sqrt{\frac{2}{\pi n \sin\theta}} \; \cos \Big( \big( n + \tfrac12 \big) \theta - \frac\pi4 \Big) . $$
:::

::: figure fig:opol-legendre {fig=n23-opol-legendre width=0.95}
The function $P_{20}(\cos\theta)$ and its asymptotic form @eq:opol-legendre-asymptotic (dashed), for $0 < \theta < \pi$. The two curves are close, except near the ends, where the asymptotic form is not bounded.
:::

::: example ex:opol-legendre-values (The value at one half)
For $x = \frac12$ we have $\theta = \frac\pi3$.

| $n$ | $P_n(\frac12)$ | asymptotic form | difference times $n^{3/2}$ |
|---|---|---|---|
| 10 | $-0.188229$ | $-0.191717$ | $0.110$ |
| 50 | $-0.031059$ | $-0.031382$ | $0.114$ |
| 200 | $-0.0156505$ | $-0.0156912$ | $0.115$ |

The last column stays bounded, as @thm:opol-legendre-asymptotic says.
:::

This also gives the limit of the Christoffel function in @fig:opol-christoffel. By @eq:opol-legendre-asymptotic, for $x = \cos\theta$ with a fixed $\theta \in (0, \pi)$,
$$ p_j(x)^2 = \big( j + \tfrac12 \big) P_j(x)^2 = \frac{1}{\pi \sin\theta} \Big( 1 + \cos \big( (2j + 1) \theta - \tfrac\pi2 \big) \Big) + O \Big( \frac1j \Big) . $$
We sum over $j < n$. The sums of the cosines stay bounded, because they are sums of geometric series with the quotient $e^{2i\theta} \ne 1$. So $\frac1n K_n(x, x) \to \frac{1}{\pi \sin\theta}$, and $n \, \lambda_n(x) \to \pi \sqrt{1 - x^2}$ for $-1 < x < 1$.

## Near the end of the interval

The asymptotic form fails for $\theta$ of the order $\frac1n$. There the zeros have distances of order $\frac1n$ from the end $\theta = 0$, and we use the variable $z = n\theta$.

Let $J_\alpha$ be the [[bessel-function|Bessel function]] of @def:frob-bessel. It is not the Jacobi matrix $J_n$ of @sec:opol-zeros, which has no argument. The function $(z/2)^{-\alpha} J_\alpha(z)$ is the sum of a power series in $z^2$ without a fractional power, so it is an entire function:
$$ (z/2)^{-\alpha} J_\alpha(z) = \sum_{k=0}^\infty \frac{(-1)^k}{k! \; \Gamma(\alpha + k + 1)} \Big( \frac z2 \Big)^{2k} \qquad (z \in \mathbb{C}) . $$ {#eq:opol-bessel-entire}

::: theorem thm:opol-mehler-heine (The formula of Mehler and Heine) {lean="none: Mathlib has neither Jacobi polynomials nor Bessel functions"}
Let $\alpha > -1$ and $\beta \in \mathbb{R}$. For $\beta \le -1$ let $P_n^{(\alpha,\beta)}$ be the polynomial of @eq:opol-hypergeometric. Then as $n \to \infty$
$$ n^{-\alpha} \, P_n^{(\alpha,\beta)} \Big( \cos \frac zn \Big) \to (z/2)^{-\alpha} J_\alpha(z) $$ {#eq:opol-mehler-heine}
uniformly on each compact subset of $\mathbb{C}$.
:::

::: proof
We have $\frac12 (1 - \cos\frac zn) = \sin^2 \frac{z}{2n}$. So by @eq:opol-hypergeometric
$$ P_n^{(\alpha,\beta)} \Big( \cos \frac zn \Big) = \frac{(\alpha + 1)_n}{n!} \sum_{k=0}^n t_{n,k}(z) , \qquad t_{n,k}(z) = \frac{(-n)_k \, (n + \alpha + \beta + 1)_k}{(\alpha + 1)_k \, k!} \, \sin^{2k} \frac{z}{2n} . $$

*Each term.* For fixed $k$ we have $\frac{(-n)_k}{n^k} \to (-1)^k$, $\frac{(n + \alpha + \beta + 1)_k}{n^k} \to 1$, and $n \sin\frac{z}{2n} \to \frac z2$ uniformly for $|z| \le R$. So $t_{n,k}(z) \to \frac{(-1)^k}{(\alpha + 1)_k \, k!} (\frac z2)^{2k}$ uniformly for $|z| \le R$.

*A bound for all terms.* Let $|z| \le R$, $0 \le k \le n$ and $c = |\alpha + \beta + 1|$. Then $|(-n)_k| \le n^k$ and $|(n + \alpha + \beta + 1)_k| \le ((2 + c) n)^k$. The power series of the sine function gives $|\sin w| \le |w| e^{|w|}$, so $|\sin\frac{z}{2n}|^2 \le \frac{R^2 e^R}{4n^2}$. So
$$ |t_{n,k}(z)| \le \frac{1}{(\alpha + 1)_k \, k!} \Big( \frac{(2 + c) R^2 e^R}{4} \Big)^k . $$
This does not depend on $n$ and $z$, and the sum over $k$ converges.

*The limit.* The tails of the sums over $k$ are uniformly small, and in the rest each term converges uniformly. So the sum converges uniformly for $|z| \le R$ to $\sum_k \frac{(-1)^k}{(\alpha + 1)_k k!} (\frac z2)^{2k}$. By @cor:eums-ratio
$$ n^{-\alpha} \, \frac{(\alpha + 1)_n}{n!} = \frac{n^{-\alpha}}{\Gamma(\alpha + 1)} \cdot \frac{\Gamma(n + \alpha + 1)}{\Gamma(n + 1)} \to \frac{1}{\Gamma(\alpha + 1)} . $$
Since $\Gamma(\alpha + 1) (\alpha + 1)_k = \Gamma(\alpha + k + 1)$, the product of the two limits is @eq:opol-bessel-entire.
:::

This is the **Mehler-Heine formula**. For $\alpha = \beta = 0$ it says $P_n(\cos\frac zn) \to J_0(z)$, and @fig:opol-heine shows it.

::: figure fig:opol-heine {fig=n23-opol-heine width=0.85}
The functions $P_n(\cos\frac zn)$ for $n = 5$, $10$ and $40$, and their limit $J_0(z)$ (dashed), for $0 \le z \le 10$.
:::

::: example ex:opol-heine (Speed of convergence)
At $z = 2$ the values for $n = 10$, $40$ and $50$ are $0.166711$, $0.209508$ and $0.212379$, and $J_0(2) = 0.223891$. The error is of order $\frac1n$. A small change makes it much smaller. In @eq:opol-legendre-angle the natural frequency is $n + \frac12$. If we divide by $n + \frac12$ in place of $n$, we get $P_{50}(\cos\frac{2}{50.5}) = 0.223901$.
:::

The convergence is uniform on compact sets, so by the theorem of Hurwitz (@thm:argp-hurwitz) the zeros converge too. Let $\theta_1$ be the smallest zero of $P_n(\cos\theta)$ in $(0, \pi)$. Then $n\theta_1$ converges to the first positive zero $2.404826$ of $J_0$. For $n = 50$ we have $n\theta_1 = 2.380976$ and $(n + \frac12) \theta_1 = 2.404786$. So the largest zero of $P_n$ has the distance $1 - \cos\theta_1 \approx \frac{2.89}{n^2}$ from the end 1.

## Nodes and weights from a matrix

For a small $n$ the zeros of $p_n$ can be found by any method. For large $n$ the Jacobi matrix is the best start. By @prop:opol-jacobi-matrix its eigenvalues are the nodes. The eigenvectors give the weights.

::: proposition prop:opol-golub-welsch (Weights from eigenvectors) {lean="none: Mathlib has no Gauss quadrature"}
Let $x_1, \dots, x_n$ be the eigenvalues of the Jacobi matrix $J_n$ of $\mu$, and let $u_1, \dots, u_n$ be eigenvectors with real entries and the length 1. Then the weights of the Gauss rule are
$$ w_k = \mu(\mathbb{R}) \cdot (\text{first entry of } u_k)^2 . $$ {#eq:opol-golub-welsch}
:::

::: proof
By @prop:opol-jacobi-matrix the vector $v(x_k) = (p_0, p_1(x_k), \dots, p_{n-1}(x_k))^T$ spans the eigenspace of $x_k$, and $|v(x_k)|^2 = 1/\lambda_n(x_k) = 1/w_k$. So $u_k = \pm \sqrt{w_k} \; v(x_k)$. Its first entry has the square $w_k \, p_0^2 = w_k / \mu(\mathbb{R})$.
:::

::: example ex:opol-three-weights (Three weights)
In @ex:opol-three-nodes the eigenvectors with the first entry 1 had the squared lengths $\frac94$ and $\frac{18}5$. So the squares of the first entries of the vectors with the length 1 are $\frac49$ and $\frac5{18}$. The total mass is 2, and the weights are $\frac89$ and $\frac59$.
:::

Golub and Welsch turned this into an algorithm [@golubwelsch1969]. The QR iteration, or its variant QL, makes the numbers beside the diagonal small by rotations. We need only the first entries of the eigenvectors. So the program applies each rotation to one row of numbers, and the cost is a constant times $n^2$, not $n^3$. The following method is the QL iteration. The receiver `r` has the numbers $a_{k+1}$ in `r.A`, $b_k$ in `r.B` and $\mu(\mathbb{R})$ in `r.Mass`.

```go file=examples/N23/orthopoly/recurrence.go region=gauss
// Gauss returns the nodes and the weights of the Gauss rule with n nodes. The
// nodes are not sorted.
func (r Recurrence) Gauss(n int) (x, w []float64, err error) {
    d := append([]float64(nil), r.B[:n]...)              // the diagonal
    e := append(append([]float64(nil), r.A[:n-1]...), 0) // beside the diagonal
    z := make([]float64, n)                              // first row of the eigenvectors
    z[0] = 1
    for l := range n {
        for step := 0; ; step++ {
            m := l // find a small number beside the diagonal
            for m < n-1 && math.Abs(e[m]) > 1e-16*(math.Abs(d[m])+math.Abs(d[m+1])) {
                m++
            }
            if m == l {
                break // d[l] is an eigenvalue
            }
            if step == 60 {
                return nil, nil, errors.New("orthopoly: no convergence")
            }
            g := (d[l+1] - d[l]) / (2 * e[l])
            g = d[m] - d[l] + e[l]/(g+math.Copysign(math.Hypot(g, 1), g))
            s, c, p := 1.0, 1.0, 0.0
            for i := m - 1; i >= l; i-- { // rotations of the rows i and i+1
                f, b := s*e[i], c*e[i]
                h := math.Hypot(f, g)
                e[i+1] = h
                if h == 0 {
                    s, c = 0, 1
                } else {
                    s, c = f/h, g/h
                }
                g = d[i+1] - p
                h = (d[i]-g)*s + 2*c*b
                p = s * h
                d[i+1] = g + p
                g = c*h - b
                z[i], z[i+1] = c*z[i]-s*z[i+1], s*z[i]+c*z[i+1]
            }
            d[l] -= p
            e[l], e[m] = g, 0
        }
    }
    for k := range z {
        z[k] *= r.Mass * z[k]
    }
    return d, z, nil
}
```

The program needs the numbers $a_n$ and $b_n$. For the classical weights @sec:opol-classical has formulas. For other weights we can get them from the moments $s_0, \dots, s_{2n-1}$ with the process of @thm:opol-recurrence. But this map has a large condition number, and errors of the moments grow fast with $n$. The function `FromMoments` of the package uses exact fractions, so it is safe if the moments are exact. For the measure of @ex:opol-gap it gives $a_1^2 = \frac73$ and $a_2^2 = \frac{34}{105}$. Gautschi's book treats better methods [@gautschi2004].

::: pitfall pit:opol-coefficients (Zeros from the coefficients)
It seems natural to compute the coefficients of $p_n$ and to give them to a program for the zeros of a polynomial. For large $n$ this fails. We need the rule with 30 nodes on $[0, 1]$. The polynomial $P_{30}(2x - 1)$ has integer coefficients with alternating signs, and the largest is about $1.6 \cdot 10^{21}$. We round each coefficient to a double precision number, with a relative error of at most $1.1 \cdot 10^{-16}$, and we make no other error. With exact fractions we then find that the rounded polynomial has only 16 real zeros. The other 14 are complex. Two of them are $0.939 \pm 0.136 \, i$. No program can repair this, because the information is lost.

On $[-1, 1]$ the largest coefficient of $P_{30}$ is $6.9 \cdot 10^9$, and the loss is smaller. The zeros of the rounded polynomial are real, but some of them have errors up to $6 \cdot 10^{-9}$. The nodes that our program computes from $J_{30}$ have errors below $10^{-12}$. The recurrence is the right way to store an orthogonal polynomial.
:::

For $n$ in the thousands there is a different way. The asymptotic formulas of this section give each zero with a small error, and one or two steps of Newton's method finish the work. If asymptotic formulas also give the values of $P_n$ and $P_n'$ in these steps, the cost is a constant times $n$.

::: check chk:opol-asymptotics
1. Which zeros $\theta$ does the main term of @eq:opol-legendre-asymptotic have, and what is their distance? Compare with @prop:opol-legendre-spacing.
2. What does @eq:opol-mehler-heine say for $\alpha = \beta = -\frac12$? Use @ex:opol-chebyshev.
3. Why does the program need $\mu(\mathbb{R})$ and not only the matrix?
:::
