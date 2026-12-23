---
title: Time and frequency
---

The transform of a melody contains all its notes, but it does not show when each was played. To see this, we look at the signal through a window that slides along the time axis.

::: definition def:uncp-stft (Short-time Fourier transform)
Let $f, g \in L^2(\mathbb{R})$. The **short-time Fourier transform** of $f$ with the window $g$ is the function on $\mathbb{R}^2$
$$ V_g f(x, \xi) = \int_{\mathbb{R}} f(t) \, \overline{g(t - x)} \, e^{-2\pi i t \xi} \, dt . $$ {#eq:uncp-stft}
:::

::: lean def:uncp-stft
:::

The integrand is a product of two functions in $L^2(\mathbb{R})$, so the integral converges. With $g_{x, \xi}(t) = e^{2\pi i \xi t} g(t - x)$ we have $V_g f(x, \xi) = \langle g_{x, \xi}, f \rangle$. The function $g_{x, \xi}$ is a *time-frequency atom*. If $g$ has the means $\mu(g) = \mu(\hat g) = 0$, then $g_{x, \xi}$ has the mean $x$ and its transform has the mean $\xi$, with the spreads of $g$. The function $|V_g f|^2$ is the *spectrogram* of $f$. In this section $g(t) = 2^{1/4} e^{-\pi t^2}$ unless we say otherwise. It has norm $1$, and by @prop:uncp-equality it has the best product of spreads.

::: proposition prop:uncp-stft-inversion (Energy and inversion) {lean="none: Mathlib has no short-time Fourier transform and no inversion for it"}
1. Let $f, g \in L^2(\mathbb{R})$. Then $\iint |V_g f(x, \xi)|^2 \, d\xi \, dx = \lVert f \rVert^2 \lVert g \rVert^2$.
2. Let $f, g \in \mathcal{S}(\mathbb{R})$ with $\lVert g \rVert = 1$. Then for every $t \in \mathbb{R}$
$$ f(t) = \int_{\mathbb{R}} \Big( \int_{\mathbb{R}} V_g f(x, \xi) \, g(t - x) \, e^{2\pi i t \xi} \, d\xi \Big) \, dx . $$ {#eq:uncp-stft-inversion}
:::

::: proof
For fixed $x$, $\xi \mapsto V_g f(x, \xi)$ is the transform of $k_x(t) = f(t) \overline{g(t - x)}$. By Tonelli's theorem (@thm:fub-tonelli), $\iint |f(t)|^2 |g(t - x)|^2 \, dx \, dt = \lVert f \rVert^2 \lVert g \rVert^2$. So $k_x \in L^1 \cap L^2$ for almost every $x$, and Plancherel's theorem in $t$ gives part 1. In part 2, $k_x \in \mathcal{S}(\mathbb{R})$. By @thm:ftr-inversion the inner integral is $g(t - x) \, k_x(t) = f(t) \, |g(t - x)|^2$, and its integral over $x$ is $f(t)$.
:::

::: example ex:uncp-chirp (The spectrogram of a chirp)
Let $c > 0$ and $f(t) = e^{i\pi c t^2}$. The phase $\pi c t^2$ has the derivative $2\pi c t$, so at the time $t$ the function oscillates with the frequency $ct$. It is not in $L^2(\mathbb{R})$, but the integral @eq:uncp-stft converges for the Gaussian window. With $s = t - x$,
$$ |V_g f(x, \xi)| = 2^{1/4} \Big| \int_{\mathbb{R}} e^{-\pi (1 - ic) s^2} e^{-2\pi i s (\xi - cx)} \, ds \Big| . $$
The transform of $e^{-\pi z s^2}$ is $z^{-1/2} e^{-\pi \xi^2 / z}$ for $\operatorname{Re} z > 0$ (@exr:tdis-chirp). For $z = 1 - ic$, $|z| = \sqrt{1 + c^2}$ and $\operatorname{Re} \frac1z = \frac{1}{1 + c^2}$, so
$$ |V_g f(x, \xi)|^2 = \sqrt{\frac{2}{1 + c^2}} \; \exp\!\Big( {-\frac{2\pi (\xi - cx)^2}{1 + c^2}} \Big) . $$ {#eq:uncp-chirp}
The spectrogram is largest on the line $\xi = cx$, the frequency at the time $x$ (@fig:uncp-spectrogram).
:::

::: figure fig:uncp-spectrogram {fig=n8-uncp-spectrogram width=0.95}
Left: the real part $\cos 2\pi t^2$ of the chirp with $c = 2$. Right: its spectrogram, with the line $\xi = 2x$. The bands show where $|V_g f|^2$ is at least $\frac34$, $\frac12$, $\frac14$ and $\frac1{16}$ of the largest value $0.6325$.
:::

::: algorithm alg:uncp-stft (Spectrogram with a Gaussian window)
1. input: $f$ on $\mathbb{R}$, a point $(x, \xi)$, a half-length $T$ of the window and a number $N$
2. set $h = \frac{2T}{N}$ and $s_j = -T + jh$ for $j = 0, \dots, N$; set $V = 0$
3. for each $j$ add $h \, f(x + s_j) \, 2^{1/4} e^{-\pi s_j^2} e^{-2\pi i (x + s_j) \xi}$ to $V$
4. return $|V|^2$
:::

```go file=examples/N8/uncertainty/uncertainty.go region=stft
h := 2 * t / float64(n)
var v complex128
for j := 0; j <= n; j++ {
    s := -t + float64(j)*h
    g := math.Pow(2, 0.25) * math.Exp(-math.Pi*s*s)
    v += complex(h*g, 0) * f(x+s) * cmplx.Exp(complex(0, -2*math.Pi*(x+s)*xi))
}
return real(v)*real(v) + imag(v)*imag(v)
```

For the chirp with $c = 2$, $T = 6$ and $N = 1200$ the program returns $0.6325$ at $(1, 2)$ and $0.1800$ at $(1, 3)$, as in @eq:uncp-chirp.

A longer window gives a sharper frequency and a less sharp time. By @thm:uncp-heisenberg the box of an atom, with the half-sides $\Delta(g)$ and $\Delta(\hat g)$, has an area of at least $\frac1\pi$. So no window resolves both.

## Gabor's lattice

In 1946 Gabor proposed to write a signal as a sum of atoms on a lattice, $g_{m, n}(t) = e^{2\pi i n t} g(t - m)$ with $m, n \in \mathbb{Z}$ and a Gaussian $g$ [@gabor1946]. There is one atom for each cell of area $1$ (@fig:uncp-gabor). It is natural to ask for an orthonormal basis of this form. For the box $g = \mathbf{1}_{[0, 1)}$ the atoms form such a basis: they are the Fourier bases of the intervals $[m, m + 1)$. But $\Delta(\hat g) = \infty$.

::: figure fig:uncp-gabor {fig=n8-uncp-gabor width=0.95}
Left: the real parts of the atoms $g_{0,0}$ and $g_{2,3}$ for the Gaussian window. Right: Gabor's lattice. Each box has its centre at $(m, n)$ and the half-sides $\Delta(g) = \Delta(\hat g) = 0.2821$, and the two atoms on the left are filled.
:::

The theorem of Balian and Low says that this is no accident. If the functions $e^{2\pi i n t} g(t - m)$, $m, n \in \mathbb{Z}$, form an orthonormal basis of $L^2(\mathbb{R})$, then $\lVert tg \rVert \, \lVert \xi \hat g \rVert = \infty$. So the window has an infinite spread in time or in frequency. We state it without proof. Balian [@balian1981] and Low [@low1985] found it independently. Their proofs had a gap, which was closed later, and [@benedetto1994] gives a proof. In particular the Gaussian atoms on this lattice are not an orthonormal basis.

::: check chk:uncp-gabor
1. Let $f(t) = e^{2\pi i \nu t}$. Find $|V_g f(x, \xi)|^2$ for the Gaussian window.
2. Let $u(t) = f(t - 5)$. How is $|V_g u|$ related to $|V_g f|$?
3. Which hypothesis of the Balian-Low theorem fails for the functions $e^{2\pi i nt/2} g(t - m)$ with the box $g = \mathbf{1}_{[0, 1)}$?
:::
