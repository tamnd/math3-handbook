---
title: Computing with zeros
---

The changes of sign of $Z(t)$ in @alg:anzf-sign-changes give a list of zeros on the critical line. Is the list complete? A pair of close zeros, or a zero off the line, would escape. The count $N(T)$ answers the question.

::: algorithm alg:anxf-zero-count (Count the zeros up to a height)
**Input:** a number $T \ge 14$ that is not the height of a zero.

1. Let $M = 5 \sqrt T \log T$, $\sigma = 2$, $v = \zeta(2 + iT)$, and let $\alpha \in (-\frac\pi2, \frac\pi2)$ be the argument of $v$.
2. While $\sigma > \frac12$:
   | Replace $\sigma$ by $\sigma - \frac{|v|}{2M}$, or by $\frac12$ if this is smaller.
   | Let $w = \zeta(\sigma + iT)$. Add the argument of $\frac wv$ to $\alpha$, and let $v = w$.
3. Compute $n = 1 + \frac{\vartheta(T) + \alpha}{\pi}$.

**Output:** $N(T)$, the integer nearest to $n$.
:::

For $\frac12 \le \sigma \le 2$ and $t \ge 14$ we have
$$ |\zeta'(\sigma + it)| \le 5 \sqrt t \log t . $$ {#eq:anxf-slope}
Differentiate the formula of @thm:anzf-zeta-em with $K = 0$ and $N = \lceil t \rceil$. The sum gives at most $2 \sqrt N \log N$. The remainder gives at most $(t + 2)(\log N + 2) N^{-1/2}$, and the other terms are small. So $\zeta$ changes by at most $\frac{|v|}{2}$ in one step, $\frac wv$ has a positive real part, and its argument is the true change. Between the sample points nothing can hide.

```go file=examples/T3/explicit/zeros.go region=argument
sigma, v := 2.0, zeta.Zeta(complex(2, T))
angle := cmplx.Phase(v) // on the line σ = 2 the real part of ζ is positive
for M := SlopeBound(T); sigma > 0.5; steps++ {
    if steps == 1e6 {
        return 0, steps, ErrSmall
    }
    sigma = math.Max(sigma-cmplx.Abs(v)/(2*M), 0.5)
    w := zeta.Zeta(complex(sigma, T))
    angle += cmplx.Phase(w / v) // |w - v| <= |v|/2, so this is the change of the argument
    v = w
}
return angle / math.Pi, steps, nil
```

For $T = 1000$ the program needs $3493$ steps and finds $N(1000) = 649$. The number $n$ is an integer up to $10^{-9}$. The search for changes of sign finds $649$ zeros. So all zeros with $0 < \gamma_\rho \le 1000$ are simple and lie on the critical line. In the same way the ten zeros up to $50$ in Chapter 2 are all. This is a proof apart from rounding: the program does not bound the errors of its floating-point numbers.

## The primes from a list of zeros

::: algorithm alg:anxf-psi-from-zeros (ψ from a list of zeros)
**Input:** a number $x > 1$ and the heights $\gamma_1, \dots, \gamma_n$ of the first zeros $\frac12 + i\gamma_j$.

1. Let $S = x - \log 2\pi - \frac12 \log(1 - x^{-2})$.
2. For $j = 1, \dots, n$ let $\rho = \frac12 + i\gamma_j$ and subtract $2 \operatorname{Re} \frac{x^\rho}{\rho}$ from $S$.

**Output:** $S$, an approximation to $\psi_0(x)$ by @thm:anxf-explicit.
:::

```go file=examples/T3/explicit/psi.go region=psi
sum := x - math.Log(2*math.Pi) - math.Log(1-1/(x*x))/2
for _, g := range gammas {
    sum -= Wave(x, g)
}
return sum
```

The table in @ex:anxf-table comes from this program. Its error term has no explicit constant, so the program proves nothing about $\psi$. With a smooth weight we get a proof. Take the mean of $\psi(x e^u)$ over $u = u_1 + \dots + u_m$, where each $u_j$ runs over $[-\delta, \delta]$. The errors in @eq:anxf-truncated are bounded here, so we may take the mean of @eq:anxf-explicit term by term. It multiplies the term of $\rho$ by $\big( \frac{\sinh \delta\rho}{\delta\rho} \big)^m$. Its modulus is at most $\big( \frac{\cosh \delta}{\delta |\gamma_\rho|} \big)^m$, so the zeros above the height $T$ add at most
$$ x \, \Big( \frac{\cosh \delta}{\delta T} \Big)^m \, T \sum_{|\gamma_\rho| > T} \frac{1}{\gamma_\rho^2} . $$ {#eq:anxf-smooth-tail}
The last sum is known without the zeros above $T$ (@exr:anxf-square-sum). With all zeros up to $1000$ it is less than $0.0020$.

If there is no prime power between $x e^{-m\delta}$ and $x e^{m\delta}$, then the mean is $\psi(x)$ itself. For example there is none between $19$ and $23$. With $m = 6$, $x = \sqrt{19 \cdot 23} = 20.905$ and the $649$ pairs the program finds $\psi(x) = 19.26566$, and the bound is $2.5 \cdot 10^{-6}$. Between $199$ and $211$ the best choice $m = 11$ gives $0.0084$. But between $997$ and $1009$ the best choice $m = 2$ gives only $217$: the gap is too short for zeros up to $1000$. To see single primes near $x$ one needs zeros up to a height somewhat above $x$.

The same idea computes $\pi(x)$. Lagarias and Odlyzko showed that a smooth weight, zeros or values of $\zeta$ up to a height near $\sqrt x$, and a sieve in a short interval around $x$ are enough [@lagariasodlyzko1987]. The time is about $x^{1/2}$, while the best methods with sieves and combinatorics need about $x^{2/3}$. Platt computed $\pi(10^{24})$ in this way, without any hypothesis [@platt2015].

::: check chk:anxf-computing
1. Why must the step in @alg:anxf-zero-count depend on $|\zeta(\sigma + iT)|$?
2. The search for changes of sign finds $27$ zeros up to $T = 100$. What do you conclude?
3. Why does @alg:anxf-psi-from-zeros not prove a value of $\psi(x)$?
:::
