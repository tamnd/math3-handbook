---
title: Filters
---

A telephone call is recorded beside a power cable. The voice lies between 300 and 3400 Hz. The cable adds a hum of 50 Hz and its second harmonic, 100 Hz. You want to keep the voice as it is and remove the hum. The difference of neighbors, $y[n] = x[n] - x[n-1]$, makes the tone of 50 Hz 25 times weaker. But it also changes the voice: it makes the tones at 3400 Hz more than 8 times as strong as those at 300 Hz.

A better filter keeps every tone from 300 Hz up at its full strength and weakens every tone up to 100 Hz by a factor of 100. How many taps does it need? Can a filter remove the low tones completely?

The answer to the second question is no, if the filter uses only the present and the past. So we must say which errors we accept, and the chapter has three ways to find a short filter within them. The cut formula gives a first one, least squares a second one. The third makes the largest error as small as possible, and a theorem tells us when we have reached it.

The noise in a record is not always a hum at known frequencies. The second half of the chapter treats a signal and a noise that are both random. We compute the filter that brings the record as close as possible to the signal. Then we let a filter find these taps by itself, one sample at a time.

## Goals

After this chapter you can:

- write a specification for a filter, and say why a causal stable filter cannot be $0$ on a band;
- recognize the four types of linear-phase filters and the zeros that each of them must have;
- design a low-pass filter with a window, by least squares and with the smallest largest error, and compare their lengths;
- prove that a filter is the best one from the alternating signs of its error;
- compute the best filter against noise from covariances, and from spectra when all taps are allowed;
- run a filter that learns, and choose its step.

## Prerequisites

From Chapter 1 you need the frequency response, the group delay, stability and white noise (@def:ltis-frequency-response, @def:ltis-group-delay, @thm:ltis-stability, @def:ltis-white-noise). From Chapter 3 come the windows and the Toeplitz matrices (@def:fftp-window, @def:fftp-toeplitz). Section 4.2 uses the identity theorem for holomorphic functions (@thm:cif-identity) and the Gibbs phenomenon (@thm:fejr-gibbs). Section 4.6 extends the equioscillation theorem of C1 (@thm:bap-equioscillation). Section 4.7 uses covariances (@def:covariance) and Wiener's lemma (@thm:gelf-wiener), and Section 4.8 uses stochastic gradient descent (@def:sgd-method).
