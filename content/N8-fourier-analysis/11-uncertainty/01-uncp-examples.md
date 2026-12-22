---
title: Narrow and wide
---

## Scaling

If $g(x) = f(\delta x)$ with $\delta > 0$, then $\hat g(\xi) = \delta^{-1} \hat f(\xi/\delta)$ (@prop:ftr-rules). So scaling makes one side narrow by the factor that makes the other side wide. For the Gaussian this is the product of widths of @fig:uncp-opening. But another function could be narrow on both sides. To exclude this, we need a bound over all functions.

A width in the strictest sense is the length of an interval outside which the function is $0$. With this measure no function is narrow on both sides, for a reason that comes from complex analysis.

::: proposition prop:uncp-compact-support (Transforms of functions with compact support) {lean="none: Mathlib has no entire extension of the transform of a function with compact support"}
Let $f \in L^1(\mathbb{R})$ be $0$ almost everywhere outside $[-R, R]$.

1. The function
$$ F(z) = \int_{-R}^{R} f(x) \, e^{-2\pi i x z} \, dx \qquad (z \in \mathbb{C}) $$ {#eq:uncp-extension}
is entire, equals $\hat f$ on $\mathbb{R}$, and satisfies $|F(\xi + i\eta)| \le e^{2\pi R |\eta|} \lVert f \rVert_1$.
2. If $\hat f$ is $0$ on a set of real numbers with a limit point, then $f = 0$ almost everywhere. So for $f \ne 0$ the functions $f$ and $\hat f$ cannot both have compact support.
:::

::: proof
For part 1, expand the exponential. For fixed $z$ the partial sums of $\sum_k \frac{(-2\pi i x z)^k}{k!} f(x)$ are bounded by $e^{2\pi R |z|} |f(x)|$, which is integrable. By dominated convergence (@thm:mct-dominated),
$$ F(z) = \sum_{k=0}^{\infty} \frac{(-2\pi i)^k}{k!} \Big( \int_{-R}^R x^k f(x) \, dx \Big) z^k . $$
This power series converges for every $z$, so $F$ is entire. The bound follows from $|e^{-2\pi i x (\xi + i\eta)}| = e^{2\pi x \eta}$.

For part 2, $F$ is $0$ on a set with a limit point, so $F = 0$ (@thm:cif-identity). Then $\hat f = 0$, and $f = 0$ almost everywhere (@cor:ftr-injective).
:::

A function in $L^2(\mathbb{R})$ with compact support lies in $L^1(\mathbb{R})$ by the Cauchy-Schwarz inequality, so the proposition applies to it. The first part holds more generally. If $e^{c|x|} f$ is integrable for every $c > 0$, then the integral over $\mathbb{R}$ in place of $[-R, R]$ is an entire function, by the same proof with the bound $e^{2\pi |z| |x|} |f(x)|$. We use this in Section 11.4.

## A short tone

A tone of frequency $\nu$ that lasts for the time $T$ is the function $f(t) = e^{2\pi i \nu t}$ on $[-\frac T2, \frac T2]$ and $0$ elsewhere. The transform of the box (@ex:ftr-four) and the modulation rule give
$$ \hat f(\xi) = \frac{\sin \pi T (\xi - \nu)}{\pi (\xi - \nu)} . $$ {#eq:uncp-tone}
Its main peak is at $\nu$, between the zeros $\nu - \frac1T$ and $\nu + \frac1T$. A pure tone has one frequency, but a tone that ends has a band of frequencies of width about $\frac2T$.

::: example ex:uncp-tone (A tone of 440 hertz)
Let $\nu = 440$ Hz. If the tone lasts one second, the peak reaches from $439$ to $441$ Hz. If it lasts a hundredth of a second, the peak reaches from $340$ to $540$ Hz. This contains the frequencies of several notes of a piano on each side, and you hear a click more than a note.
:::

Sections 11.2 and 11.3 measure width by the variance, and Section 11.4 by the rate of decay. Section 11.5 returns to compact support and proves a converse of part 1. Section 11.6 treats finite cyclic groups, and Section 11.7 treats time and frequency together.

::: check chk:uncp-examples
1. Let $f$ be the indicator of $[0, 1]$. How many zeros can $\hat f$ have in a bounded interval?
2. A radar pulse lasts $1$ microsecond. How wide is the main peak of its transform?
3. Is there an $f \ne 0$ in $L^1(\mathbb{R})$ with compact support for which $\hat f(\xi) = 0$ for all $\xi > 100$?
:::
