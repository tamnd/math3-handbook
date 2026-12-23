---
title: Computing the estimator
---

In the models so far, the likelihood equation had a solution in closed form. Most models are not so kind. The shape of a gamma law, the location of a Cauchy law and the weights of a mixture all need a numerical method. This section uses [[newton-method|Newton's method]] from N1 (@def:newton-iteration) on the score, and a statistical variant of it.

## Newton's method and Fisher scoring

To solve $S_n(\theta) = 0$, Newton's method replaces $S_n$ near the current point $\theta_k$ by its tangent line, and moves to the root of the line:
$$ \theta_{k+1} = \theta_k - \frac{S_n(\theta_k)}{S_n'(\theta_k)} = \theta_k + \frac{S_n(\theta_k)}{-\ell_n''(\theta_k)} . $$
Near a root with $\ell_n'' < 0$, the convergence is quadratic (@thm:newton-quadratic). Far from it, the step can go the wrong way or too far. Two changes make the method safer. The first is to take a step only if it does not lower $\ell_n$, and to halve it until it does not. The second replaces the random curvature $-\ell_n''(\theta_k)$ by its mean $I_n(\theta_k)$, which is positive.

::: algorithm alg:mle-newton (Newton's method and Fisher scoring for the MLE)
Input: the log-likelihood $\ell_n$ with its first and second derivatives, a start $\theta_0$, a tolerance $\tau$, and optionally the information $I_n$. Output: a point where the score is near 0.

1. Set $k = 0$.
2. Compute $\ell_n(\theta_k)$, $S_n(\theta_k)$ and $\ell_n''(\theta_k)$.
3. If $I_n$ is given, set $d = \frac{S_n(\theta_k)}{I_n(\theta_k)}$ (scoring). Otherwise, if $\ell_n''(\theta_k) < 0$, set $d = -\frac{S_n(\theta_k)}{\ell_n''(\theta_k)}$ (Newton). Otherwise set $d = S_n(\theta_k)$, a step uphill.
4. While $\ell_n(\theta_k + d) < \ell_n(\theta_k)$, halve $d$, at most 40 times.
5. Set $\theta_{k+1} = \theta_k + d$. If $|d| < \tau$, stop and return $\theta_{k+1}$. Otherwise increase $k$ by 1 and go to step 2.
:::

The step $\theta_{k+1} = \theta_k + \frac{S_n(\theta_k)}{I_n(\theta_k)}$ is **Fisher scoring**. Since $I_n > 0$, the step always goes uphill along the score. The package `examples/P2/mle` implements both methods in one loop:

```go file=examples/P2/mle/mle.go region=newton
p := Path{Theta: []float64{theta0}}
theta := theta0
for range maxIter {
    l, s, h := f(theta)
    var d float64
    switch {
    case info != nil:
        d = s / info(theta) // Fisher scoring
    case h < 0:
        d = -s / h // Newton
    default:
        d = s // no curvature to use: go uphill
    }
    for k := 0; k < 40; k++ { // halve the step until l does not fall
        if l2, _, _ := f(theta + d); l2 >= l {
            break
        }
        d /= 2
    }
    theta += d
    p.Theta = append(p.Theta, theta)
    if math.Abs(d) < tol {
        p.Converged = true
        break
    }
}
return p
```

The function `f` returns $\ell_n$, $S_n$ and $\ell_n''$ at a point, and `info` is the information function or `nil`. In an exponential family the two methods are the same.

::: proposition prop:mle-fisher-scoring (Scoring is Newton in an exponential family)
In a one-parameter exponential family in natural form, $-\ell_n''(\eta) = I_n(\eta)$ for every sample and every $\eta$. So Fisher scoring and Newton's method take the same steps.
:::

::: proof
Up to a constant, $\ell_n(\eta) = \eta \sum_i T(x_i) - nA(\eta)$, so $-\ell_n''(\eta) = nA''(\eta)$, which does not depend on the data. Its mean is itself, and $I_n(\eta) = -E_\eta \ell_n''(\eta) = nA''(\eta)$ by @thm:mle-information-identity.
:::

::: lean prop:mle-fisher-scoring
:::

## The shape of a gamma law

::: example ex:mle-gamma-shape
Let $x_1, \dots, x_n$ be a sample from the gamma law with the shape $a$ and the rate $b$ (@def:gamma-law), with the density $\frac{b^a}{\Gamma(a)} x^{a-1} e^{-bx}$. Put $m = \bar x$ and $\bar g = \frac1n \sum_i \ln x_i$. Then
$$ \frac1n \ell_n(a, b) = a \ln b - \ln\Gamma(a) + (a - 1)\bar g - b m . $$
For fixed $a$ this is largest at $b = \frac am$. Put this back, and divide by $n$, to get a function of the shape $a$:
$$ p(a) = a \ln\frac am - \ln\Gamma(a) + (a - 1)\bar g - a , \qquad p'(a) = \ln a - \psi(a) - c , $$
with $c = \ln m - \bar g$ and the digamma function $\psi = \frac{\Gamma'}{\Gamma}$. Since $p''(a) = \frac1a - \psi'(a) < 0$, the equation $p'(a) = 0$ has at most one root, and no formula gives it. The constant $c$ is positive by Jensen's inequality, unless all $x_i$ are equal.
:::

@fig:mle-newton runs Newton's method on $p'$ for $c = 0.2$. The iterates climb to the root from one side, with the error roughly squared at each step near the end: after 2.507 come 2.6461, 2.65482 and 2.654851. A good start saves steps. The [[method-of-moments|method of moments]] gives $\frac{m^2}{v}$, where $v$ is the variance with the divisor $n$, and this is usually close.

::: figure fig:mle-newton {fig=p2-mle-newton width=1}
Newton's method for the gamma shape: $g(a) = \ln a - \psi(a) - 0.2$. Each step follows the tangent line to the axis. From $a_0 = 0.5$ the iterates are 0.865, 1.406, 2.042, 2.507, and they climb to the root $\hat a = 2.655$ without passing it, because $g$ is convex and decreasing.
:::

The package computes $\psi$ and $\psi'$ by the recurrences $\psi(x) = \psi(x+1) - \frac1x$ and $\psi'(x) = \psi'(x+1) + \frac{1}{x^2}$ up to $x \ge 10$, and then by their asymptotic series. `GammaFit` starts at the moment estimate. On 500 values simulated with the shape 2.5 and the rate 1.5, it needs 4 Newton steps and returns $\hat a = 2.623$ and $\hat b = \frac{\hat a}{m} = 1.605$. Here $p''$ does not depend on the data beyond $a$, as in @prop:mle-fisher-scoring, and the tests check that scoring takes the same path.

## Several local maxima

::: example ex:mle-cauchy
Ana has six measurements from a [[cauchy-distribution|Cauchy law]] (@def:cauchy-law) with the unknown centre $\theta$ and the scale 1: $-5.1$, $-4.3$, $0.2$, $0.9$, $6.4$ and $7.0$. The log-likelihood, up to a constant, is
$$ \ell(\theta) = -\sum_{i=1}^6 \ln\big(1 + (x_i - \theta)^2\big) . $$
@fig:mle-cauchy shows three local maxima, near $-4.21$, $0.509$ and $6.343$, one near each pair. The middle one is the global maximum, with $\ell = -14.24$. Newton's method started at $\theta_0 = 9$ stops at $6.343$, where $\ell = -17.06$. So does Fisher scoring with $I_6 = 6 \cdot \frac12 = 3$. Started at the sample median $0.55$, both reach $0.509$.
:::

::: figure fig:mle-cauchy {fig=p2-mle-cauchy width=1}
The log-likelihood of the centre of a Cauchy law for six observations in three pairs. It has three local maxima, at $-4.21$, $0.51$ and $6.34$; only the middle one is the MLE.
:::

Both methods find a point where the score is 0 and $\ell$ is locally largest. Neither can tell if that point is the global maximum. For the Cauchy location model, the problem does not go away with more data. James Reeds proved in 1985 that the number of local maxima that are not global has, as $n \to \infty$, approximately the Poisson law with the mean $\frac1\pi$ [@reeds1985]. So in about $1 - e^{-1/\pi} \approx 27\%$ of large samples, a false peak exists somewhere.

::: pitfall pit:mle-local-maximum (A root of the score need not be the MLE)
A program that solves $S_n(\theta) = 0$ returns a critical point, which may be a local maximum, a local minimum or a global maximum. Start from a consistent estimator, such as the median for a location model or the moment estimator, and the theory of @sec:mle-asymptotic applies to the root near it. Start from several points when the start is unsure, and compare the values of $\ell_n$ at the roots.
:::

## A first look at the EM algorithm

Some likelihoods are hard because a part of the data is missing. In a mixture, each observation comes from one of several groups, and the group is not recorded. Take two normal laws with known centres $\mu_1$ and $\mu_2$ and the variance 1, and the unknown weight $w$ of the first, so that $f(x; w) = w \, \varphi(x - \mu_1) + (1 - w) \, \varphi(x - \mu_2)$, where $\varphi$ is the standard normal density. If the groups were known, the MLE of $w$ would be the fraction of the observations in group 1. The EM algorithm replaces each unknown group label by its conditional probability given the current guess $w_k$:
$$ r_i = \frac{w_k \, \varphi(x_i - \mu_1)}{w_k \, \varphi(x_i - \mu_1) + (1 - w_k) \, \varphi(x_i - \mu_2)} , \qquad w_{k+1} = \frac1n \sum_{i=1}^n r_i . $$
The first step computes the expectation of the missing labels (E), and the second maximizes the likelihood of the completed data (M). Arthur Dempster, Nan Laird and Donald Rubin gave the general form of the method in 1977, and proved that each step does not decrease the likelihood [@dempster1977]. EM is slower than Newton's method near the maximum, but each step is simple, and it keeps $w$ inside $[0, 1]$ without any extra rule.

::: check chk:mle-computing
1. For Poisson counts with the sum $T$, write one Newton step and one scoring step from $\lambda_0$. Where does each land?
2. For the Cauchy model, why can Newton's method move away from a maximum while Fisher scoring always goes uphill?
3. In the EM step for the weight, what is $w_{k+1}$ when every $x_i$ is much closer to $\mu_1$ than to $\mu_2$?
:::
