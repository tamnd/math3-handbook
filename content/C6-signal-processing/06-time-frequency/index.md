---
title: "Time-frequency analysis and the uncertainty principle"
---

A whistle starts at $500$ Hz and rises to $1500$ Hz in one second. Played backwards it falls from $1500$ Hz to $500$ Hz. Nobody confuses the two sounds, but their Fourier transforms have the same modulus at every frequency (@fig:tfrq-whistles). How can we write down a sound so that we see which note comes when?

::: figure fig:tfrq-whistles {fig=c6-tfrq-whistles width=0.95}
A rising whistle (top) and the same whistle backwards (bottom). Left: the first $20$ milliseconds of the two sounds. Middle: the moduli of the two transforms are equal. Right: the strongest frequency of each short piece shows the direction.
:::

A musical score answers with a page that has time on one axis and frequency on the other. This chapter builds such pages for signals. A sliding window cuts the signal into pieces, and each piece has its own transform. The pieces hold the whole signal, and we can rebuild it from them. Heisenberg's inequality sets the price: a page that is sharp in time is blurred in frequency.

The pieces overlap, so they hold more numbers than the signal. We study such systems of vectors, the frames, and ask if a system without surplus can do the same work. The theorem of Balian and Low says no for exponentials. For cosines the answer is yes, and sound coders use this.

## Goals

After this chapter you can:

- compute a spectrogram and choose the length of its window;
- rebuild a signal from its short-time transform, and find a signal for given moduli;
- find the bounds and the dual of a frame, and compute with them by iteration;
- decide when moved and modulated copies of a window form a frame;
- prove that no orthonormal basis of this kind is well located in time and in frequency;
- build an orthonormal basis of windowed cosines with overlap;
- read the frequency at an instant from the analytic signal and from the Wigner distribution.

## Prerequisites

From N8 you need the short-time Fourier transform (@def:uncp-stft), the spreads $\Delta(f)$ and $\Delta(\hat f)$ (@def:uncp-spread), and Heisenberg's inequality (@thm:uncp-heisenberg). You also need Plancherel's theorem (@thm:plch-plancherel) and the Hilbert transform (@def:plch-hilbert). From N7 you need complete orthonormal systems (@thm:hilb-parseval), the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) and adjoints (@def:sptr-hilbert-adjoint). From N6 you need Fubini's theorem (@thm:fub-fubini). Signals and records are as in Chapter 1 (@def:ltis-signal). Chapter 3 gives the discrete transform, its fast computation and the Hann window (@def:fftp-window).

As in N8, $\hat f(\xi) = \int f(t) e^{-2\pi i t \xi} \, dt$, $\langle f, g \rangle = \int \overline{f} g$, and $\lVert \cdot \rVert$ is the norm of $L^2$ or $\ell^2$. For $f \in L^2(\mathbb{R})$, $\hat f$ is its Fourier-Plancherel transform. The variable $t$ is a time in seconds and $\xi$ a frequency in hertz.
