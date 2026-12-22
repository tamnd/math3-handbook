---
title: Donsker's invariance principle
---

Which properties of a long fair game depend on the rules of the game, and which do not? The central limit theorem answers this for the total gain. This chapter answers it for the whole history of the game: the highest gain, the time in the lead, the last time at which the players are even. The rescaled path of every random walk with a finite variance has one limit in law, and the limit is [[brownian-motion|Brownian motion]]. In @fig:dnsk-opening the two games look different after ten rounds, and alike after $10^4$.

::: figure fig:dnsk-opening {fig=p4-dnsk-opening width=1.0 panels=3}
Walks with $n = 10$, $100$ and $10^4$ steps, drawn on the time interval $[0, 1]$ with the heights divided by $\sqrt n$. In each panel one path has the steps $\pm 1$ and the other the steps $E - 1$, where $E$ is exponential with the mean $1$. All are simulated, from numpy seed $13$. For $n = 10$ the edges of the first path have only two slopes. In the last panel each narrow column of the picture shows only the least and the largest value in it.
:::

We prove this milestone of the volume in two ways. The first proof uses compactness in the space of continuous paths. The second one finds the walk inside a Brownian path. Then we use the theorem to find limit laws, and we use the embedding to prove the law of the iterated logarithm.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy.

## Goals

After this chapter you can:

- decide whether a sequence of laws on $C[0, 1]$ is tight, from its modulus of continuity;
- prove Donsker's theorem from the central limit theorem and one maximal inequality;
- pass from a limit of paths to the limit law of a functional, and check that the functional is continuous at almost every Brownian path;
- find the limit laws of the maximum, of the time above zero and of the last zero of a walk;
- embed a law with the mean $0$ and a finite variance into a Brownian path;
- prove the law of the iterated logarithm for walks from the one for Brownian motion;
- say where the limit law of the Kolmogorov-Smirnov statistic comes from.

## Prerequisites

From P3 you need weak convergence with the mapping theorem, Slutsky's lemma and Prokhorov's theorem (Chapter 5), and the central limit theorem with the theorem of Cramér and Wold (Chapter 6). You also need Lindeberg's theorem (Chapter 7), the strong law with its maximal inequality (Chapter 4), Doob's inequality (Chapter 10) and [[brownian-motion|Brownian motion]] (Chapter 13).

From this volume you need the space of continuous paths and the existence of Brownian motion (Chapter 10), and its zeros and its law of the iterated logarithm (Chapter 11). The strong Markov property and the law of the maximum come from Chapter 12.

From N3 you need the completeness of $C[0, 1]$ (Chapter 3), the theorem of Arzelà and Ascoli (Chapter 10) and the separability of $C[0, 1]$ (Chapter 14). The proofs also use Stirling's formula (N1, Chapter 12) and the first Borel-Cantelli lemma (P1, Chapter 2). Only the last section needs the Kolmogorov-Smirnov test (P2, Chapter 8), the Brownian bridge (Chapter 9) and the Poisson process (Chapter 5).
