---
title: Inversion and Parseval's formula
---

## The inversion theorem

By @eq:melh-fourier we can use what we know about the Fourier transform. The only work is to follow the factor $2\pi$ and the power $x^{-c}$.

::: theorem thm:melh-inversion (Mellin inversion theorem) {lean="none: Mathlib has the theorem as mellinInv_mellin_eq; the tie comes with the Lean file of the volume"}
Let $c$ be real. Let $f$ be continuous on $(0, \infty)$ with $\int_0^\infty |f(x)| \, x^{c-1} \, dx < \infty$, and let $\int_{-\infty}^\infty |f^*(c + it)| \, dt < \infty$. Then for every $x > 0$
$$ f(x) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} f^*(s) \, x^{-s} \, ds . $$ {#eq:melh-inversion}
:::

::: proof
The function $h_c(u) = f(e^{-u}) e^{-cu}$ is continuous. With $x = e^{-u}$ we have $\int |h_c(u)| \, du = \int_0^\infty |f(x)| x^{c-1} \, dx < \infty$. By @eq:melh-fourier, $\hat h_c(\xi) = f^*(c + 2\pi i\xi)$, and this is integrable in $\xi$. So @thm:ftr-inversion, part 2, holds at every $u$:
$$ f(e^{-u}) \, e^{-cu} = \int_{-\infty}^\infty f^*(c + 2\pi i\xi) \, e^{2\pi i u\xi} \, d\xi = \frac{1}{2\pi} \int_{-\infty}^\infty f^*(c + it) \, e^{iut} \, dt . $$
We multiply by $e^{cu} = x^{-c}$ and use $e^{iut} = x^{-it}$. With $s = c + it$, $ds = i \, dt$ this is @eq:melh-inversion.
:::

The name **Mellin inversion theorem** is used for this statement and for its versions with weaker conditions. If $f^*$ is not integrable on the line, one can take the limit of the integrals over $|t| \le T$ at points near which $f$ has bounded variation, as in @thm:lopc-bromwich. One consequence of the theorem is that two continuous functions with the same transform on one line $\operatorname{Re} s = c$ are equal. Their difference has the transform 0, which is integrable.

::: example ex:melh-gamma-inversion (The exponential function as an integral over a line)
Let $f(x) = e^{-x}$ and $c > 0$. By @cor:eums-vertical, $\Gamma(c + it)$ decays like $|t|^{c - 1/2} e^{-\pi|t|/2}$, so it is integrable, and
$$ e^{-x} = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Gamma(s) \, x^{-s} \, ds \qquad (x > 0, \; c > 0) . $$ {#eq:melh-exp-line}
The integrand is much smaller than one may expect. For $x = 1$ and $c = 1$ the part with $|t| \le 10$ gives $e^{-1}$ with an error of less than $10^{-6}$.
:::

## Parseval's formula

The Fourier transform is defined on $L^2(\mathbb{R})$ as a limit. This gives a Mellin transform for functions whose integral @eq:melh-transform need not converge at any point.

::: theorem thm:melh-parseval (Parseval's formula) {lean="none: Mathlib has Plancherel's theorem for the Fourier transform but not for mellin"}
Let $c$ be real, and let $f$ be measurable on $(0, \infty)$ with $\int_0^\infty |f(x)|^2 x^{2c-1} \, dx < \infty$. Then the functions
$$ t \mapsto \int_{1/N}^{N} f(x) \, x^{c + it - 1} \, dx \qquad (N = 1, 2, 3, \dots) $$ {#eq:melh-truncated}
converge in $L^2(\mathbb{R})$ to a function, which we call $f^*(c + it)$, and
$$ \int_0^\infty |f(x)|^2 \, x^{2c-1} \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty |f^*(c + it)|^2 \, dt . $$ {#eq:melh-parseval}
If $f(x) x^{c-1}$ is also integrable on $(0, \infty)$, then this $f^*(c + it)$ is almost everywhere the value of the integral @eq:melh-transform.
:::

::: proof
Let $h(u) = f(e^{-u}) e^{-cu}$. With $x = e^{-u}$ we have $\int |h(u)|^2 \, du = \int_0^\infty |f(x)|^2 x^{2c-1} \, dx$. So $h \in L^2(\mathbb{R})$. Let $h_N$ be $h$ on $[-\ln N, \ln N]$ and 0 elsewhere. It is in $L^1 \cap L^2$, and $h_N \to h$ in $L^2(\mathbb{R})$ by @thm:mct-dominated. As in @eq:melh-fourier the function @eq:melh-truncated is $\hat h_N(\frac{t}{2\pi})$. By @thm:plch-plancherel, $\hat h_N$ converges in $L^2(\mathbb{R})$ to the Plancherel transform $\mathcal{F}h$, and $\int |\mathcal{F}h(\xi)|^2 \, d\xi = \int |h(u)|^2 \, du$. With $\xi = \frac{t}{2\pi}$ this is @eq:melh-parseval.

If $h$ is integrable too, then $\mathcal{F}h = \hat h$ almost everywhere, by the second part of the same theorem.
:::

As for every unitary operator, there is a version with two functions. If $f$ and $g$ satisfy the condition with the same $c$, then
$$ \int_0^\infty \overline{f(x)} \, g(x) \, x^{2c-1} \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty \overline{f^*(c + it)} \, g^*(c + it) \, dt . $$ {#eq:melh-parseval-two}

::: example ex:melh-parseval (A check of the constants)
Let $f(x) = e^{-x}$ and $c = \frac12$. The left side of @eq:melh-parseval is $\int_0^\infty e^{-2x} \, dx = \frac12$. On the right, @thm:gz-reflection gives $|\Gamma(\frac12 + it)|^2 = \Gamma(\frac12 + it) \Gamma(\frac12 - it) = \frac{\pi}{\cosh \pi t}$. Since $\int_{-\infty}^\infty \frac{dt}{\cosh \pi t} = 1$, the right side is $\frac{1}{2\pi} \cdot \pi = \frac12$.
:::

::: check chk:melh-inversion
1. Which function belongs to $\frac{\pi}{\sin \pi s}$ on the line $\operatorname{Re} s = \frac12$, and which on the line $\operatorname{Re} s = -\frac12$?
2. For which $c$ does $f(x) = \frac{1}{1 + x}$ satisfy the condition of @thm:melh-parseval? For which $c$ does it satisfy the first condition of @thm:melh-inversion?
3. The function $f = 1$ on $(0, 1]$ and $f = 0$ on $(1, \infty)$ has $f^*(s) = \frac1s$ for $\operatorname{Re} s > 0$. Which condition of @thm:melh-inversion fails, and which formula of @thm:melh-parseval do you get for $c = 1$?
:::
