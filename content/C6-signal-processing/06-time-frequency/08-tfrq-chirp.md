---
title: The frequency at an instant
---

The rising whistle has the frequency $500 + 1000 t$ at the time $t$. The spectrogram shows this as a ridge. Can we give the words "the frequency at the time $t$" a meaning without a window?

## The analytic signal

For a complex signal $A(t) e^{i\theta(t)}$ with $A > 0$ the speed of the phase, $\frac{\theta'(t)}{2\pi}$, is a natural candidate. A real signal $f$ has no unique form $A \cos \theta$. But the transform of a real signal satisfies $\hat f(-\xi) = \overline{\hat f(\xi)}$, so the positive frequencies determine it. We keep only these.

::: definition def:tfrq-analytic-signal (Analytic signal) {lean="none: Mathlib has no Hilbert transform on L^2 of the line, so the analytic signal has no definition there"}
The **analytic signal** of a real $f \in L^2(\mathbb{R})$ is $f_+ = f + i H f$, where $H$ is the Hilbert transform (@def:plch-hilbert).
:::

The transform of $H f$ is $-i \operatorname{sgn}(\xi) \hat f(\xi)$, so the transform of $f_+$ is $(1 + \operatorname{sgn} \xi) \hat f(\xi)$. It is $2 \hat f(\xi)$ for $\xi > 0$ and $0$ for $\xi < 0$. Since $H f$ is real, $f = \operatorname{Re} f_+$, and $\lVert f_+ \rVert^2 = 2 \lVert f \rVert^2$. In the same sense the analytic signal of the tone $\cos 2\pi\nu t$, $\nu > 0$, is $e^{2\pi i \nu t}$, and that of $\sin 2\pi\nu t$ is $-i e^{2\pi i \nu t}$.

If $f_+$ is differentiable at $t$ and $f_+(t) \ne 0$, we write $f_+ = A e^{i\theta}$ near $t$, with $A > 0$. The **instantaneous frequency** of $f$ at $t$ is
$$ \nu_f(t) = \frac{\theta'(t)}{2\pi} = \frac{1}{2\pi} \operatorname{Im} \frac{f_+'(t)}{f_+(t)} . $$ {#eq:tfrq-instantaneous}

For one tone with a slow envelope this is the frequency of the tone (@exr:tfrq-envelope). For two tones it can mislead.

::: example ex:tfrq-two-tones (Two tones together)
Let $f(t) = \cos(2\pi \cdot 440 \, t) + r \cos(2\pi \cdot 450 \, t)$ with $0 < r < 1$. Then $f_+ = e^{2\pi i \cdot 440 t} (1 + r e^{i\alpha})$ with $\alpha = 20\pi t$, and
$$ \nu_f(t) = 440 + 10 \, \frac{r^2 + r \cos\alpha}{1 + r^2 + 2r \cos\alpha} . $$
For $r = \frac12$ this runs between $440 + \frac{10}{3} = 443.3$ Hz, where the tones support each other, and $440 - 10 = 430$ Hz, where they oppose each other. So the instantaneous frequency leaves the interval from $440$ to $450$ Hz, although $f$ contains no other frequencies.
:::

The instantaneous frequency describes a signal with one frequency at a time.

## The chirp

A **chirp** is a signal whose frequency changes steadily. The model is $f(t) = e^{\pi i c t^2}$ with $c \in \mathbb{R}$, $c \neq 0$. Its phase is $\theta(t) = \pi c t^2$, so its frequency at $t$ is $\frac{\theta'(t)}{2\pi} = ct$. The number $c$ is the rate in hertz per second. This $f$ is not in $L^2(\mathbb{R})$, but the integral @eq:tfrq-stft converges for each integrable window.

::: proposition prop:tfrq-chirp (The ridge of a chirp)
Let $f(t) = e^{\pi i c t^2}$.

1. For $g \in L^1(\mathbb{R})$ the value $|V_g f(x, \xi)|$ depends only on $\xi - cx$.
2. For the Gaussian window $g_\sigma$ and fixed $x$, the function $\xi \mapsto |V_{g_\sigma} f(x, \xi)|^2$ is the normal density with the mean $cx$ and the variance
$$ \frac{1}{16\pi^2\sigma^2} + c^2 \sigma^2 . $$ {#eq:tfrq-ridge}
:::

::: lean prop:tfrq-chirp
:::

So for a Gaussian window the largest value at each time lies on the line $\xi = cx$ of the frequency of the chirp. Here is the reason for part 1. With $t = x + s$ the exponent becomes $\pi c t^2 - 2\pi t \xi = (\pi c x^2 - 2\pi x \xi) + \pi c s^2 - 2\pi s (\xi - cx)$, so
$$ |V_g f(x, \xi)| = \Big| \int_{\mathbb{R}} e^{\pi i c s^2} \, \overline{g(s)} \, e^{-2\pi i s (\xi - cx)} \, ds \Big| . $$ {#eq:tfrq-chirp-stft}
@exr:tfrq-chirp asks for part 2, with the transform of a complex Gaussian.

The variance has two terms. The first is the square of the spread of the window in frequency, and it shrinks when the window grows. The second is the square of the distance $|c| \sigma$ that the chirp travels during the spread $\sigma$ of the window. Their product is $\frac{c^2}{16\pi^2}$, so the sum is smallest when the terms are equal:
$$ \sigma^2 = \frac{1}{4\pi |c|} , \qquad \text{and then the variance is } \frac{|c|}{2\pi} . $$ {#eq:tfrq-best-window}

::: example ex:tfrq-chirp (The best window for the whistle)
The whistle of the opening has $c = 1000$ hertz per second. The best Gaussian window has $\sigma = \frac{1}{\sqrt{4000\pi}} = 8.92$ ms, and the ridge has the standard deviation $\sqrt{\frac{1000}{2\pi}} = 12.6$ Hz. A window of $\sigma = 2.82$ ms or of $28.2$ ms, a factor $\sqrt{10}$ away, gives $28.4$ Hz.
:::

## The Wigner distribution

The spectrogram depends on the window. The signal itself can serve as its window.

::: definition def:tfrq-wigner (Wigner distribution)
The **Wigner distribution** of $f \in L^2(\mathbb{R})$ is
$$ W_f(x, \xi) = \int_{\mathbb{R}} f\big( x + \tfrac s2 \big) \, \overline{f\big( x - \tfrac s2 \big)} \, e^{-2\pi i s \xi} \, ds . $$ {#eq:tfrq-wigner}
:::

::: lean def:tfrq-wigner
:::

By the Cauchy-Schwarz inequality the integral converges, and $|W_f(x, \xi)| \le 2 \lVert f \rVert^2$. The substitution $s \to -s$ gives the conjugate, so $W_f$ is real. For the chirp, formally, the product under the integral is $e^{2\pi i c x s}$, and $W_f$ is the delta on the line $\xi = cx$. This is perfectly sharp, with no window at all.

::: proposition prop:tfrq-wigner (Marginals and cross terms) {lean="none: the marginals of the Wigner distribution need Fourier inversion for Schwartz functions inside a double integral, which Mathlib does not give as a short proof"}
1. For $f \in \mathcal{S}(\mathbb{R})$ and all $x, \xi \in \mathbb{R}$,
$$ \int_{\mathbb{R}} W_f(x, \eta) \, d\eta = |f(x)|^2 , \qquad \int_{\mathbb{R}} W_f(y, \xi) \, dy = |\hat f(\xi)|^2 . $$ {#eq:tfrq-marginals}
2. Let $h(t) = 2^{1/4} e^{-\pi t^2}$, $d > 0$ and $f(t) = h(t - d) + h(t + d)$. Then $W_h(x, \xi) = 2 e^{-2\pi (x^2 + \xi^2)}$ and
$$ W_f(x, \xi) = W_h(x - d, \xi) + W_h(x + d, \xi) + 2 \cos(4\pi d \xi) \, W_h(x, \xi) . $$ {#eq:tfrq-cross}
:::

::: proof
@exr:tfrq-marginals asks for part 1. In part 2, $h(x + \frac s2) h(x - \frac s2) = \sqrt2 \, e^{-2\pi x^2} e^{-\pi s^2/2}$, and the transform of $e^{-\pi s^2/2}$ is $\sqrt2 \, e^{-2\pi \xi^2}$. This gives $W_h$. The product in @eq:tfrq-wigner for $f$ has four terms. The two squares give $W_h(x \mp d, \xi)$. In the term $h(x + \frac s2 - d) \, h(x - \frac s2 + d)$ we put $s = r + 2d$, and it gives $e^{-4\pi i d \xi} \, W_h(x, \xi)$. The last term is the conjugate, and the two add up to $2 \cos(4\pi d \xi) W_h(x, \xi)$.
:::

The third term in @eq:tfrq-cross is a *cross term*. It stands at $x = 0$, in the middle between the pulses, where the signal is almost $0$. If $d$ is not small, it is twice as high as the pulses: near the origin $W_f \approx 4$, and at the pulses $W_f \approx 2$ (@fig:tfrq-wigner). It is negative at $\xi = \frac{1}{4d}$. Its integral over $\xi$ at $x = 0$ is $2\sqrt2 \, e^{-2\pi d^2}$, which is tiny, as the first marginal requires. A sum of many parts has a cross term between each pair, and this makes the picture hard to read.

::: figure fig:tfrq-wigner {fig=c6-tfrq-wigner width=0.8}
The Wigner distribution of two pulses at $x = \pm \frac32$. Dark regions are positive, and hatched regions with dashed borders are negative. Between the pulses stands the cross term, with waves of the period $\frac{1}{2d} = \frac13$ in $\xi$.
:::

A probability density on the plane is never negative. When is $W_f$ one? Hudson's theorem says that for $f \neq 0$ in $L^2(\mathbb{R})$, $W_f \ge 0$ everywhere exactly when $f(t) = e^{-\alpha t^2 + \beta t + \gamma}$ with $\operatorname{Re} \alpha > 0$ [@hudson1974]. These are the moved Gaussians and their products with chirps. All other signals have negative values somewhere.

The spectrogram never has negative values, and it is a blurred Wigner distribution:
$$ |V_g f(x, \xi)|^2 = \iint W_f(y, \eta) \, W_g(y - x, \eta - \xi) \, dy \, d\eta $$ {#eq:tfrq-smoothing}
[@grochenig2001, Chapter 4]. For the Gaussian window $W_g$ is a bump with the area of Heisenberg's box. The blur removes the waves of the cross terms, and it also blurs the ridges.

::: check chk:tfrq-chirp
1. Find the analytic signal of $f(t) = \cos(2\pi \cdot 5t) \cos(2\pi \cdot 100 t)$, and its instantaneous frequency where it is defined.
2. For which Gaussian window is the ridge of a chirp with $c = 100$ hertz per second narrowest?
3. Show that $W_u(x, \xi) = W_f(x - x_0, \xi - \xi_0)$ for $u(t) = e^{2\pi i \xi_0 t} f(t - x_0)$.
:::
