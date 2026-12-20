---
title: Markov processes
---

Let $\varepsilon_1, \varepsilon_2, \ldots$ be independent standard normal variables, and let $X_{n+1} = a X_n + \varepsilon_{n+1}$ from $X_0 = 0$. This is the AR(1) chain of time series. The Go function `AR1Path` runs it with seed $1$.

| $a$ | $X_{10}$ | $X_{100}$ | $X_{1000}$ |
| --- | --- | --- | --- |
| $0.5$ | $0.1632$ | $-0.6395$ | $1.2199$ |
| $1$ | $0.8219$ | $3.8759$ | $19.2020$ |

For $a = 0.5$ the values stay near $0$. Over $10^6$ steps the time averages of $X_n$ and $X_n^2$ are $-0.0003$ and $1.3325$, close to $0$ and $\frac43$. For $a = 1$ the chain is a random walk with normal steps, and it wanders off. @fig:mkv-opening shows five paths for each $a$.

::: figure fig:mkv-opening {fig=p3-mkv-opening width=1.0 panels=2}
Five paths of the AR(1) chain $X_{n+1} = a X_n + \varepsilon_{n+1}$ from $X_0 = 0$, for $200$ steps, from numpy seed $1$. (a) For $a = 0.5$ the paths stay in a band around $0$. (b) For $a = 1$ they spread like $\sqrt{n}$.
:::

The chain of P1, Chapter 12 lives on a countable set, and a matrix gives its steps. Here the state space is the line, and each state $x$ has a law $\mathcal{N}(ax, 1)$ for the next state. What replaces the matrix, which law does the chain settle to, and does the chain exist as one random sequence? This chapter answers these questions with kernels. Then it lets time run in a continuum: the Poisson process counts arrivals at random times, chains jump after exponential holding times, and a queue grows and shrinks.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- describe a chain on a general state space by a Markov kernel, and let kernels act on functions and on laws;
- build the law of a chain on the path space, and use the Markov property at fixed times and at stopping times;
- find hitting probabilities from harmonic functions with a martingale;
- build the Poisson process from exponential gaps, prove that its counts are Poisson with independent increments, and thin and merge such processes;
- describe a chain in continuous time by its Q-matrix, compute $e^{tQ}$ and the stationary law, and simulate the chain;
- find the stationary law of a birth and death chain, and apply it to the M/M/1 queue.

## Prerequisites

From P1 you need Markov chains on a countable set (Chapter 12), the Poisson law (Chapter 5) and the exponential law (Chapter 6). From A1 you need the exponential of a matrix (Chapter 9). From N6 you need the π-λ theorem (Chapter 2), simple functions (Chapter 4) and the monotone and dominated convergence theorems (Chapter 6). From this volume you need Kolmogorov's extension theorem (Chapter 3), weak convergence and characteristic functions (Chapters 5 and 6), probability kernels (Chapter 9) and stopping times and optional stopping (Chapter 10).
