---
title: Energy
---

The energy of a wave $f$ on the circle is $\lVert f \rVert_2^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |f(\theta)|^2 \, d\theta$, the mean of $|f|^2$. With the inner product $\langle f, g \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{f(\theta)} \, g(\theta) \, d\theta$ of N7, the coefficient of @def:fser-fourier-coefficient is $\hat f(n) = \langle e_n, f \rangle$. For a trigonometric polynomial $P = \sum_{|n| \le N} c_n e_n$, the orthogonality relations @eq:fser-orthogonality give
$$ \lVert P \rVert_2^2 = \sum_{|n| \le N} |c_n|^2 . $$
The energy of the sum is the sum of the energies $|c_n|^2$ of the harmonics, as for orthogonal vectors in the plane. N7 proved that the same holds for every $f \in L^2(\mathbb{T})$:
$$ \lVert f \rVert_2^2 = \sum_{n \in \mathbb{Z}} |\hat f(n)|^2 . $$ {#eq:ltwo-parseval}
This is Parseval's identity (@thm:hilb-parseval) for the trigonometric system, which is complete by @thm:hilb-trig-complete. That proof of completeness used the Stone-Weierstrass theorem, through @cor:sw-trigonometric.

::: example ex:ltwo-triangle (The energy of the triangle wave)
The triangle wave $f(\theta) = |\theta|$ has $\lVert f \rVert_2^2 = \frac{\pi^2}{3} \approx 3.2899$ (@chk:fser-circle). Its coefficients are $\hat f(0) = \frac{\pi}{2}$, $\hat f(n) = -\frac{2}{\pi n^2}$ for odd $n$ and $0$ for the other $n$ (@ex:fser-three-waves). The mean carries $\frac{\pi^2}{4} \approx 2.4674$ of the energy, and the pair $n = \pm 1$ carries $\frac{8}{\pi^2} \approx 0.8106$. All the other harmonics together carry $0.0119$. By @eq:ltwo-parseval,
$$ \frac{\pi^2}{3} = \frac{\pi^2}{4} + \frac{8}{\pi^2} \sum_{k \text{ odd}, \, k > 0} \frac{1}{k^4} , $$
which gives the sum $\frac{\pi^4}{96}$ of @exr:fser-odd-fourth.
:::

The slope of the triangle wave gives the sum of $1/k^2$ again. The triangle wave is continuous and piecewise $C^1$, and its derivative is the square wave, of energy $1$. By @prop:fser-derivative the coefficients of $f'$ are $i n \hat f(n)$, so @eq:ltwo-parseval for $f'$ reads
$$ 1 = \sum_{n \in \mathbb{Z}} n^2 |\hat f(n)|^2 = \frac{8}{\pi^2} \sum_{k \text{ odd}, \, k > 0} \frac{1}{k^2} . $$ {#eq:ltwo-slope}
So the odd reciprocal squares add up to $\frac{\pi^2}{8} \approx 1.2337$. @cor:fser-odd-squares found this value from the convergence of the series at $0$. The even terms $\frac{1}{(2m)^2}$ make up a quarter of $\zeta(2) = \sum_{n \ge 1} \frac{1}{n^2}$. So $\frac34 \zeta(2) = \frac{\pi^2}{8}$, and $\zeta(2) = \frac{\pi^2}{6}$, the value that N7 found from the sawtooth (@prop:hilb-basel).

## Energy from samples

With $M$ samples $f(\theta_j)$, $\theta_j = 2\pi j / M$, the energy is close to the mean of $|f(\theta_j)|^2$, by the trapezoid rule. The coefficients $c_n$ of @eq:fser-trapezoid are the discrete Fourier transform of the samples divided by $M$. The transform is $\sqrt{M}$ times a unitary map (@prop:cip-dft-unitary), so the mean of the $|f(\theta_j)|^2$ equals $\sum_{n=0}^{M-1} |c_n|^2$ exactly. This is Parseval's identity for $M$ points.

::: algorithm alg:ltwo-energy (Energy from samples)
1. input: a function $f$ on $\mathbb{T}$, the number $M$ of samples
2. $e \leftarrow \frac{1}{M} \sum_{j=0}^{M-1} |f(\theta_j)|^2$, where $\theta_j = 2\pi j / M$
3. $c_0, \dots, c_{M-1} \leftarrow$ the coefficients @eq:fser-trapezoid of the samples
4. return $e$ and $\sum_{n=0}^{M-1} |c_n|^2$, which are equal
:::

```go file=examples/N8/parseval/parseval.go region=energy
e := 0.0
for j := 0; j < M; j++ {
    v := f(2 * math.Pi * float64(j) / float64(M))
    e += v * v
}
return e / float64(M)
```

For the triangle wave and $M = 1025$, the two numbers agree to $10^{-9}$, and both are within $10^{-4}$ of $\frac{\pi^2}{3}$.

The chapter goes on as follows. Section 3.2 proves completeness again, from Fejér's theorem. Section 3.3 shows that every square summable sequence is a sequence of coefficients. Sections 3.4 and 3.5 read smoothness and absolute convergence from the coefficients. Section 3.6 defines the coefficients of a measure, and Section 3.7 computes $\zeta(2k)$.

::: check chk:ltwo-examples
1. What is the energy of $e_3 + 2 e_{-1}$?
2. In @ex:ltwo-triangle, why does the pair $n = \pm 1$ carry $\frac{8}{\pi^2}$ and not $\frac{4}{\pi^2}$?
3. The square wave has the coefficients $\frac{2}{\pi i n}$ for odd $n$. Why can @eq:ltwo-slope not be applied to it, with its derivative in place of $f'$?
:::
