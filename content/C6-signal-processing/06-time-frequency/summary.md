---
title: Summary
---

- The short-time transform with a window of norm $1$ keeps the energy, and a second window can take us back (@thm:tfrq-orthogonality). One value sees the signal through a box of area at least $\frac1\pi$ (@prop:tfrq-box). A long window separates tones, and a short one separates clicks.
- A record comes back from its pieces if the products of the two windows have a constant sum (@prop:tfrq-overlap-add). The Hann window at the hop $\frac N4$ gives $2$, and its square $\frac32$.
- The Griffin-Lim algorithm finds a record for given moduli. Its error never grows, but it can stop at a wrong record (@prop:tfrq-griffin-lim).
- A frame holds the energy of each vector between $A$ and $B$. The dual frame rebuilds the vector, with the coefficients of least energy (@thm:tfrq-dual-frame). A simple iteration computes them with the factor $\frac{B - A}{B + A}$ in each step (@prop:tfrq-frame-algorithm).
- For a window with support in an interval of length $\frac1b$ the frame operator of the Gabor system is the multiplication by $\frac1b G$ (@thm:tfrq-painless). Smooth tight frames exist for every $ab < 1$ (@prop:tfrq-smooth-tight).
- At $ab = 1$ the window of an orthonormal basis has an infinite spread in time or in frequency (@thm:tfrq-balian-low).
- Windowed cosines with overlap form an orthonormal basis, for a smooth window too (@thm:tfrq-mdct).
- The analytic signal keeps the positive frequencies and gives the instantaneous frequency. The ridge of a chirp is narrowest for $\sigma^2 = \frac{1}{4\pi|c|}$ (@prop:tfrq-chirp).
- The Wigner distribution needs no window and has the right marginals, but it has cross terms (@prop:tfrq-wigner).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V_g f$ | the short-time Fourier transform with the window $g$ | @sec:tfrq-stft |
| $g_{x, \xi}$ | the window $g$ moved to the time $x$ and the frequency $\xi$ | @sec:tfrq-stft |
| $\Delta(g)$ | the spread of a function in $L^2$ | @sec:tfrq-stft |
| $g_\sigma$ | the Gaussian window with the spread $\sigma$ | @sec:tfrq-stft |
| $X_m[k]$ | the short-time transform of a record | @sec:tfrq-discrete |
| $\Phi$ | the analysis map, from a vector to its coefficients | @sec:tfrq-frames |
| $\Phi^+$ | the pseudoinverse of the analysis map | @sec:tfrq-discrete |
| $\tilde\varphi_n$ | the vectors of the dual frame | @sec:tfrq-frames |
| $f_+$ | the analytic signal of a real function $f$ | @sec:tfrq-chirp |
| $\nu_f(t)$ | the instantaneous frequency of $f$ at $t$ | @sec:tfrq-chirp |
| $W_f(x, \xi)$ | the Wigner distribution of $f$ | @sec:tfrq-chirp |
