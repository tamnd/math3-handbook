---
title: The Kolmogorov extension theorem
---

Toss a fair coin again and again, and write $1$ for a head. The Go function `Tosses` with seed $1$ gives the first twenty tosses $11111010110111110010$. Next add independent standard normal steps. The function `GaussianWalk` with seed $1$ gives the partial sums $S_n$ of a Gaussian random walk.

| $n$ | heads$/n$ | $S_n$ | $S_n / \sqrt{n}$ |
| --- | --- | --- | --- |
| $10$ | $0.8000$ | $0.8219$ | $0.2599$ |
| $100$ | $0.6100$ | $3.8759$ | $0.3876$ |
| $10^4$ | $0.5000$ | $51.0209$ | $0.5102$ |
| $10^6$ | $0.5010$ | $-116.0984$ | $-0.1161$ |

The fraction of heads settles near $\frac12$, as the strong law says. The ratio $S_n / \sqrt{n}$ has the law $\mathcal{N}(0, 1)$ for each $n$, and by the law of the iterated logarithm it does not settle (@prop:slaw-lil). @fig:kext-opening shows the tosses and five walks on one time axis.

::: figure fig:kext-opening {fig=p4-kext-opening width=1.0 panels=2}
Simulated tosses and walks on the times $1$ to $50$, from numpy seed $1$. (a) The tosses as points at the heights $0$ and $1$, with the running fraction of heads. (b) Five paths of the Gaussian random walk, with the curves $\pm 2 \sqrt{n}$.
:::

A program makes finitely many tosses, but the strong law is a statement about the whole infinite sequence. So we need one probability space that carries all the tosses at once. For Brownian motion we need a random function of $t \in [0, \infty)$, and at first we know only its laws at finitely many times. When do such laws come from one random path, and how much do they fix? This chapter answers both questions.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- describe a stochastic process by its finite-dimensional distributions, and show that they fix its law on the product σ-algebra;
- test a family of laws for consistency, and recognise products, Gaussian families and Markov families as consistent;
- prove Kolmogorov's extension theorem for a Polish state space and any index set, with Ulam's lemma and compact sets;
- build the canonical process of a consistent family, and use it as a standard model of a process;
- show that each event of the product σ-algebra depends on countably many coordinates, so that continuity of the paths is not an event;
- prove the Ionescu-Tulcea theorem for kernels on Polish spaces, and describe exchangeable sequences as mixtures.

## Prerequisites

From G1 you need Polish spaces (Chapter 11). From N3 you need compact metric spaces and total boundedness (Chapter 4). From N6 you need the π-λ theorem (Chapter 2), the extension of a premeasure (Chapter 3) and the product σ-algebra (Chapter 7). From P3 you need laws and π-systems (Chapter 1), Kolmogorov's theorem on $\mathbb{R}^{\mathbb{N}}$ and the 0-1 laws (Chapter 3), Gaussian vectors (Chapter 7) and probability kernels (Chapter 9). You also need Pólya's urn (Chapter 11), the canonical chain (Chapter 12) and Brownian motion (Chapter 13).
