---
title: The spectral gap
---

Couplings need an idea for each chain. For [[reversible-chain|reversible chains]] there is a method that needs only the eigenvalues of $P$. In this section and in the theorem of the next one, $P$ satisfies detailed balance (@def:reversible-chain): $\pi(x) P(x, y) = \pi(y) P(y, x)$ for all $x, y \in S$.

## A symmetric matrix

Let $N = |S|$. For functions $f, g : S \to \mathbb{R}$ we write
$$ \langle f, g \rangle_\pi = \sum_{x \in S} \pi(x) f(x) g(x) , \qquad \pi(f) = \langle f, 1 \rangle_\pi = \sum_x \pi(x) f(x) . $$
Detailed balance says that $\langle Pf, g \rangle_\pi = \langle f, Pg \rangle_\pi$. In the language of matrices, the matrix
$$ A(x, y) = \sqrt{\pi(x)} \, P(x, y) \, \frac{1}{\sqrt{\pi(y)}} $$ {#eq:mixt-symmetrized}
is symmetric, since $\sqrt{\pi(x)/\pi(y)} \, P(x, y) = \sqrt{\pi(y)/\pi(x)} \, P(y, x)$. By the spectral theorem of A1 (@thm:spectral-real) $A$ has real eigenvalues and an orthonormal basis $\mathbf{q}_1, \ldots, \mathbf{q}_N$ of eigenvectors. The functions $f_j(x) = \mathbf{q}_j(x)/\sqrt{\pi(x)}$ then satisfy
$$ P f_j = \lambda_j f_j , \qquad \langle f_i, f_j \rangle_\pi = \mathbf{1}_{\{i = j\}} . $$ {#eq:mixt-eigenbasis}

::: lemma lem:mixt-eigenvalues-range (Where the eigenvalues lie) {lean="none: the proof needs the spectral theorem for the inner product weighted by the stationary law, which is not in Lean yet"}
Let $P$ be irreducible and reversible. Then all its eigenvalues are real and lie in $[-1, 1]$. The eigenvalue 1 is simple, with the constant functions as eigenfunctions. If $P$ is aperiodic, then $-1$ is not an eigenvalue. If $P$ is lazy, then no eigenvalue is negative.
:::

::: proof
Let $Pf = \lambda f$ with $f \ne 0$, and let $|f(x)|$ be the maximum of $|f|$. Then $|\lambda| |f(x)| = |\sum_y P(x, y) f(y)| \le |f(x)|$, so $|\lambda| \le 1$.

If $\lambda = 1$ and $f(x)$ is the maximum of $f$, then $f(x)$ is a mean of values that are at most $f(x)$. So $f(y) = f(x)$ whenever $P(x, y) > 0$, and by irreducibility $f$ is constant.

Let $P$ be aperiodic and $Pf = -f$. By @prop:markov-positive-power there is an even $m$ for which all entries of $P^m$ are positive. Then $P^m f = f$, and $P^m$ is irreducible, so $f$ is constant by the last step. A constant $f$ has $Pf = f$, so $f = 0$.

If $P$ is lazy, then $2P - I$ is a transition matrix with the eigenvalues $2 \lambda_j - 1$, and it satisfies detailed balance. So $2 \lambda_j - 1 \ge -1$.
:::

We number the eigenvalues as $1 = \lambda_1 > \lambda_2 \ge \cdots \ge \lambda_N \ge -1$.

::: definition def:mixt-spectral-gap (Spectral gap of a chain)
Let $P$ be irreducible and reversible. Its **spectral gap** is $\gamma = 1 - \lambda_2$. Its absolute spectral gap is
$$ \gamma_* = 1 - \lambda_* , \qquad \lambda_* = \max \{ |\lambda_j| : 2 \le j \le N \} . $$
:::

::: lean def:mixt-spectral-gap
:::

So $0 \le \gamma_* \le \gamma$. For a lazy chain all eigenvalues are nonnegative, and $\gamma_* = \gamma$. For a chain that is not lazy an eigenvalue near $-1$ can make $\gamma_*$ small although $\gamma$ is large. The walk on a cycle of even length that always moves has the eigenvalue $-1$, and $\gamma_* = 0$. Mixing is about powers of $P$, so $\gamma_*$ is the gap that counts for it. The conductance of the next section is about $\gamma$.

::: definition def:mixt-relaxation-time (Relaxation time)
The **relaxation time** of an irreducible, aperiodic and reversible chain is $t_{\mathrm{rel}} = 1/\gamma_*$.
:::

::: lean def:mixt-relaxation-time
:::

The name comes from the decay of a mean. If $\pi(f) = 0$, then @eq:mixt-eigenbasis gives $\langle P^t f, P^t f \rangle_\pi \le \lambda_*^{2t} \langle f, f \rangle_\pi$, and $\lambda_*^t \le e^{-t/t_{\mathrm{rel}}}$. So $t_{\mathrm{rel}}$ steps shrink the deviation of $P^t f$ from its mean at least by the factor $e$, in the norm of $\langle \cdot , \cdot \rangle_\pi$. The mixing time asks for more, since it wants the law from a single start.

## Bounds on the mixing time

Expand the function $y \mapsto \mathbf{1}_{\{y = z\}}/\pi(z)$ in the basis $f_1, \ldots, f_N$. Its coefficients are $f_j(z)$. Apply $P^t$, and take the value at $x$:
$$ \frac{P^t(x, z)}{\pi(z)} = \sum_{j = 1}^N \lambda_j^t f_j(x) f_j(z) = 1 + \sum_{j = 2}^N \lambda_j^t f_j(x) f_j(z) . $$ {#eq:mixt-expansion}
Here $f_1 = 1$. For $t = 0$ and $x = z$ we get $\sum_j f_j(x)^2 = \frac{1}{\pi(x)}$.

::: theorem thm:mixt-spectral-bounds (Relaxation time and mixing time) {lean="none: the proof needs the expansion in eigenvectors for the weighted inner product, which is not in Lean yet"}
Let $P$ be irreducible, aperiodic and reversible, let $\pi_{\min} = \min_x \pi(x)$, and let $0 < \varepsilon < \frac12$. Then
$$ (t_{\mathrm{rel}} - 1) \log \frac{1}{2 \varepsilon} \le t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil t_{\mathrm{rel}} \log \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil . $$
:::

::: proof
*Upper bound.* By @eq:mixt-expansion and the Cauchy-Schwarz inequality,
$$ \Big| \frac{P^t(x, z)}{\pi(z)} - 1 \Big| \le \lambda_*^t \Big( \sum_j f_j(x)^2 \Big)^{1/2} \Big( \sum_j f_j(z)^2 \Big)^{1/2} = \frac{\lambda_*^t}{\sqrt{\pi(x) \pi(z)}} \le \frac{\lambda_*^t}{\pi_{\min}} . $$
So $d(t) \le s(t) \le \lambda_*^t / \pi_{\min} \le e^{-t/t_{\mathrm{rel}}}/\pi_{\min}$, since $\lambda_* = 1 - \gamma_* \le e^{-\gamma_*}$. This is at most $\varepsilon$ for $t \ge t_{\mathrm{rel}} \log \frac{1}{\varepsilon \pi_{\min}}$.

*Lower bound.* If $\lambda_* = 0$, then $t_{\mathrm{rel}} = 1$ and the bound is $0$. Otherwise let $\lambda \ne 1$ be an eigenvalue with $|\lambda| = \lambda_*$, let $f$ be an eigenfunction, and let $|f(x)|$ be the maximum of $|f|$. Since $f$ is orthogonal to the constants, $\pi(f) = 0$. So
$$ \lambda_*^t |f(x)| = |P^t f(x) - \pi(f)| \le \sum_y |P^t(x, y) - \pi(y)| \, |f(y)| \le 2 d(t) \, |f(x)| . $$
Hence $\lambda_*^t \le 2 d(t)$. For $t = t_{\mathrm{mix}}(\varepsilon)$ this gives $t \log \frac{1}{\lambda_*} \ge \log \frac{1}{2 \varepsilon}$. Finally $\log \frac{1}{\lambda_*} \le \frac{1}{\lambda_*} - 1 = \frac{\gamma_*}{1 - \gamma_*} = \frac{1}{t_{\mathrm{rel}} - 1}$.
:::

The two bounds differ by the factor $\log(1/\pi_{\min})$, up to constants. For a uniform law on $N$ states this is $\log N$: small for the cycle, but $n \log 2$ for the hypercube. The lower bound holds for one eigenfunction at a time, and the upper bound allows for all of them at once.

## Two chains with known eigenvalues

The two walks of Section 4.3 have eigenvalues in closed form (@fig:mixt-spectrum).

::: proposition prop:mixt-eigenvalues (Eigenvalues of the cycle and the hypercube) {lean="none: the spectrum of the cycle and of the hypercube needs the characters of the group, which are not in Lean yet"}

1. The lazy walk on $\mathbb{Z}_n$, $n \ge 3$, has the eigenvalues $\frac12 (1 + \cos \frac{2 \pi k}{n})$ for $k = 0, \ldots, n - 1$. So $\gamma = \gamma_* = \frac12 (1 - \cos \frac{2 \pi}{n})$, and
$$ \frac{n^2}{\pi^2} \le t_{\mathrm{rel}} \le \frac{n^2}{4} . $$
2. The lazy walk on $\{0, 1\}^n$ has the eigenvalues $1 - \frac kn$ with the multiplicity $\binom nk$, for $k = 0, \ldots, n$. So $\gamma = \gamma_* = \frac1n$ and $t_{\mathrm{rel}} = n$.
:::

::: proof
1. The function $e_k(x) = e^{2 \pi i k x/n}$ on $\mathbb{Z}_n$ satisfies
$$ P e_k(x) = \tfrac12 e_k(x) + \tfrac14 e_k(x + 1) + \tfrac14 e_k(x - 1) = \tfrac12 \big( 1 + \cos \tfrac{2 \pi k}{n} \big) e_k(x) . $$
These $n$ functions are linearly independent, as a geometric sum shows that they are orthogonal. So they give all $n$ eigenvalues. With $u = \frac{2 \pi}{n}$ we have $\gamma = \frac12 (1 - \cos u) = \sin^2 \frac u2$. For $0 \le \frac u2 \le \frac \pi2$ the sine of $\frac u2$ lies between $\frac2\pi \cdot \frac u2 = \frac 2n$ and $\frac u2 = \frac \pi n$. So $\frac{4}{n^2} \le \gamma \le \frac{\pi^2}{n^2}$.

2. For $A \subseteq \{1, \ldots, n\}$ let $\chi_A(x) = \prod_{i \in A} (-1)^{x_i}$. Pick a coordinate $i$ and put a fair bit there. If $i \notin A$, then $\chi_A$ does not change. If $i \in A$, then its new value is $+1$ or $-1$ with probability $\frac12$ each, with the mean $0$. So $P \chi_A = (1 - \frac{|A|}{n}) \chi_A$. For $A \ne B$ the product $\chi_A \chi_B$ is $\chi_C$ for the nonempty set $C$ of the elements in exactly one of them, and it has the mean $0$. So the $2^n$ functions are orthogonal, and they give all eigenvalues.
:::

::: figure fig:mixt-spectrum {fig=p4-mixt-spectrum width=1.0 panels=2}
The eigenvalues of two lazy walks, with their multiplicities. The cycle has eigenvalues close to 1, and its gap $0.0245$ is hard to see. The hypercube has $2^8 = 256$ states, and its gap is $\frac18$.
:::

::: example ex:mixt-compare (Three bounds for two chains)
Take $\varepsilon = \frac14$ and the lazy walks on the cycle of 20 states and on $\{0, 1\}^{20}$. For the cycle $t_{\mathrm{rel}} \approx 40.86$ and $\pi_{\min} = \frac1{20}$. For the hypercube $t_{\mathrm{rel}} = 20$ and $\pi_{\min} = 2^{-20}$.

| | cycle, $n = 20$ | hypercube, $n = 20$ |
| --- | --- | --- |
| lower bound by $t_{\mathrm{rel}}$ | 28 | 14 |
| exact $t_{\mathrm{mix}}(\frac14)$ | 38 | 39 |
| upper bound by $t_{\mathrm{rel}}$ | 180 | 305 |
| upper bound by a coupling | 400 | 88 |

For the cycle the lower bound is close to the truth, because few eigenvalues are near 1. For the hypercube $20$ eigenvalues are equal to $\lambda_2$, and the coupling wins. A bound that uses all eigenvalues in place of $\lambda_*$ gives 45 (@exr:mixt-l2).
:::

::: algorithm alg:mixt-gap (The spectral gap by the power method) {lean="none: the proof that the power method is correct needs the expansion in eigenvectors, which is not in Lean yet"}
The function applies the matrix $\frac12 (I + A)$ again and again to a random vector, with $A$ of @eq:mixt-symmetrized, and removes the part along the eigenvector $\sqrt \pi$ of the eigenvalue 1. The eigenvalues of $\frac12 (I + A)$ are not negative, so the vector turns to the eigenvector of $\lambda_2$ and not to that of $\lambda_N$. The estimate of $\lambda_2$ is a [[rayleigh-quotient|Rayleigh quotient]] of $A$ on the complement of $\sqrt \pi$, so it is never above $\lambda_2$.

```go file=examples/P4/mixing/mixing.go region=gap
// Gap estimates the spectral gap 1 - lambda_2 of an irreducible reversible chain P with the stationary law pi and
// lambda_2 > -1. It runs the power method on (I + A)/2, where A(x, y) = sqrt(pi(x)/pi(y)) P(x, y) is symmetric, and
// keeps the vector orthogonal to the eigenvector sqrt(pi) of the eigenvalue 1. The estimate is never below the gap,
// up to rounding. Only the chain that always jumps between two states has lambda_2 = -1.
func Gap(P Matrix, pi []float64, steps int, rng *rand.Rand) float64 {
    n := len(P)
    v, w := make([]float64, n), make([]float64, n)
    for x := range v {
        v[x] = rng.NormFloat64()
    }
    lambda := 0.0
    for range steps {
        dot, norm := 0.0, 0.0
        for x := range v {
            dot += v[x] * math.Sqrt(pi[x])
        }
        for x := range v {
            v[x] -= dot * math.Sqrt(pi[x])
            norm += v[x] * v[x]
        }
        lambda = 0
        for x := range v {
            w[x] = 0
            for y := range v {
                w[x] += math.Sqrt(pi[x]/pi[y]) * P[x][y] * v[y]
            }
            lambda += v[x] * w[x] / norm
        }
        for x := range v {
            v[x] = (v[x] + w[x]) / 2 / math.Sqrt(norm)
        }
    }
    return 1 - lambda
}
```
:::

The error falls by the factor $\big( \frac{1 + \lambda_3}{1 + \lambda_2} \big)^2$ in each step, with $\lambda_3$ the next different eigenvalue. A small gap needs many steps, as the chain itself does.

::: check chk:mixt-spectral
1. The chain on two states with $P(0, 1) = a$ and $P(1, 0) = b$ has the eigenvalues 1 and $1 - a - b$. Find $\gamma$ and $\gamma_*$ for $a = b = 0.9$.
2. What are the eigenvalues of the lazy version of a reversible chain?
3. A lazy reversible chain on 1000 states with the uniform law has $\gamma = 0.01$. Bound $t_{\mathrm{mix}}(\frac14)$ from both sides.
:::
