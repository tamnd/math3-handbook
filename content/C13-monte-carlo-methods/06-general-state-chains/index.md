---
title: Markov chains on general state spaces
---

A Markov chain with a density, such as the AR(1) chain, visits no point twice, so the returns to a state, which drive the theory of countable chains, are gone. This chapter puts a coin in their place. When the chain is in a small set, a coin with the probability $\varepsilon$ makes the next state independent of the past. The times of these restarts cut the path into i.i.d. cycles. The cycles give the invariant law and the ergodic theorem. Under Doeblin's condition a coupling gives a geometric bound on the distance to the invariant law.

::: figure fig:gssc-opening {fig=c13-gssc-opening width=0.95}
Left: the first 300 steps of the AR(1) chain $X_{n+1} = 0.9 X_n + \sqrt{0.19} \, \xi_{n+1}$ from $X_0 = 3$, with the band $[-1, 1]$. Right: the running mean of $X_k^2$ over $10^6$ steps against $\log_{10} n$, with the limit $1$.
:::

## Goals

After this chapter you can:

- check that a law is invariant for a kernel on a general space, directly or by detailed balance;
- find a small set and its minorization constant for a chain with a density;
- build the split chain of a chain with a small set and prove that its first coordinate is the original chain;
- prove that the cycles between regeneration times are i.i.d., and write the invariant law as a mean over one cycle;
- prove the ergodic theorem for a chain with a small set and a finite mean return time, and bound the return time with a drift function;
- prove Doeblin's geometric bound by coupling, and tell why convergence of laws needs aperiodicity while the ergodic theorem does not.

## Prerequisites

From P3 you need [[markov-kernel|Markov kernels]] and the [[canonical-markov-chain|canonical chain]] of @def:mkv-canonical, built by the theorem of Ionescu Tulcea (@thm:mkv-ionescu-tulcea), with the [[strong-markov-property|strong Markov property]] (@thm:mkv-strong-markov), and the strong law (@prop:slaw-iid-truncation). From P4 you need the countable theory: the excursions of @prop:cmc-excursions-iid, the [[invariant-measure-chain|invariant measure]] of @thm:cmc-invariant-measure, the [[markov-chain-ergodic-theorem|ergodic theorem]] @thm:cmc-ergodic, and the rate @eq:renw-rate of a renewal process. From P1 you need the [[total-variation-distance|total variation distance]] (@def:total-variation) and the coupling inequality (@lem:coupling-inequality). The chapter uses no earlier chapter of this volume.
