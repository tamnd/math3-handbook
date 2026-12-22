---
title: Linear time-invariant systems
---

A sensor gives a new number each second, and every number carries an error. You want to see the slow change behind the errors, so you smooth the record. You can replace each number by the average of itself and its two neighbors. You can use the weights $\frac14, \frac12, \frac14$ instead, which trust the middle value more. Or you can keep one running value $y$ and move it by a tenth of the distance toward each new number: $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. @fig:ltis-smoothers shows the three results. What do these three methods have in common?

::: figure fig:ltis-smoothers {fig=c6-ltis-smoothers width=1}
Two hundred numbers of a noisy record, and the record after each of three smoothers. The thin line in each panel is the signal without noise, a cosine that repeats after 100 samples. (a) The record. The noise has the standard deviation $0.4$. (b) The average of three neighbors. (c) The weights $\frac14, \frac12, \frac14$. (d) The recursion $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$. It removes most of the noise, but its result is lower than the signal and comes about 8 samples late.
:::

The first two methods look at three numbers, and the third one remembers the whole past. Yet all three are linear, and all three treat every moment of time in the same way. This chapter shows that these two properties fix almost everything. The answer to one short knock determines the answer to every input. A pure tone goes in and the same tone comes out, larger or smaller and a little late. So one function of the frequency describes the whole system.

The chapter sets the language of the book: signals and shifts, convolution, stability, gain and delay. It also answers a second question, how to find a known shape in a noisy record. The best system for this task is the shape itself, run backward.

## Goals

After this chapter you can:

- decide whether a system is linear and time-invariant, find its impulse response, and compute its output by a convolution;
- say for which spaces of signals a convolution describes every bounded linear time-invariant system, and give a system on the bounded signals that no convolution describes;
- decide whether a filter is stable, and compute its largest amplification of a bounded input;
- find the frequency response of a finite and of a recursive filter, and read the gain in decibels and the delay from it;
- prove that the reversed signal is the best filter for finding a known signal in white noise, and use it with a Barker code;
- replace a circuit with a resistor and a capacitor by a recursion that gives the same values at the sample times.

## Prerequisites

From N3 and N7 you need the spaces $\ell^p$ and [[bounded-operator|bounded operators]]. From N6 you need Hölder's inequality (@thm:lsp-holder), Minkowski's inequality (@thm:lsp-minkowski) and the completeness of $L^2$ (@thm:lsp-riesz-fischer). From N8 you need the Riesz-Fischer theorem for the circle (@thm:ltwo-riesz-fischer) and, for Section 1.8, the Fourier transform on the line (@def:ftr-fourier-transform). Section 1.2 uses a Banach limit (@thm:hahn-banach-limit-exists). Section 1.7 uses the covariance and the variance of a sum (@def:covariance, @thm:variance-of-sum).
