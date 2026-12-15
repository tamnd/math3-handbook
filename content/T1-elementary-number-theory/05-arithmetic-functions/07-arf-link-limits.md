---
title: "Link: limits of averages"
---

This section restates the estimates of @sec:arf-averages as limits, for the readers of N1. The later chapters do not depend on it.

## Average orders {#sec:arf-limits link=N1}

The bounds of @sec:arf-averages hold for every $x \geq 1$, and they give [[limit-of-sequence|limits]] at once. Divide @thm:arf-divisor-sum by $x \log x$: the quotient $D(x)/(x \log x)$ lies within $1/\log x$ of 1, so
$$
\lim_{x \to \infty} \frac{1}{x \log x} \sum_{n \leq x} \tau(n) = 1 .
$$
One says that $\tau(n)$ has the average order $\log n$: the average of $\tau(n)$ over $n \leq x$ behaves like $\log x$, although $\tau(n) = 2$ for every prime. In the same way @prop:arf-phi-sum gives
$$
\lim_{x \to \infty} \frac{1}{x^2} \sum_{n \leq x} \varphi(n) = \frac{3}{\pi^2}, \qquad \lim_{N \to \infty} \frac{C(N)}{N^2} = \frac{6}{\pi^2} ,
$$
so $\varphi(n)$ has the average order $6n/\pi^2$, and the density of the coprime pairs is $6/\pi^2$.

The proof of @lem:arf-harmonic is the integral test for the [[harmonic-series|harmonic series]]. N1 sharpens it: the difference $H(n) - \log n$ decreases to [[euler-constant|Euler's constant]] $\gamma = 0.5772\ldots$, and the error is less than $1/n$. With this, the hyperbola method of @prop:arf-hyperbola gives
$$
\lim_{x \to \infty} \Big( \frac{D(x)}{x} - \log x \Big) = 2\gamma - 1 ,
$$
the limit that @fig:arf-tau-average approaches. In the notation of D1 and N1, these results read $D(x) = x \log x + O(x)$, then $D(x) = x \log x + (2\gamma - 1)x + O(\sqrt{x})$, and $\Phi(x) = 3x^2/\pi^2 + O(x \log x)$. The bounds of this chapter give the constants in the $O$ explicitly.
