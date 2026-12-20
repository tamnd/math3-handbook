---
title: Martingales
---

A player bets on the tosses of a fair coin. A win pays the stake and a loss costs it. Can a clever rule for the stakes, or for the time to stop, make the game favourable? The Go function `Play` tries three rules, each $10^6$ times with seed $1$.

| strategy | mean gain | $\mathbb{P}(\text{gain} > 0)$ | worst gain |
| --- | --- | --- | --- |
| bet $1$ for $100$ rounds | $-0.0067$ | $0.4596$ | $-48$ |
| bet $1$ until the gain is $1$, at most $100$ rounds | $0.0090$ | $0.9209$ | $-50$ |
| bet $1, 2, 4, \ldots$ until the first win, at most $10$ bets | $-0.0271$ | $0.9990$ | $-1023$ |

The last two rules end ahead in most games, but the mean gain stays at $0$ up to the sampling error. The exact chances to end ahead are $0.4602$, $0.9204$ and $1 - 2^{-10} = 0.99902$, and each exact mean gain is $0$. Rare large losses pay for frequent small wins. @fig:mart-opening shows the fortunes of the first rule.

::: figure fig:mart-opening {fig=p3-mart-opening width=1.0 panels=2}
A player bets $1$ on each toss of a fair coin. (a) Twenty fortunes $S_0, \ldots, S_{100}$. (b) The mean of $10\,000$ fortunes at each time $n$ stays near $0$, while the fortunes spread like $\pm\sqrt{n}$.
:::

A martingale is the fortune in a fair game: given the past, the mean of the next fortune is the present one. No bounded rule for the stakes or for the time to stop changes the mean. This optional stopping theorem is also a method to compute ruin probabilities, waiting times and exit times. Doob's inequalities bound the maximum of a martingale, and the Azuma-Hoeffding inequality bounds its deviations.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- decide whether a process is a martingale, a submartingale or a supermartingale, and build martingales from sums, products and conditional expectations;
- write a betting strategy as a martingale transform, and decide whether a random time is a stopping time;
- state the optional stopping theorem with its conditions, and compute ruin probabilities, mean durations and waiting times with it;
- prove Wald's identities and bound mean exit times;
- write the Doob decomposition, and use Doob's maximal and $L^p$ inequalities;
- bound the deviations of a function of independent variables with the Azuma-Hoeffding inequality.

## Prerequisites

From P1 you need the gambler's ruin (Chapter 12), Wald's identity (Chapter 8) and Hoeffding's inequality (Chapter 10). From N6 you need the convergence theorems (Chapter 6), Fubini's theorem (Chapter 7) and Hölder's inequality (Chapter 8). From this volume you need uniform integrability (Chapter 2), independence (Chapter 3), Kolmogorov's maximal inequality (Chapter 4) and conditional expectations (Chapter 9).
