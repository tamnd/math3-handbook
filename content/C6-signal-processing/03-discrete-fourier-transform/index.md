---
title: The discrete Fourier transform and the FFT
---

You record a sound for an eighth of a second, 1024 numbers at 8000 samples per second, and you ask which notes it holds. A computer takes the 1024 numbers and returns 1024 complex numbers in far less than a millisecond. @fig:fftp-bins shows the largest of them for a recording of one pure tone of 440 Hz. No entry stands for 440 Hz. Two entries near it are large, and many others are not zero. What do these numbers say about the sound?

::: figure fig:fftp-bins {fig=c6-fftp-bins width=1}
A tone of 440 Hz with the amplitude 1, cut to 1024 samples at 8000 samples per second. The thin curve is $\frac{2}{N} \lvert \hat x \rvert$, the size of the transform of the cut signal in units of the amplitude. The dots are its values at the bins, $7.8125$ Hz apart. The tone lies at the position $56.32$ (dashed line). Bin 56 shows $0.840$ and bin 57 shows $0.395$.
:::

The first two sections read such a spectrum. Where do the entries sit on the frequency axis? Why does a tone spread over many of them? And how does a window make a weak tone visible beside a strong one? The next three are about speed. The fast transform of N8 needs a length that is a power of 2. We remove this condition, and we filter signals that are too long for one transform. Then the fast transform solves linear systems, and we bound its rounding errors.

The last section asks what is left when the sound is noise. The spectrum of noise is as rough as the noise, and it stays rough however long we record. We find the law of its entries, and with it a test that tells a hidden tone from chance.

The programs are in `examples/C6/fft/`.

## Goals

After this chapter you can:

- read frequencies and amplitudes from a discrete Fourier transform, and choose a window for a measurement;
- compute transforms of every length in order $N \log N$, also for prime $N$, and count the operations;
- filter a long signal in blocks, and choose the length of the blocks;
- solve a Toeplitz system with conjugate gradients and a circulant preconditioner;
- bound the rounding error of the fast transform;
- average periodograms, and test whether a peak in a spectrum is a tone or noise.

## Prerequisites

You need the discrete Fourier transform (@def:cip-dft), the radix-2 transform (@thm:fagr-fft, @thm:tgi-fft-count), and the convolution theorem with zero padding (@thm:tgi-convolution, @prop:tgi-zero-padding). From this volume you need the transform $\hat x(\omega)$ of a signal (@def:ltis-frequency-response), white noise (@def:ltis-white-noise) and the folding of frequencies (@prop:smpl-folding). Section 3.6 uses preconditioned conjugate gradients (@alg:pcd-pcg, @prop:cgm-cluster), and Section 3.7 uses the model of rounding errors (@lem:bks-gamma-rules). Section 3.8 uses the normal, exponential and chi-squared laws (@def:normal-law, @def:exponential-law, @def:cl-chi-squared).
