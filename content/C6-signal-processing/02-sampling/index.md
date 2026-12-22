---
title: The sampling theorem
---

A recorder writes down 8000 numbers per second. You play a tone of 7000 Hz to it, and when it plays the numbers back, you hear 1000 Hz. As the played tone rises, the heard tone goes up and down in a zigzag, as @fig:smpl-folding shows. How can a list of numbers hold a sound at all?

::: figure fig:smpl-folding {fig=c6-smpl-folding width=0.95}
The heard frequency against the played frequency at $8000$ samples per second. A tone of $7$ kHz is heard as $1$ kHz.
:::

N8 proved that a function without high frequencies can be found again from its samples. This chapter asks what remains of that theorem in practice. Real signals have high frequencies. Real samples are rounded, some are lost, and some come at uneven times.

Each of these faults has a mathematical answer. A filter before the sampling is the best choice in the sense of least squares. A higher rate makes the samples depend on each other, so that a lost one can be found again. Noise added before the rounding makes the error independent of the signal. And with a memory, one bit per sample is enough.

The programs are in `examples/C6/sampling/`, and the programs for the figures are in `figs/C6/`.

## Goals

After this chapter you can:

- compute the frequency, the sign and the direction that a sampled tone seems to have;
- describe the spectrum of the samples as a sum of copies;
- explain with an orthogonal projection why the filter comes before the sampling;
- choose a fast kernel at a higher rate, and compute lost samples from a linear system;
- find the loss of a hold in decibels, and the number of bits for a given ratio of signal to noise;
- use dither to make the rounding error independent of the signal;
- run a one-bit converter and bound its error;
- sample a band at a low rate, use uneven samples, and change a rate by a fraction.

## Prerequisites

From N8 you need the Fourier transform on the line and on $L^2(\mathbb{R})$ (@prop:ftr-rules, @def:plch-transform-l2, @thm:plch-plancherel), and Section 7.6 on band-limited functions (@def:psum-band-limited, @thm:psum-sampling, @cor:psum-aliasing). Section 2.8 uses Wirtinger's inequality (@prop:fwrk-wirtinger-interval). From N7 you need complete orthonormal systems (@def:hilb-complete-system). Section 2.6 uses the variance and independent random variables (@def:variance, @def:independent-random-variables). From Chapter 1 you need signals, their transforms and convolutions (@def:ltis-signal, @def:ltis-frequency-response, @def:ltis-convolution).
