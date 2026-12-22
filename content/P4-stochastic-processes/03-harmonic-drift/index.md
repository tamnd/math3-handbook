---
title: Harmonic functions, martingales and Foster-Lyapunov criteria
---

A server handles one customer in each unit of time, and on average $\rho$ new customers arrive in it. For $\rho < 1$ a line of $x$ customers needs the mean time $x/(1 - \rho)$ to empty, whatever the other details of the arrivals are. This chapter proves it with one short calculation: from $x \ge 1$, the mean change of the line in one step is $\rho - 1$. The same calculation shows that the queue has a stationary law, and it never finds this law.

Chapter 2 decided such questions with invariant measures. An invariant measure solves an infinite system of equations, and for many chains no formula solves it. This chapter replaces the equations by inequalities. We choose a function $V$ of the state and look at its mean change in one step. The sign of this change off a finite set decides whether the chain is transient, recurrent or positive recurrent (@fig:drift-map). The martingales of P3 turn the inequality for one step into a statement about the whole path.

::: figure fig:drift-map {fig=p4-drift-map width=1.0}
The chapter in one diagram. Each row has a function of the state on the left and what it proves on the right, and the note at the arrow names the further condition or the method. Here $F$ is a finite set of states, and the drift of a function is its mean change in one step. The three rows in blue use the drift of a function $V \ge 0$.
:::

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- write a hitting probability or a mean hitting time as the minimal nonnegative solution of a linear system, and compute it with an error bound;
- use nonnegative supermartingales to decide between recurrence and transience;
- prove with a test function that the random walk on $\mathbb{Z}^d$ is transient for $d \ge 3$;
- find the drift of a function, and use it to prove recurrence and positive recurrence;
- bound mean hitting times and stationary means by drift, without the stationary law.

## Prerequisites

From P1 you need [[recurrent-state|recurrent]] and [[transient-state|transient states]], and the hitting probabilities of Chapter 12. From P3 you need [[stopping-time|stopping times]] and Wald's identity (Chapter 10), the [[supermartingale|supermartingales]] and their convergence (Chapters 10 and 11), and the [[strong-markov-property|strong Markov property]] (Chapter 12). From Chapter 2 you need the hitting time $\tau_A$, the return time $\tau_x^+$, and the theorem that ties positive recurrence to stationary laws (@thm:cmc-positive-recurrence).
