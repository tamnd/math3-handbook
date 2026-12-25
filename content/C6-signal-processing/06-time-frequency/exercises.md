---
title: Exercises
---

::: exercise exr:tfrq-count {level=1}
A record of one second has $8000$ samples. How many pieces of length $N = 256$ with the hop $H = 64$ lie completely inside it? How far apart are the frequencies of a piece in hertz?
:::

::: exercise exr:tfrq-tone-window {level=1}
Two tones have the frequencies $440$ and $450$ Hz. Which Gaussian windows show two ridges? Find the box of the window at the limit.
:::

::: exercise exr:tfrq-mercedes {level=1}
Show that the three vectors @eq:tfrq-mercedes are a tight frame of $\mathbb{R}^2$ with $A = \frac32$. Write $f = (2, 1)$ as a combination of them by @eq:tfrq-tight.
:::

::: exercise exr:tfrq-overlap-add {level=2}
Prove @prop:tfrq-overlap-add. Where does the hypothesis $H \le N$ enter?
:::

::: exercise exr:tfrq-hann-third {level=2}
Let $3 \mid N$, and let $w$ be the Hann window with the hop $H = \frac N3$. Show that the sum of the moved windows is $\frac32$ and the sum of their squares is $\frac98$. What fails for $H = \frac N2$?
:::

::: exercise exr:tfrq-three-vectors {level=2}
Find the best frame bounds and the dual frame of $(1, 0)$, $(1, 1)$, $(1, -1)$ in $\mathbb{R}^2$.
:::

::: exercise exr:tfrq-triangle-window {level=2}
Let $g(t) = \max(0, 1 - |t|)$, $a = 1$ and $b = \frac12$. Find $G$, the best frame bounds, and the dual window of @thm:tfrq-painless.
:::

::: exercise exr:tfrq-density {level=2}
Let $g$ be as in @thm:tfrq-painless, and let its Gabor system be a frame with the bounds $A$, $B$. Show that $abA \le \lVert g \rVert^2 \le abB$. What follows for $ab$ if the system is an orthonormal basis?
:::

::: exercise exr:tfrq-envelope {level=2}
Let $u \in L^2(\mathbb{R})$ be real, let $\hat u(\xi) = 0$ for $|\xi| \ge \nu$, and let $f(t) = u(t) \cos 2\pi\nu t$. Show that $f_+(t) = u(t) \, e^{2\pi i \nu t}$, and find the instantaneous frequency.
:::

::: exercise exr:tfrq-sine-window {level=2}
Show that the sine window $w[n] = \sin \frac{\pi (n + 1/2)}{2N}$ satisfies @eq:tfrq-pb. Then let $\beta[0], \dots, \beta[N - 1]$ be real numbers with $\beta[n] + \beta[N - 1 - n] = \frac\pi2$ for all $n$. Find a window with @eq:tfrq-pb from them.
:::

::: exercise exr:tfrq-frame-algorithm {level=3}
Prove @prop:tfrq-frame-algorithm. For which frames does one step give the exact solution?
:::

::: exercise exr:tfrq-chirp {level=3}
Prove part 2 of @prop:tfrq-chirp with @exr:tdis-chirp. Then find the standard deviation in $x$ of the ridge at a fixed $\xi$, and the window for which this is smallest.
:::

::: exercise exr:tfrq-marginals {level=3}
Prove part 1 of @prop:tfrq-wigner. Deduce that $\iint W_f \, dx \, d\xi = \lVert f \rVert^2$.
:::

::: exercise exr:tfrq-unit-tight {level=3}
Let $\varphi_1, \dots, \varphi_n$ be a tight frame of $\mathbb{C}^d$ with $\lVert \varphi_j \rVert = 1$ for all $j$. Show that $A = \frac nd$, and that $\sum_{i, j} |\langle \varphi_i, \varphi_j \rangle|^2 = \frac{n^2}{d}$. Show that for all unit vectors, tight frame or not, the left side is at least $\frac{n^2}{d}$.
:::

::: exercise exr:tfrq-painless-report {level=4 source=daubechiesgrossmannmeyer1986}
Read the paper and write a report of one page. Prove one of its constructions: let $a < \frac1b \le 2a$, let $\lambda = \frac1b - a$, and let $\nu$ be a smooth function with $\nu(x) = 0$ for $x \le 0$ and $\nu(x) = 1$ for $x \ge 1$. Find from $\nu$ a smooth window with support in $[0, \frac1b]$, equal to $1$ on $[\lambda, a]$, whose Gabor system is a tight frame. What happens when $ab$ tends to $1$?
:::

::: exercise exr:tfrq-hudson {level=4 source=hudson1974}
Prove Hudson's theorem in one direction: let $f \in L^2(\mathbb{R})$, $f \ne 0$, with $W_f \ge 0$ everywhere. Show that $f(t) = e^{-\alpha t^2 + \beta t + \gamma}$ with $\operatorname{Re} \alpha > 0$.

1. Use @eq:tfrq-smoothing to show that $V_g f$ has no zeros for the window $g(t) = e^{-\pi t^2}$.
2. Show that $F(z) = \int_{\mathbb{R}} f(t) \, e^{-\pi t^2 + 2\pi t z} \, dt$ is an entire function without zeros and of order at most $2$.
3. Conclude with @thm:ent-hadamard.
:::

::: exercise exr:tfrq-compute {level=2 compute=true}
Run @alg:tfrq-griffin-lim for the moduli of $x[n] = \cos \frac{\pi n^2}{64}$ (period $64$, Hann window, $N = 16$, $H = 4$) from ten random first records, with $200$ steps each. Print the relative errors $d(x_{200})/\lVert A \rVert$. How many runs find $\pm x$?
:::

::: exercise exr:tfrq-lean {level=2 lean=true}
State and prove in Lean 4 with Mathlib that the squares of the three inner products of $(x, y)$ with the vectors @eq:tfrq-mercedes add up to $\frac32 (x^2 + y^2)$. The lemma `Real.sq_sqrt` helps.
:::

::: lean exr:tfrq-lean
:::

## Talk about it

- Explain to a friend why a musical score is a picture of time and frequency, and why it does not break Heisenberg's bound.
- Discuss with your group: the spectrogram loses the phases, but it seldom loses the signal. Which numbers in it carry the information about the phases?
- Teach the idea of the proof of @thm:tfrq-balian-low in five sentences.
- Project: record a bird or a siren, find its instantaneous frequency from the ridge, and choose the window by @eq:tfrq-best-window.
