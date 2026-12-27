---
title: Zeros and primes
---

Riemann's memoir connected the zeros of $\zeta$ in the critical strip with the primes. Let $\pi(x)$ be the count of the primes $p \le x$. For large $x$, $\pi(x)$ is close to $x / \ln x$. This section proves the fact about the zeros that gives this law, and it states the law and Riemann's hypothesis.

## No zeros on the line Re s = 1

For $\operatorname{Re} s > 1$ the half plane is simply connected and $\zeta$ has no zeros there, so $\zeta$ has a logarithm (@cor:cint-log-simply-connected). The Euler product @eq:gz-euler-product and the series $-\ln(1 - w) = \sum_{k \ge 1} w^k / k$ give one of them:
$$ \log \zeta(s) = \sum_p \sum_{k = 1}^{\infty} \frac{1}{k \, p^{ks}} . $$ {#eq:gz-log-zeta}
Its real part is $\ln |\zeta(s)|$. With $s = \sigma + it$, the real part of $p^{-kit}$ is $\cos(kt \ln p)$.

::: theorem thm:gz-no-zeros-line (No zeros on the line Re s = 1)
For every real $t \ne 0$, $\zeta(1 + it) \ne 0$.
:::

::: proof
For every real $\phi$,
$$ 3 + 4 \cos \phi + \cos 2\phi = 2 (1 + \cos \phi)^2 \ge 0 . $$
Let $\sigma > 1$. Take the real part of @eq:gz-log-zeta at $\sigma$, at $\sigma + it$ and at $\sigma + 2it$, with the weights $3$, $4$ and $1$:
$$ \ln \big| \zeta(\sigma)^3 \zeta(\sigma + it)^4 \zeta(\sigma + 2it) \big| = \sum_p \sum_{k \ge 1} \frac{3 + 4 \cos \phi_{p,k} + \cos 2\phi_{p,k}}{k \, p^{k\sigma}} \ge 0 , $$
where $\phi_{p,k} = kt \ln p$. So the product $P(\sigma) = \zeta(\sigma)^3 \zeta(\sigma + it)^4 \zeta(\sigma + 2it)$ has $|P(\sigma)| \ge 1$.

Suppose that $\zeta(1 + it) = 0$. Then $\zeta$ has a zero of some order $m \ge 1$ at $1 + it$, and $|\zeta(\sigma + it)| \le C (\sigma - 1)$ for $\sigma$ near $1$. By @thm:gz-zeta-continuation, $|\zeta(\sigma)| \le \frac{2}{\sigma - 1}$ near $1$. Since $2t \ne 0$, $\zeta$ is holomorphic at $1 + 2it$, and $\zeta(\sigma + 2it)$ stays bounded. So
$$ |P(\sigma)| \le \frac{8}{(\sigma - 1)^3} \cdot C^4 (\sigma - 1)^4 \cdot C' = 8 C^4 C' (\sigma - 1) , $$
which tends to $0$ as $\sigma \to 1^+$. This contradicts $|P(\sigma)| \ge 1$.
:::

::: lean thm:gz-no-zeros-line
:::

## The prime number theorem

::: theorem thm:gz-prime-number (Prime number theorem)
As $x \to \infty$,
$$ \pi(x) \sim \frac{x}{\ln x} , \quad \text{that is,} \quad \lim_{x \to \infty} \frac{\pi(x) \ln x}{x} = 1 . $$
:::

::: lean thm:gz-prime-number
:::

Hadamard [@hadamard1896] and de la Vallée Poussin [@vallee1896] proved it in 1896, independently. Both proofs rest on @thm:gz-no-zeros-line, together with bounds for $\zeta$ near the line $\operatorname{Re} s = 1$ and a contour integral of $\zeta'(s)/\zeta(s)$. The volume on analytic number theory gives a complete proof. At $x = 10^6$, $\pi(x) = 78498$ and $x / \ln x \approx 72382$, so the ratio is $1.08$. It tends to $1$ slowly.

## The Riemann hypothesis

Riemann computed the first zeros in the strip and wrote that it is likely that all of them lie on the critical line [@riemann1859]. This is the **Riemann hypothesis**: every zero of $\zeta$ in the critical strip $0 < \operatorname{Re} s < 1$ has the real part $\frac12$. It has no refereed proof or disproof as of December 2026. A preprint of OpenAI, dated December 11, 2026, claims it for $\zeta$ and for the zeta function of every number field [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. It is known that infinitely many zeros lie on the line, and computations have checked more than $10^{12}$ of the first zeros there.

On the critical line the functional equation gives a real function. Let $s = \frac12 + it$ with $t$ real. By @eq:gz-functional-equation, $\Lambda(\frac12 + it) = \Lambda(\frac12 - it) = \overline{\Lambda(\frac12 + it)}$, so $\Lambda(\frac12 + it)$ is real. Divide by the modulus of the gamma factor. The Hardy function
$$ Z(t) = \frac{\pi^{1/4} \, \Lambda(\frac12 + it)}{|\Gamma(\frac14 + \frac{it}{2})|} = e^{i\vartheta(t)} \, \zeta\Big( \frac12 + it \Big) , \quad e^{i\vartheta(t)} = \frac{\pi^{-it/2} \, \Gamma(\frac14 + \frac{it}{2})}{|\Gamma(\frac14 + \frac{it}{2})|} , $$ {#eq:gz-hardy-z}
is real and continuous, and $|Z(t)| = |\zeta(\frac12 + it)|$. Each sign change of $Z$ on an interval is a zero of $\zeta$ on the critical line. The opening figure of this chapter shows $|Z(t)|$ for $0 \le t \le 40$, with the six zeros $14.1347$, $21.0220$, $25.0109$, $30.4249$, $32.9351$ and $37.5862$.

## Computing the zeta function

The alternating series @eq:gz-eta converges for $\operatorname{Re} s > 0$, but slowly. Borwein [@borwein2000] gave weights that make it converge fast. For an integer $n \ge 1$ let
$$ d_k = n \sum_{i = 0}^{k} \frac{(n + i - 1)! \, 4^i}{(n - i)! \, (2i)!} \quad (0 \le k \le n) . $$
Then for $\operatorname{Re} s \ge \frac12$ the alternating sum is
$$ \sum_{m = 1}^{\infty} \frac{(-1)^{m + 1}}{m^s} = \frac{1}{d_n} \sum_{k = 0}^{n - 1} \frac{(-1)^k (d_n - d_k)}{(k + 1)^s} + e_n(s) , $$
and the error in $\zeta(s)$ is at most $\frac{2}{(3 + \sqrt8)^n} \cdot \frac{1}{|\Gamma(s)| \, |1 - 2^{1 - s}|}$. Since $1/|\Gamma(\frac12 + it)| = \sqrt{\cosh(\pi t)/\pi}$ (@exr:gz-gamma-critical), $n$ must grow in proportion to $|t|$.

::: algorithm alg:gz-zeta (The zeta function by Borwein's weights)
1. given $s \ne 1$ and the count $n$
2. if $\operatorname{Re} s < \frac12$
3. | return $2^s \pi^{s - 1} \sin(\frac{\pi s}{2}) \, \Gamma(1 - s) \, \zeta(1 - s)$, with $\Gamma$ by @alg:gz-lanczos
4. compute $d_0, \dots, d_n$, each term of the sum from the term before it
5. set $\eta = \sum_{k = 0}^{n - 1} (-1)^k \frac{d_n - d_k}{d_n} (k + 1)^{-s}$
6. return $\eta / (1 - 2^{1 - s})$
:::

Step 3 is @eq:gz-asymmetric with $s$ and $1 - s$ exchanged. Step 5 is the sum.

```go file=examples/N5/zeta/zeta.go region=eta
d := weights(n)
var sum complex128
for k := 0; k < n; k++ {
    e := complex((d[n]-d[k])/d[n], 0)
    if k%2 == 1 {
        e = -e
    }
    sum += e * cmplx.Pow(complex(float64(k+1), 0), -s)
}
return sum
```

The tests check $\zeta(2) = \frac{\pi^2}{6}$, $\zeta(4)$, $\zeta(0) = -\frac12$, $\zeta(-1) = -\frac1{12}$ and $\zeta(-3) = \frac1{120}$, and the six zeros on the critical line for $0 < t < 40$. With $n = 60$ the sign changes of $Z$ are near $14.13$, $21.02$ and $25.01$, and bisection finds them to $10^{-9}$. @exr:gz-hardy-zeros asks for the computation.

::: check chk:gz-primes
1. Check the identity $3 + 4 \cos \phi + \cos 2\phi = 2 (1 + \cos \phi)^2$.
2. Why does the proof of @thm:gz-no-zeros-line fail at $t = 0$?
3. The Hardy function changes sign near $14.13$. Why does this give a zero of $\zeta$ on the critical line and not only near it?
:::
