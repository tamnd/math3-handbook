---
title: Summary
---

- At the rate $F$ the tones $\nu$ and $|\nu - jF|$ have the same cosine samples. Exactly one such frequency is in $[0, \frac F2]$, and a sine may change its sign (@prop:smpl-folding, @alg:smpl-fold).
- The spectrum of the samples is $F$ times the sum of the copies of $\hat f$ moved by the multiples of $F$ (@thm:smpl-spectrum).
- The functions $\sqrt F \operatorname{sinc}(Ft - n)$ are a complete orthonormal system of $\mathcal{B}_F$ (@thm:smpl-orthonormal). So the ideal filter before the sampling gives the best approximation, and folding adds its own energy to the error (@prop:smpl-prefilter).
- At $\lambda > 1$ times the Nyquist rate there are fast kernels, and small errors in the samples stay small (@prop:smpl-fast-kernel). Finitely many lost samples are the solution of a linear system (@thm:smpl-missing).
- A hold has the factor $\operatorname{sinc}(\frac \xi F)$, which is $-3.92$ dB at $\frac F2$. Lines have its square and an error of at most $\frac{M}{8F^2}$ (@prop:smpl-hold).
- With $B$ bits a full sine has a ratio of signal to noise of $6.02\, B + 1.76$ dB, if the error is uniform (@prop:smpl-quantization-snr). Subtracted dither makes it uniform and independent of the input (@thm:smpl-dither).
- A sigma-delta converter sends bits and keeps a state in $[-1, 1]$ (@lem:smpl-sigma-delta-state). The filtered bits have an error of at most $\frac C\lambda$ (@thm:smpl-sigma-delta).
- A signal in the bands $\pm[a, b]$ needs the rate $2(b - a)$ if $\frac{a}{b - a}$ is an integer (@prop:smpl-bandpass). Uneven samples with gaps of at most $\delta < \frac1W$ determine $f$ by an iteration with the factor $\delta W$ (@thm:smpl-irregular).
- Downsampling adds $M$ stretched copies of the spectrum, and upsampling squeezes the spectrum (@prop:smpl-resampling).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{B}_F$ | the space of the functions in L^2(R) that are band-limited to [-F/2, F/2] | @sec:smpl-space |
| $P_F$ | the ideal filter, which keeps the frequencies in [-F/2, F/2] and removes the others | @sec:smpl-space |
| $Hx$ | the zero-order hold of a signal x, which keeps each sample until the next one | @sec:smpl-hold |
| $Lx$ | the function that joins the samples of a signal x by lines | @sec:smpl-hold |
| $Q(x)$ | the uniform quantizer, the nearest multiple of the step Δ to x | @sec:smpl-quantization |
| $\downarrow_M x$ | downsampling, which keeps the values of a signal x at the multiples of M | @sec:smpl-rate |
| $\uparrow_M x$ | upsampling, which puts M - 1 zeros after each value of a signal x | @sec:smpl-rate |
