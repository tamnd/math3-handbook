---
title: "Link: Dirichlet series and sums"
---

Analytic number theory reads the size of a sum $\sum_{n \le x} a_n$ from the poles of the series $\sum a_n n^{-s}$. We compare this with the harmonic sums of this chapter.

## Perron's formula as an inversion {#sec:melh-link-perron link=T3}

Let $a_n \in \mathbb{C}$, and let $\Lambda(s) = \sum_{n \ge 1} a_n n^{-s}$ converge absolutely for $\operatorname{Re} s = c > 0$. Let $g$ be the indicator of $(0, 1)$, so $g^*(s) = \frac1s$ for $\operatorname{Re} s > 0$. The harmonic sum is
$$ G(u) = \sum_{n=1}^\infty a_n \, g(nu) = \sum_{n < 1/u} a_n , \qquad G^*(s) = \frac{\Lambda(s)}{s} , $$ {#eq:melh-cutoff-sum}
by @thm:melh-harmonic. With $x = \frac1u$ the formula of @thm:melh-inversion would read
$$ \sum_{n < x} a_n = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Lambda(s) \, \frac{x^s}{s} \, ds . $$ {#eq:melh-perron}
This is [[perron-formula|Perron's formula]]. But $G$ has jumps, and $\frac{1}{s}$ is not integrable on the line, so @thm:melh-inversion does not apply. The formula needs three changes, which T3 proves with the kernel of @lem:anxf-perron-kernel. The integral is the limit of the integrals from $c - iT$ to $c + iT$. If $x$ is an integer, the last term counts with the factor $\frac12$. And for a finite $T$ there is an error with an explicit bound (@thm:anxf-perron).

| | this chapter | number theory |
| --- | --- | --- |
| weight | $g(nu)$ with a smooth $g$ | $n < x$ |
| transform of the weight | decays fast on vertical lines | $\frac1s$ |
| inversion | absolutely convergent | limit for $T \to \infty$ |
| parameter | $u \to 0+$ | $x = \frac1u \to \infty$ |

*Smooth weights.* The usual way around the slow decay is to replace $g$ by a smooth function $w$ with compact support. T3 has its own statement of the [[mellin-inversion-holomorphic|inversion of the Mellin transform]] for such $w$, with $w$ of class $C^2$ (@prop:anxf-mellin-inversion). There the transform decays like $|s|^{-2}$. @thm:melh-inversion asks for less, namely a continuous function with an integrable transform. The two definitions of the transform agree. The sum $\sum a_n w(\frac nx)$ is the harmonic sum of $w$ at $u = \frac1x$.

*The poles.* Let $a_n = d(n)$, so $\Lambda = \zeta^2$. The double pole of $\zeta(s)^2 \, \frac{x^s}{s}$ at $s = 1$ has the residue $x \ln x + (2\gamma - 1) x$, which is the main term for $\sum_{n \le x} d(n)$. With the weight $e^{-n/x}$ in place of the cutoff the residue is $x \ln x + \gamma x$, by @prop:melh-divisors. The first terms agree. The second ones do not, because $\Gamma(s)$ and $\frac1s$ have different derivatives at $s = 1$.

Let $a_n$ be the function of von Mangoldt, which is $\ln p$ if $n$ is a power $p^k$ of a prime $p$ with $k \ge 1$, and 0 otherwise. Its Dirichlet series is $-\frac{\zeta'(s)}{\zeta(s)}$. Its continuation has a pole at each zero $\rho$ of $\zeta$. When the line moves to the left, each zero gives a term $-\frac{x^\rho}{\rho}$. The zeros in the strip $0 < \operatorname{Re} s < 1$ are infinitely many. The sum over them converges only conditionally, and one needs horizontal lines that stay away from the zeros. For the binary sum of @ex:melh-binary we chose such lines by hand. In T3 this choice is a part of the proof.

Nothing later depends on this section.

::: check chk:melh-link-dirichlet-series
1. Use @eq:melh-perron in a formal way for $a_n = 1$ and $c > 1$. Which terms do the poles at $s = 1$ and $s = 0$ give, and what is the average of the error over one period?
2. Let $g(x) = 1 - x$ for $0 < x < 1$ and $g(x) = 0$ for $x \ge 1$. Compute $g^*$. Does @thm:melh-inversion apply to $\sum_n a_n g(nu)$ if $\Lambda$ converges absolutely on the line?
:::
