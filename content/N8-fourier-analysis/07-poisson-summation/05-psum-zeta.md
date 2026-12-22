---
title: The zeta function and Gauss sums
---

Two famous results follow from the law of the theta function. One uses it on the positive axis, and the other near points of the imaginary axis.

## The functional equation, read again

N5 proved the functional equation $\Lambda(s) = \Lambda(1 - s)$ of the zeta function (@thm:gz-functional-equation), where $\Lambda(s) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$. We do not repeat the proof, but look at the place where Poisson summation enters. For $\operatorname{Re} s > 1$, @eq:gz-riemann-integral reads
$$ \Lambda(s) = \int_0^\infty \frac{\vartheta(t) - 1}{2} \, t^{s/2 - 1} \, dt . $$
At $t \to \infty$ the integrand decays exponentially for every $s$. At $t \to 0$ it is of the size $t^{-1/2 + \operatorname{Re} s/2 - 1}$, which is integrable only for $\operatorname{Re} s > 1$. The law $\vartheta(t) = t^{-1/2} \vartheta(\frac1t)$ moves the part over $(0, 1)$ to $(1, \infty)$, where all is well. The result is @eq:gz-lambda. It is symmetric under $s \mapsto 1 - s$, because the map $t \mapsto \frac1t$ exchanges the two halves.

The two poles of $\Lambda$ come from the terms with index $0$ in the Poisson formula. The term $n = 0$ is the $1$ that is subtracted from $\vartheta$, and it gives $-\frac1s$. The term $k = 0$ is $t^{-1/2} = \hat f(0)$, and it gives $\frac{1}{s - 1}$. So the pole of $\zeta$ at $1$ is the integral of the Gaussian. The Gaussian is a convenient choice, but not the only one: @exr:psum-zeta-general proves the functional equation from any even Schwartz function.

## A sum of Gauss

Let $N \ge 1$ be an integer. The quadratic Gauss sum is
$$ G(N) = \sum_{n=0}^{N-1} e^{2\pi i n^2/N} . $$ {#eq:psum-gauss-def}
Its $N$ terms lie on the unit circle. For $N = 5$ the squares modulo $5$ are $0, 1, 4, 4, 1$, so
$$ G(5) = 1 + 2 e^{2\pi i/5} + 2 e^{-2\pi i/5} = 1 + 4 \cos 72^\circ = 1 + (\sqrt5 - 1) = \sqrt5 = 2.2360680 . $$

::: figure fig:psum-gauss-sum {fig=n8-psum-gauss-sum width=0.95}
The partial sums of $G(p)$, joined by unit steps from $0$. (a) $p = 5$: the path ends at $\sqrt5 = 2.2361$ on the real axis. (b) $p = 13$: the path ends at $\sqrt{13} = 3.6056$. The steps for $n$ and $p - n$ are equal, so the second half of the path repeats the first half in the reverse order.
:::

The volume T1 on number theory defines, for an odd prime $p$, the Gauss sum with the Legendre symbol, $\sum_a \big( \frac ap \big) e^{2\pi i a/p}$. It is the same number: $1 + \big( \frac ap \big)$ is the number of $n$ modulo $p$ with $n^2 \equiv a$, and $\sum_a e^{2\pi i a/p} = 0$. T1 shows by algebra that its square is $p$ or $-p$ and deduces quadratic reciprocity. So $G(p)$ is one of two numbers, $\pm\sqrt p$ or $\pm i\sqrt p$. The sign is harder, and Gauss needed four years to find it. The paths of @fig:psum-gauss-sum end on the positive side. Poisson summation proves that they always do.

::: proposition prop:psum-gauss-sum (The value of the Gauss sum)
For every integer $N \ge 1$,
$$ G(N) = \frac{(1 + i)(1 + i^{-N})}{2} \, \sqrt N . $$ {#eq:psum-gauss-sum}
In particular, for an odd prime $p$, $G(p) = \sqrt p$ if $p \equiv 1 \pmod 4$ and $G(p) = i\sqrt p$ if $p \equiv 3 \pmod 4$.
:::

::: proof
The plan is to put $z = \varepsilon - \frac{2i}{N}$ in $\vartheta(z) = z^{-1/2} \vartheta(\frac1z)$ and to compare the two sides as $\varepsilon \to 0$ from above. The following estimate serves both. Let $q \ge 1$ and $b$ be integers and $\operatorname{Re} w > 0$. Put $x = \frac bq$ and $z = q^2 w$ in @eq:psum-theta-shift:
$$ \sum_{n \equiv b \; (q)} e^{-\pi w n^2} = \frac{1}{q\sqrt w} \, (1 + E), \qquad |E| \le 2 \sum_{k=1}^{\infty} e^{-\pi k^2 \rho/q^2}, \quad \rho = \operatorname{Re} \frac1w . $$ {#eq:psum-gauss-class}
The sum is over all $n \in \mathbb{Z}$ in one class modulo $q$. If $q$ is fixed and $\rho \to \infty$, then $E \to 0$.

The left side. Since $n^2$ modulo $N$ depends only on $n$ modulo $N$, we sort the terms of $\vartheta(\varepsilon - \frac{2i}{N}) = \sum_n e^{-\pi\varepsilon n^2} e^{2\pi i n^2/N}$ by the class $b$ of $n$, and use @eq:psum-gauss-class with $q = N$ and $w = \varepsilon$:
$$ \sqrt\varepsilon \; \vartheta\Big( \varepsilon - \frac{2i}{N} \Big) = \sum_{b=0}^{N-1} e^{2\pi i b^2/N} \, \sqrt\varepsilon \sum_{n \equiv b \; (N)} e^{-\pi\varepsilon n^2} \to \frac{G(N)}{N} . $$

The right side. Since $z = -\frac{2i}{N} \big( 1 + \frac{iN\varepsilon}{2} \big)$, we have
$$ \frac1z = \frac{iN}{2} \cdot \frac{1}{1 + iN\varepsilon/2} = \frac{iN}{2} + w, \qquad w = \frac{N^2\varepsilon/4}{1 + iN\varepsilon/2} . $$
Here $\frac1w = \frac{4}{N^2\varepsilon} + \frac{2i}{N}$, so $\operatorname{Re} w > 0$ and $\rho = \frac{4}{N^2\varepsilon} \to \infty$. In $\vartheta(\frac1z) = \sum_n e^{-\pi i N n^2/2} e^{-\pi w n^2}$ the first factor depends only on the parity of $n$. For even $n$ it is $1$. For odd $n$ we have $n^2 \equiv 1 \pmod 8$, and it is $e^{-\pi i N/2} = i^{-N}$. So @eq:psum-gauss-class with $q = 2$ and $b = 0, 1$ gives
$$ \vartheta\Big( \frac1z \Big) = \frac{1}{2\sqrt w} \big( (1 + E_0) + i^{-N} (1 + E_1) \big), \qquad E_0, E_1 \to 0 . $$
Since $w/\varepsilon \to \frac{N^2}{4}$, $\sqrt\varepsilon \; \vartheta(\frac1z) \to \frac{1 + i^{-N}}{N}$. Finally $\frac1z \to \frac{iN}{2}$, and the root with positive real part of this limit is $\sqrt{N/2} \; e^{\pi i/4} = \frac{1 + i}{2} \sqrt N$. So
$$ \sqrt\varepsilon \; z^{-1/2} \, \vartheta\Big( \frac1z \Big) \to \frac{(1 + i)\sqrt N}{2} \cdot \frac{1 + i^{-N}}{N} . $$
The two limits are equal, and multiplying by $N$ gives @eq:psum-gauss-sum. For $p \equiv 1 \pmod 4$ the factor is $\frac{(1 + i)(1 - i)}{2} = 1$, and for $p \equiv 3 \pmod 4$ it is $\frac{(1 + i)^2}{2} = i$.
:::

Near the point $-\frac{2i}{N}$ of the imaginary axis $\vartheta$ grows like $\frac{G(N)}{N\sqrt\varepsilon}$: the Gauss sum measures the size of the theta function there. The formula also covers even $N$. For $N = 4m$ the factor is $1 + i$, and for $N = 4m + 2$ it is $0$. For example $G(2) = 1 + e^{\pi i} = 0$ and $G(4) = 1 + i + 1 + i = 2(1 + i)$.

::: algorithm alg:psum-gauss-sum (Partial sums of the Gauss sum)
1. input: an integer $N \ge 1$.
2. Set $s = 0$. For $n = 0, 1, \dots, N - 1$ compute $r = n^2 \bmod N$ in integers, add $\cos\frac{2\pi r}{N} + i \sin\frac{2\pi r}{N}$ to $s$, and store $s$.
3. output: the list of partial sums. The last one is $G(N)$.
:::

```go file=examples/N8/poisson/poisson.go region=gauss
```

The reduction $r = n^2 \bmod N$ keeps the angle in $[0, 2\pi)$, where the cosine and the sine are accurate. The program gives $G(5) = 2.2360680$, $G(7) = 2.6457513 \, i$ and $G(13) = 3.6055513$, and it agrees with @eq:psum-gauss-sum for every $N \le 200$ to within $10^{-11}$.

::: check chk:psum-zeta
1. Find $G(8)$ from @eq:psum-gauss-sum, and check it from the definition.
2. In the integral for $\Lambda(s)$, which power of $t$ would replace $t^{-1/2}$ near $0$ if the sum were over $\mathbb{Z}^2$, with $\vartheta(t)^2$ in place of $\vartheta(t)$?
3. Show that $|G(N)|^2$ is $N$, $2N$, $N$ or $0$ when $N$ is $1$, $0$, $3$ or $2$ modulo $4$.
:::
