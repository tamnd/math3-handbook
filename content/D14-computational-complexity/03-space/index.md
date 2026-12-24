---
title: "Space: Savitch's theorem and the Immerman-Szelepcsényi theorem"
---

You stand in the maze of @fig:spcx-maze and want to know if there is a way to the exit. The usual method puts a mark in each room that you have seen. It never goes twice through the same part of the maze, but it needs as many marks as there are rooms.

::: figure fig:spcx-maze {fig=d14-spcx-maze width=0.95}
A maze with $96$ rooms. Left, a search from the room $s$ has marked $57$ rooms before it finds the exit $t$. Right, the shortest way from $s$ to $t$ has $23$ steps. The ring is the room in the middle of the way, after $12$ steps.
:::

Now suppose that you have only a small sheet of paper, and no marks. You can write down the numbers of a few rooms, and you can wait as long as you like. Can you still find out if there is a way?

Memory is different from time, because it can be used again. This chapter shows how far that goes. A machine with a small memory can search a large maze, evaluate a long formula, find the winner of a game, and repeat a long computation of another machine.

## Goals

After this chapter you can:

- define the classes $\mathrm{SPACE}(S)$ and $\mathrm{NSPACE}(S)$, and compare them with classes of time by the graph of configurations;
- prove the space hierarchy theorem;
- compose two functions in logarithmic space, and prove that the path problem is NL-complete;
- prove Savitch's theorem and the Immerman-Szelepcsényi theorem;
- prove that quantified formulas and generalized geography are PSPACE-complete;
- evaluate a tree with registers that are already in use;
- prove the theorem of Williams, by which time $T$ needs space of the order of $\sqrt{T \log T}$ only.

## Prerequisites

You need the machines, the clocks and the time hierarchy theorem of Chapter 1 (@sec:tihi-machines to @sec:tihi-ntime). From D12 you need NP-completeness (Chapter 11). @sec:spcx-tqbf uses propositional formulas (F2), and @sec:spcx-tree uses the numbers modulo a prime (F1, Chapter 9).
