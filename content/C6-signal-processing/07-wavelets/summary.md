---
title: Summary
---

- One step of the Haar transform sends each pair to its sum and difference, divided by $\sqrt2$. It keeps the energy (@prop:wvlt-haar-step). A record with one jump has at most one nonzero difference at each scale.
- A multiresolution analysis is a growing family of spaces $V_j$ with a scaling function $\varphi$. Its filter satisfies $|m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = 1$ (@prop:wvlt-refinement).
- The filter $g[n] = (-1)^n \overline{h[1 - n]}$ gives a wavelet $\psi$, and all $\psi_{j, k}$ are an orthonormal basis of $L^2(\mathbb{R})$ (@thm:wvlt-mallat-meyer).
- Filters with downsampling compute all coefficients of $N$ samples in less than $4LN$ operations, and upsampling takes them back (@thm:wvlt-fast).
- A finite conjugate mirror filter with the sum $\sqrt2$ gives a scaling function with bounded support, if $m_0$ has no zero in $[-\frac\pi2, \frac\pi2]$ (@thm:wvlt-cohen). The cascade computes its values.
- $\psi$ has at least $p$ vanishing moments exactly when $m_0$ has a zero of order at least $p$ at $\pi$ (@prop:wvlt-strang-fix). Then the coefficients of a function of the Hölder order $\alpha \le p$ are at most $C \, 2^{-j(\alpha + 1/2)}$ (@thm:wvlt-decay). At a jump they fall like $2^{-j/2}$.
- For $p$ vanishing moments a real filter needs $2p$ taps, and $2p$ are enough (@thm:wvlt-daubechies).
- Symmetric real filters other than those with two taps need two filter pairs (@prop:wvlt-symmetric). Lifting builds the transforms from steps that are easy to undo, also with integers (@prop:wvlt-lifting).
- In the plane there are three kinds of details, for horizontal, vertical and slanted edges (@prop:wvlt-two-dimensions).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_{j, k}$ | the function $f$ at the scale $j$, moved by $k$ | @sec:wvlt-mra |
| $\varphi$ | the scaling function | @sec:wvlt-mra |
| $\psi$ | the wavelet | @sec:wvlt-basis |
| $V_j$ | the space of the scale $j$ | @sec:wvlt-mra |
| $W_j$ | the details between $V_j$ and $V_{j+1}$ | @sec:wvlt-basis |
| $P_j$ | the orthogonal projection on $V_j$ | @sec:wvlt-mra |
| $h$ | the low-pass filter of the scaling function | @sec:wvlt-mra |
| $g$ | the high-pass filter of the wavelet | @sec:wvlt-basis |
| $m_0$, $m_1$ | the transforms of $h$ and $g$, divided by the root of 2 | @sec:wvlt-basis |
| $a_j[k]$ | the averages at the scale $j$ | @sec:wvlt-fast |
| $d_j[k]$ | the details at the scale $j$ | @sec:wvlt-fast |
| $\Phi$ | the infinite product, the transform of the scaling function | @sec:wvlt-cascade |
| $B_p$ | the smallest polynomial for $p$ vanishing moments | @sec:wvlt-daubechies |
| $\tilde h$ | the low-pass filter of the analysis in a pair of biorthogonal filters | @sec:wvlt-lifting |
| $\tilde\psi$ | the wavelet of the analysis in a biorthogonal pair | @sec:wvlt-lifting |
