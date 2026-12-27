---
title: "Tauberian theorems: Hardy-Littlewood and Wiener"
---

A mean hides the values that it is made of. Suppose that we know all means of a certain kind. Can we find the size of the values? The most famous case is about prime numbers. Let $\Lambda(n) = \ln p$ if $n$ is a power $p^k$ of a prime number $p$ with $k \ge 1$, and $\Lambda(n) = 0$ for all other $n$. Let $\psi(x) = \sum_{n \le x} \Lambda(n)$. Every integer is a product of primes, and this gives an exact formula for a mean of $\psi$:
$$ \frac1x \sum_{n \le x} \psi \Big( \frac xn \Big) = \frac{\ln \lfloor x \rfloor !}{x} = \ln x - 1 + O \Big( \frac{\ln 2x}{x} \Big) , \qquad x \ge 1 . $$ {#eq:taub-factorial-mean}
So the mean is known with a small error. Does it follow that $\psi(x)/x \to 1$? @fig:taub-primes suggests this. The curve of $\psi(x)/x$ settles quickly near 1. The curve of $\pi(x) \ln x / x$, where $\pi(x)$ is the number of primes up to $x$, is still at 1.084 for $x = 10^6$.

::: figure fig:taub-primes {fig=n23-taub-primes width=0.85}
The quotients $\psi(x)/x$ (dark) and $\pi(x) \ln x/x$ (light) for $10 \le x \le 10^6$, on a logarithmic scale for $x$. The dashed line has the height 1. At $x = 10^6$ the values are $0.9996$ and $1.0845$.
:::

A theorem that goes from a mean back to the values is called Tauberian, after Alfred Tauber. It is false without an extra condition. For $\psi$ the condition is that $\psi$ never decreases. For a series $\sum a_n$ the usual condition is that $n a_n$ has a lower bound.

This chapter has two main theorems. The theorem of Hardy and Littlewood goes from the limit of a power series at 1 to the sum of the series. Wiener's theorem treats all means with a kernel at once, and its condition is about the Fourier transform of the kernel: it has no zero. We prove Wiener's theorem from the beginning, by a division of Fourier transforms. Then the mean of $\psi$ above gives the prime number theorem. The proof uses two facts on the zeta function. Near the line $\operatorname{Re} s = 1$ it is holomorphic except for a simple pole at 1, and it has no zero on this line.

## Goals

After this chapter you can:

- say which condition lets you go from Abel means or arithmetic means back to convergence, and give an example without the condition;
- prove the theorem of Hardy and Littlewood with Karamata's polynomials;
- divide by a Fourier transform without zeros on a compact interval, inside $L^1(\mathbb{R})$;
- write a mean as a convolution $k * h$ and test the transform of its kernel for zeros;
- use Wiener's theorem and Pitt's form of it for functions that decrease slowly;
- prove the prime number theorem from the size of $\ln \lfloor x \rfloor !$ and from $\zeta(1 + it) \ne 0$;
- find mean values of arithmetic functions from the pole of a Dirichlet series.

## Prerequisites

From N1 you need Abel's theorem on power series (@thm:abel), Taylor's formula (@thm:taylor-lagrange) and Weierstrass's theorem on approximation by polynomials (@thm:weierstrass-approximation).

From N6 you need the convergence theorems (@thm:mct-monotone, @thm:mct-dominated, @prop:mct-series) and the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini). You also need some facts on $L^1(\mathbb{R})$: translations are continuous (@prop:lsp-translation), a convolution satisfies $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$ (@prop:lsp-young-convolution), step functions are dense (@thm:lsp-dense), and the space is complete (@thm:lsp-riesz-fischer). We use the convergence theorems for functions with complex values, by looking at the real part and the imaginary part.

From N8 you need [[abel-mean|Abel means]] (@def:fejr-abel-mean) and [[cesaro-mean|Cesàro means]] (@def:fejr-cesaro-mean). You also need the [[fourier-transform]] on $L^1(\mathbb{R})$: the rules (@prop:ftr-rules), the transform of a convolution (@thm:ftr-convolution), the [[riemann-lebesgue-lemma]] (@thm:ftr-riemann-lebesgue) and inversion (@thm:ftr-inversion, @cor:ftr-injective). From N5 you need the [[riemann-zeta-function]] with its [[euler-product]] (@thm:gz-euler-product), its continuation (@thm:gz-zeta-continuation) and the theorem that it has no zero on the line $\operatorname{Re} s = 1$ (@thm:gz-no-zeros-line). The gamma function has no zeros (@cor:gz-gamma-no-zeros).

Our Fourier transform is $\hat f(\xi) = \int_{\mathbb{R}} f(x) e^{-2\pi i x \xi} \, dx$, and $(f * g)(x) = \int_{\mathbb{R}} f(x - y) g(y) \, dy$. For $x > 0$, $\ln x$ is the natural logarithm, and $\lfloor x \rfloor$ is the largest integer that is at most $x$. In this chapter $\psi$ is always the sum of the numbers $\Lambda(n)$, and not the logarithmic derivative of $\Gamma$. A number under the sign $O$ may depend on the parameters that the text names, and on nothing else. The *error* of an approximation is the approximation minus the exact value.
