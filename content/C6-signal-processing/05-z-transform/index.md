---
title: The z-transform
---

You record a voice in a courtyard. A wall sends the sound back, so the microphone hears each word twice: once from you, and a quarter of a second later from the wall, at $0.6$ of the size. Can a program remove the echo from the record? It has no second microphone, and it does not know the voice. It knows only the delay and the factor $0.6$.

::: figure fig:ztrf-echo {fig=c6-ztrf-echo width=1}
An echo and its inverse filter. (a) A short sound $x$ (dashed) and the record $y[n] = x[n] + 0.6\, x[n-40]$ (solid). (b) The nonzero taps of the inverse filter, $(-0.6)^k$ at the times $40k$. (c) The first terms of the inverse applied to $y$. With the taps at $0$ and $40$ a second echo of the size $0.36$ remains (dashed). With all the taps the sound $x$ comes back (solid).
:::

It can, and the program has one line. The question behind it is when a filter can be undone, and whether the inverse is stable. The frequency response of Chapter 1 answers this only in part, because it looks at a filter on the unit circle. This chapter lets the variable $z$ leave the circle. The response becomes a function on a part of the complex plane, and for a recursion it is a quotient of two polynomials. Its zeros and poles then tell you almost everything: whether the recursion is stable, which frequencies it removes, how late it answers, and how far you may round its coefficients.

We use them in both directions. First we read the behavior of a given filter from its poles. Then we choose the poles and the zeros, and build filters with a behavior that we want.

The programs are in `examples/C6/ztransform/`.

## Goals

After this chapter you can:

- find the z-transform of a signal and its region of convergence, and get the signal back;
- write the impulse response of a recursion as a sum of powers of its poles;
- decide from the coefficients whether a recursion is stable, without computing a root;
- design a notch filter, an all-pass filter and a low-pass filter of Butterworth;
- factor a power spectrum, and find the filter that has a given gain and the earliest energy;
- choose a form of a recursion that survives the rounding of its coefficients.

## Prerequisites

You need Chapter 1: the convolution (@def:ltis-convolution), stability (@thm:ltis-stability) and the frequency response (@def:ltis-frequency-response). From N5 come the [[laurent-series|Laurent series]] on an [[annulus]] (@thm:laur-laurent), partial fractions (@cor:laur-partial-fractions), the residue theorem (@thm:res-residue-theorem), Rouché's theorem (@thm:argp-rouche) and the [[mobius-transformation|Möbius transformations]]. Chapter 11 of C1 studies the [[linear-difference-equation|linear difference equation]] (@thm:lmm-difference-equation). Section 5.8 uses the [[chebyshev-polynomial|Chebyshev polynomials]] (@def:bap-chebyshev-t) and the idea of a [[condition-number|condition number]].
