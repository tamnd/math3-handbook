---
title: Linear time-invariant systems
---

A sensor gives a new number each second, and every number carries an error. To see the slow change behind the errors, you smooth the record. You can replace each number by the average of itself and its two neighbors. You can use the weights $\frac14, \frac12, \frac14$, which trust the middle value more. Or you can keep one running value $y$ and move it by a tenth of the distance toward each new number: $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. @fig:ltis-smoothers shows the results. What do these three methods have in common?

::: figure fig:ltis-smoothers {fig=c6-ltis-smoothers width=1}
Two hundred numbers of a noisy record, and the record after each of three smoothers. The thin line in each panel is the signal without noise, a cosine that repeats after 100 samples. (a) The record. The noise has the standard deviation $0.4$. (b) The average of three neighbors. (c) The weights $\frac14, \frac12, \frac14$. (d) The recursion $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. It removes most of the noise, but its result is lower than the signal and comes about 8 samples late.
:::

All three are linear, and all three treat every moment of time in the same way. These two properties fix almost everything. In all three, the answer to one short knock determines the answer to every input. A pure tone goes in and the same tone comes out, larger or smaller and a little late. So one function of the frequency describes the whole system.

The chapter also asks how to find a known shape in a noisy record. The best system for this task is the shape itself, run backward.

## Goals

After this chapter you can:

- decide whether a system is linear and time-invariant, and compute its output by a convolution with its impulse response;
- decide whether a filter is stable, and compute its largest output for a bounded input;
- find the frequency response of a filter, its gain in decibels and its delay;
- find a known signal in white noise with the best filter, and prove that it is the best;
- replace a circuit with a resistor and a capacitor by a recursion.

## Prerequisites

You need [[bounded-operator|bounded operators]] (N7), Hölder's inequality (@thm:lsp-holder), Minkowski's inequality (@thm:lsp-minkowski) and the completeness of $L^2$ (@thm:lsp-riesz-fischer). From N8 come the Riesz-Fischer theorem for the circle (@thm:ltwo-riesz-fischer), Fejér's theorem (@thm:fejr-fejer) and, for Section 1.8, the Fourier transform on the line (@def:ftr-fourier-transform). Section 1.2 uses a Banach limit (@thm:hahn-banach-limit-exists). Section 1.7 uses the covariance and the variance of a sum (@def:covariance, @thm:variance-of-sum).
