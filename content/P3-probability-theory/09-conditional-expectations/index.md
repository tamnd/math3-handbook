---
title: Conditional expectation
---

Pick a point $\omega$ uniformly in $[0, 1)$, and let $X(\omega) = \omega + \frac12 \sin(4\pi\omega)$. You do not see $\omega$. You learn only in which of the $2^k$ intervals $[j 2^{-k}, (j + 1) 2^{-k})$ it lies. What is your best guess of $X$? Guess the average of $X$ over that interval. This guess is a new random variable, the conditional expectation of $X$ given the information. The table gives the root mean square error of the guess, computed by the Go function `DyadicError`.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| error | $0.3588$ | $0.2574$ | $0.1700$ | $0.1581$ | $0.0814$ | $0.0205$ | $0.0051$ | $0.0013$ |

For $k = 0$ you learn nothing, the guess is the mean $\frac12$, and the error is the standard deviation of $X$. From $k = 4$ on, each new level of information halves the error. @fig:cexp-opening shows the guesses for $k = 1$, $3$ and $5$.

::: figure fig:cexp-opening {fig=p3-cexp-opening width=1.0 panels=2}
The averages of $X(\omega) = \omega + \frac12 \sin(4\pi\omega)$ on dyadic intervals. (a) $X$ (thin curve) and its averages on $2$, $8$ and $32$ intervals (steps). Each step is the conditional expectation of $X$ given the σ-algebra of the intervals. (b) The root mean square error of the averages on $2^k$ intervals against $k$, on a logarithmic scale. From $k = 4$ on it is close to the line $1.3146 \cdot 2^{-k}$.
:::

P1 defined $\mathbb{E}[Y \mid X]$ for a random variable $X$, and N6 defined $\mathbb{E}[f \mid \mathcal{G}]$ for a σ-algebra $\mathcal{G}$, with the theorem of Radon and Nikodym. This chapter takes the definition, the existence and the tower rule from N6, and adds what probability needs. We prove the existence again, by an orthogonal projection, and we collect the rules for computing with conditional expectations. Then we condition events, families of events and whole laws: conditional probabilities, conditional independence and regular conditional laws. The chapter ends with Gaussian vectors, where all conditional laws are Gaussian, and with the Kalman filter, which updates a conditional law with each new measurement. Martingales in Chapter 10 and Markov processes in Chapter 12 use all these tools.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- compute $\mathbb{E}[X \mid \mathcal{G}]$ when $\mathcal{G}$ comes from a partition, and check the defining property;
- prove the existence of conditional expectations by an orthogonal projection in $L^2$;
- use linearity, positivity, the tower rule, taking out what is known, independence, the conditional Jensen inequality and the conditional convergence theorems;
- explain why a conditional probability is countably additive only almost surely;
- decide whether two families of events are conditionally independent, and compute with a coin of random bias;
- build a regular conditional law of a real variable, and compute expectations by disintegration;
- condition a Gaussian vector, and run the Kalman filter.

## Prerequisites

From P1 you need conditional expectation given a random variable (Chapter 8) and Markov chains (Chapter 12). From N6 you need the convergence theorems (Chapter 6), the spaces $L^p$ and Hilbert spaces (Chapter 8), and conditional expectation given a σ-algebra (Chapter 9). From this volume you need the σ-algebra of a random variable and the Doob-Dynkin lemma (Chapter 1), independence of σ-algebras (Chapter 3), and Gaussian vectors (Chapter 7).
