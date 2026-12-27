---
title: Can we go back?
---

## Limits that are not sums

Let $a_0, a_1, a_2, \dots$ be complex numbers with the partial sums $s_n = a_0 + \dots + a_n$. There are two classical ways to give a value to $\sum a_n$ when the partial sums do not converge. The first is the limit of the [[cesaro-mean|arithmetic means]]
$$ \sigma_n = \frac{s_0 + s_1 + \dots + s_n}{n + 1} . $$
If $\sigma_n \to s$, the series is *(C, 1) summable* to $s$. The second is the limit of the [[abel-mean|Abel means]] $f(x) = \sum_{n \ge 0} a_n x^n$ as $x \to 1-$. We always assume that this power series converges for $0 \le x < 1$. If $f(x) \to s$, the series is *Abel summable* to $s$.

Each step in this chain is a theorem, with the same value $s$:
$$ \sum_{n=0}^\infty a_n = s \quad \Longrightarrow \quad \text{(C, 1) summable to } s \quad \Longrightarrow \quad \text{Abel summable to } s . $$
The second step is @prop:fejr-cesaro-abel. The two steps together are Abel's theorem (@thm:abel). None of the steps has a converse. For $a_n = (-1)^n$ the partial sums are $1, 0, 1, 0, \dots$, the means $\sigma_n$ tend to $\frac12$, and $f(x) = \frac{1}{1 + x} \to \frac12$. For $a_n = (-1)^n n$ the Abel means tend to $-\frac14$, and the numbers $\sigma_n$ do not converge (@exr:fejr-abel-not-cesaro).

But a series that oscillates for this reason has large terms. @fig:taub-two-ways shows what we shall prove. If the terms are not too negative, in the sense that $n a_n \ge -C$ with a constant $C$, then every arrow can be reversed. So a limit of Abel means, which depends on all the terms at once, says that each single partial sum with a large index is close to $s$.

::: figure fig:taub-two-ways {fig=n23-taub-two-ways width=0.85}
Convergence, summability by arithmetic means and Abel summability. The arrows to the right hold for each series. The dashed arrows to the left need a condition. Here the $a_n$ are real, and $n a_n \ge -C$ is assumed for all $n \ge 1$, with one constant $C$.
:::

## Primes

The second problem is the one of @eq:taub-factorial-mean. The function $\psi(x) = \sum_{n \le x} \Lambda(n)$ is a step function that is hard to compute, and the mean $\frac1x \sum_{n \le x} \psi(x/n)$ is $\ln x - 1$ with a small error. We want the size of $\psi(x)$.

If $\psi(x)/x$ has a limit $c$, then @eq:taub-factorial-mean gives $c = 1$ (@chk:taub-opening). But does the limit exist? In 1852 Chebyshev used the factorials and found that $\psi(x)/x$ stays between two positive numbers near 1 for large $x$ [@chebyshev1852]. This does not answer the question. The first proofs that the limit exists came in 1896, by Hadamard and by de la Vallée Poussin [@hadamard1896; @vallee1896].

## Both means are convolutions

Now we write the two problems in the same form. Let $s(y) = \sum_{0 \le n \le y} a_n$ for $y > 0$. For $t > 0$ we have $e^{-n/t} = \frac1t \int_n^\infty e^{-y/t} \, dy$, so
$$ \sum_{n=0}^\infty a_n e^{-n/t} = \frac1t \int_0^\infty s(y) e^{-y/t} \, dy . $$ {#eq:taub-abel-integral}
The interchange is allowed by @thm:fub-fubini, because $\sum |a_n| e^{-n/t} < \infty$ inside the interval of convergence. The left side is the Abel mean $f(e^{-1/t})$. The weight $\frac1t e^{-y/t}$ depends only on the quotient $y/t$, apart from the factor $\frac1t$. Quotients become differences when we take logarithms. We put $t = e^x$ and $y = e^u$, and get
$$ f(e^{-1/t}) = \int_{\mathbb{R}} k(x - u) h(u) \, du = (k * h)(x) , \qquad h(u) = s(e^u) , \quad k(v) = e^{-v} \exp(-e^{-v}) . $$ {#eq:taub-abel-convolution}

The mean of $\psi$ has the same form with a sum in the place of the integral. For $h(u) = e^{-u} \psi(e^u)$ and $x = e^u$,
$$ \frac1x \sum_{n \le x} \psi \Big( \frac xn \Big) = \sum_{n \ge 1} \frac1n \, h(u - \ln n) . $$
In @sec:taub-prime we integrate this once more, and then it is a convolution $k * h$ with a function $k$.

So in both problems we know the limit of $(k * h)(x)$ as $x \to \infty$, and we want the limit of $h$. There are two obstacles.

- The kernel can lose information. Let $k \in L^1(\mathbb{R})$, and let its transform $\hat k$ be zero at a point $\xi_0$. Then the function $h(x) = e^{2\pi i x \xi_0}$ has $k * h = \hat k(\xi_0) h = 0$. For $\xi_0 \ne 0$ this $h$ has no limit. For $\xi_0 = 0$ it is constant, and $k * h = 0$ does not tell us which constant. Wiener's theorem says that zeros of $\hat k$ are the only way in which a kernel in $L^1(\mathbb{R})$ loses information about bounded functions.
- A mean does not see a short peak. Even if all means of $h$ tend to $c$, the function $h$ can have peaks that become narrower and narrower. So we need a condition on $h$, and the right one says that $h$ cannot fall quickly.

The chapter treats power series first, in @sec:taub-tauber and @sec:taub-karamata, with polynomials and without Fourier transforms. The result is the theorem of Hardy and Littlewood (@thm:taub-hardy-littlewood). Then come the division by $\hat k$ in @sec:taub-division and Wiener's theorem in @sec:taub-wiener. The last sections use it: for power series again, for the prime number theorem, and for Dirichlet series with a pole.

::: check chk:taub-opening
1. Suppose that $\psi(x)/x \to c$ as $x \to \infty$. Show with @eq:taub-factorial-mean that $c = 1$.
2. Let $h(u) = s(e^u)$. Write the mean $\frac1t \int_0^t s(y) \, dy$ as $(k * h)(\ln t)$, and give $k$.
3. Let $a_n = (-1)^n$ for $n \ge 0$. For which constants $C$ does $n a_n \ge -C$ hold for all $n \ge 1$?
:::
