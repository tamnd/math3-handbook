---
title: The dominated convergence theorem
---

All three sequences of @sec:mct-escape lose their mass, and none of them has an integrable envelope. @fig:mct-no-envelope draws the smallest envelope of the plateaus, and @ex:mct-envelopes computed that its integral is the harmonic series.

::: figure fig:mct-no-envelope {fig=n6-mct-no-envelope width=0.85}
The plateaus $\frac1n \mathbf{1}_{[0, n]}$ for $n = 1, \dots, 6$ (thin lines) and their smallest envelope $\sup_n \frac1n \mathbf{1}_{[0, n]}$ (thick), which is $\frac1k$ on $(k - 1, k]$. The area under the envelope up to $K$ is $1 + \frac12 + \dots + \frac1K$, which grows without bound.
:::

Now take a sequence that has an integrable envelope. For $n \ge 1$ and $x > 0$ let
$$ f_n(x) = \frac{n \sin(x/n)}{x (1 + x^2)}, \qquad g(x) = \frac{1}{1 + x^2}. $$
Since $|\sin u| \le |u|$, we have $|f_n| \le g$, and $\int_0^\infty g \, dm = \frac{\pi}{2}$. Since $\frac{\sin u}{u} \to 1$ as $u \to 0$, $f_n(x) \to g(x)$ at every $x > 0$. @fig:mct-dominated shows the functions under their envelope.

::: figure fig:mct-dominated {fig=n6-mct-dominated width=0.85}
The functions $f_n(x) = \frac{n \sin(x/n)}{x(1 + x^2)}$ for $n = 1, 2, 4$ under the envelope $g(x) = \frac1{1 + x^2}$ (dashed), on $(0, 6]$. They rise toward $g$, and their integrals over $(0, \infty)$ are about $0.993$, $1.236$ and $1.390$. The theorem says that these integrals tend to $\int_0^\infty g \, dm = \frac{\pi}{2} \approx 1.571$.
:::

## The theorem

::: theorem thm:mct-dominated (Dominated convergence theorem)
Let $f_1, f_2, \dots$ and $f$ be measurable functions on $X$ with values in $\mathbb{R}$, with $f_n \to f$ almost everywhere. Let $g$ be integrable, with $|f_n| \le g$ almost everywhere for every $n$. Then $f$ is integrable,
$$ \lim_{n \to \infty} \int |f_n - f| \, d\mu = 0 , \qquad \text{and} \qquad \lim_{n \to \infty} \int f_n \, d\mu = \int f \, d\mu . $$ {#eq:mct-dominated}
:::

This is the **dominated convergence theorem**. An integrable $g$ with $|f_n| \le g$ for all $n$ is a **dominating function** for the sequence, an integrable envelope in the words of @sec:mct-escape.

::: proof
The countably many conditions hold together off one null set $N$. On $N$, set all the functions to $0$; by @prop:lint-zero-ae no integral changes. Now $f_n \to f$ and $|f_n| \le g$ at every point, so $|f| \le g$, and $f$ is integrable.

The functions $h_n = 2g - |f_n - f|$ are at least $0$, since $|f_n - f| \le |f_n| + |f| \le 2g$, and they tend to $2g$. Fatou's lemma gives
$$ \int 2g \le \liminf_n \int \big(2g - |f_n - f|\big) = \int 2g - \limsup_n \int |f_n - f| . $$
The number $\int 2g$ is finite, so we may subtract it: $\limsup_n \int |f_n - f| \le 0$. This is the first limit in @eq:mct-dominated. The second follows from $\big|\int f_n - \int f\big| \le \int |f_n - f|$.
:::

The proof uses Fatou's lemma once, on functions that cannot lose mass to infinity because $2g$ holds them down. In the example, the theorem gives
$$ \lim_{n \to \infty} \int_0^\infty \frac{n \sin(x/n)}{x(1 + x^2)} \, dx = \int_0^\infty \frac{dx}{1 + x^2} = \frac{\pi}{2} . $$

::: corollary cor:mct-bounded
Let $\mu(X) < \infty$, and let $f_n$ and $f$ be measurable, with $f_n \to f$ almost everywhere and $|f_n| \le C$ for a constant $C$. Then $\int f_n \to \int f$.
:::

::: proof
The constant $C$ is integrable, since $\int C \, d\mu = C \mu(X) < \infty$.
:::

This is the bounded convergence theorem. It needs $\mu(X) < \infty$: the plateaus and the bumps are bounded by $1$ on $[0, \infty)$, and they lose their mass.

## The theorems of N3

N3 stated the monotone and the dominated convergence theorems for its integral on $[a, b]$ and left the proofs to this volume. By @sec:lint-riemann, the integral of N3 is the integral against Lebesgue measure on $[a, b]$, so we can prove them now.

*Proof of @thm:leb-dominated-convergence.* The limit $f$ is measurable because Lebesgue measure is complete (@prop:mfn-ae-change). So this is @thm:mct-dominated for $\mu = m$ on $[a, b]$.

*Proof of @thm:leb-monotone-convergence.* Let $f_1 \le f_2 \le \cdots$ almost everywhere with $\int f_n \le C$. The functions $f_n - f_1$ are at least $0$ almost everywhere and increase, so by @thm:mct-monotone their limit $h$ has $\int h = \lim_n \int (f_n - f_1) \le C - \int f_1 < \infty$. So $h$ is integrable and finite almost everywhere (@prop:lint-finite-ae). There $f_n(x)$ converges to the finite number $f(x) = f_1(x) + h(x)$, and $\int f_n \to \int f_1 + \int h = \int f$.

::: check chk:mct-dominated
1. Use @thm:mct-dominated to find $\lim_n \int_0^1 \frac{n x}{1 + n^2 x^2} \, dx$. What is the envelope?
2. Why does the proof need $\int g < \infty$ at the step where it subtracts $\int 2g$?
3. On $[0, 1]$, does $x^n$ satisfy the hypotheses of @cor:mct-bounded? Find $\lim_n \int_0^1 x^n \, dx$.
:::
