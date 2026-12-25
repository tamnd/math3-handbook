---
title: Computing
---

## Does the maximum exist?

Let $x_1, \ldots, x_n$ be a sample from an exponential family of full rank with $\Xi_0 = \Xi$ open. The log-likelihood is $n \ell(\eta)$ plus a term without $\eta$, where $\ell(\eta) = \langle \eta, \bar t \rangle - A(\eta)$ and $\bar t = \frac1n \sum_i T(x_i)$. A point of $\Xi$ where $\ell$ is largest is a [[maximum-likelihood-estimator|maximum likelihood estimate]]. Let $K$ be the *convex support*: the smallest closed convex set with $P_\eta(T \in K) = 1$. It is the same for all $\eta$. By full rank $K$ lies in no affine hyperplane, so its interior $K^\circ$ is not empty.

::: proposition prop:smod-mle (Existence of the maximum likelihood estimate) {lean="none: Mathlib has no exponential families"}
The function $\ell$ has a maximum on $\Xi$ if and only if $\bar t \in K^\circ$. Then the maximum is at exactly one point $\hat\eta$, and $\hat\eta$ is the only solution of
$$ \nabla A(\eta) = \bar t . $$ {#eq:smod-likelihood}
:::

::: proof
For $\eta \in \Xi$, a vector $a$ and $s \ge 0$ with $\eta + sa \in \Xi$ we have
$$ \ell(\eta + sa) - \ell(\eta) = -\ln E_\eta \, e^{s \langle a, T - \bar t \rangle} . $$ {#eq:smod-ray}

*Outside the interior.* Let $\bar t \notin K^\circ$. By @thm:hahn-separation-open there is $a \ne 0$ with $\langle a, t \rangle \le \langle a, \bar t \rangle$ for all $t \in K^\circ$, and then for all $t \in K$. So $\langle a, T - \bar t \rangle \le 0$ almost surely, and by full rank it is not almost surely $0$. For every $\eta \in \Xi$ and $s > 0$ the mean in @eq:smod-ray is less than $1$. So $\eta + sa \in \Xi$ and $\ell(\eta + sa) > \ell(\eta)$. No point is a maximum.

*Inside.* Let $\bar t \in K^\circ$ and fix $\eta_0 \in \Xi$. We claim that there are $\varepsilon, \delta > 0$ with $P_{\eta_0}(\langle a, T - \bar t \rangle > \varepsilon) \ge \delta$ for every unit vector $a$. Otherwise there are unit vectors $a_j$ with $P_{\eta_0}(\langle a_j, T - \bar t \rangle > \frac1j) < \frac1j$, and we may assume $a_j \to a$. Where $\langle a, T - \bar t \rangle > 0$, we have $\langle a_j, T - \bar t \rangle > \frac1j$ for all large $j$. So by Fatou's lemma $P_{\eta_0}(\langle a, T - \bar t \rangle > 0) = 0$. Then $K$ lies in the half space $\langle a, t - \bar t \rangle \le 0$, and $\bar t$ is not in its interior, a contradiction.

By the claim and @eq:smod-ray $\ell(\eta_0 + sa) \le \ell(\eta_0) - s\varepsilon - \ln \delta$ for every unit vector $a$ and $s > 0$. In particular $\sup \ell \le \ell(\eta_0) - \ln \delta < \infty$. Also $\ell < \ell(\eta_0)$ outside a ball about $\eta_0$. Let $\eta_j$ be points of the ball with $\ell(\eta_j) \to \sup \ell$ and $\eta_j \to \eta^*$. By Fatou's lemma $e^{A(\eta^*)} \le \liminf_j e^{A(\eta_j)}$, and the right side is finite, since $A(\eta_j) = \langle \eta_j, \bar t \rangle - \ell(\eta_j)$ is bounded. So $\eta^* \in \Xi$ and $\ell(\eta^*) \ge \sup \ell$.

By @thm:smod-cumulants $\ell$ is strictly concave, so it has at most one maximum. As $\Xi$ is open, $\nabla \ell = \bar t - \nabla A = 0$ there. Conversely a zero of the gradient of a concave function is a maximum.
:::

For the binomial law with $r$ trials $K = [0, r]$, and a sample with only the value $0$ has no estimate in $\mathbb{R}$. For the Poisson law without the value $0$ we have $K = [1, \infty)$. If each count of the sample is $1$, the likelihood grows as $\lambda \to 0$, and no $\lambda > 0$ is best.

## Newton's method

Equation @eq:smod-likelihood asks for a zero of $\bar t - A'(\eta)$. In one dimension Newton's step is $d = (\bar t - A'(\eta))/A''(\eta)$. It has the sign of the slope of $\ell$, so a short step in this direction raises $\ell$.

::: algorithm alg:smod-newton (Newton's method for the likelihood equation)
```go file=examples/P7/expfamily/expfamily.go region=newton
// MLE solves A'(eta) = t by Newton's method from a start eta in the parameter
// space. It halves a step that does not raise the likelihood enough. The slack
// allows for the rounding of l near the solution.
func (f Family) MLE(t, eta, tol float64) (path []float64, ok bool) {
    l := func(e float64) float64 { return e*t - f.A(e) }
    for range 100 {
        path = append(path, eta)
        g := t - f.DA(eta)
        if math.Abs(g) <= tol {
            return path, true
        }
        d := g / f.D2A(eta)
        slack := 1e-15 * (1 + math.Abs(eta*t) + math.Abs(f.A(eta)))
        for l(eta+d) < l(eta)+g*d/4-slack {
            d /= 2
        }
        eta += d
    }
    return path, false
}
```
:::

Enough means at least $gd/4$, a quarter of the gain $gd$ that the slope $g$ promises.

::: example ex:smod-newton (Counts without 0)
Take @ex:smod-truncated with $\bar t = 2.5$ and the start $\lambda = e^\eta = 2.5$. The values of $\lambda$ are $2.5$, $2.24919$, $2.23170$, $2.231612$, and later steps change no digit that is printed. So $\hat\eta = \ln 2.231612 = 0.8027$. The variance of $T$ at this point is $A''(\hat\eta) = 1.829$. Newton's method for the same equation with the unknown $\lambda$ takes another path, $2.5$, $2.2357$, $2.23161$, to the same limit.
:::

## New samples and a test of fit

The next program is Ben's machine from @sec:smod-opening, with a test of the model. Let $D$ be a statistic that is large when the model is wrong, for example the variance of the ten counts.

::: algorithm alg:smod-resample (New counts with the same sum, and a test of fit)
```go file=examples/P7/expfamily/expfamily.go region=resample
// Resample throws s particles into m boxes and returns the counts.
func Resample(s, m int, rng *rand.Rand) []int {
    x := make([]int, m)
    for range s {
        x[rng.IntN(m)]++
    }
    return x
}

// FitP returns the p-value of a test of fit that rejects for large d. It
// compares the counts x with b new sets of counts that have the same sum.
func FitP(x []int, d func([]int) float64, b int, rng *rand.Rand) float64 {
    s, hits := 0, 1
    for _, v := range x {
        s += v
    }
    for range b {
        if d(Resample(s, len(x), rng)) >= d(x) {
            hits++
        }
    }
    return float64(hits) / float64(b+1)
}
```
:::

If the model holds, then given the sum the $B + 1$ sets of counts, the observed one and the $B$ new ones, are independent with the same law, whatever the rate is. The $p$-value of the program is the share of the sets whose $D$ is at least the observed one. At most $\alpha (B + 1)$ of the sets can have a share of at most $\alpha$. So the chance that the $p$-value is at most $\alpha$ is at most $\alpha$, for every rate and every $B$. @exr:smod-fit-compute does this for the ten counts.

::: check chk:smod-computing
1. For which samples does the exponential law with $\Xi = (-\infty, 0)$ have a maximum likelihood estimate?
2. Do one step of Newton's method for the Poisson law with $\bar t = 2$ from $\eta = 0$. Is the step too long?
3. The program returns $\frac{1}{B + 1}$ at the least. Why would $0$ be wrong?
:::
