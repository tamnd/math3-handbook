---
title: Dovetailing
---

$K$ is not decidable, but half of it can be computed. The universal program, run on $(e, e)$, halts exactly when $e \in K$. So $K$ is the domain of the partial computable function $e \mapsto \Phi(e, e)$, and a program confirms every member of $K$ in finite time, though it says nothing about the others. This section turns the confirmations into a list.

## Running all inputs in turns

Take a program $P_e$ and ask for a list of the inputs on which it halts, that is of $W_e$. The obvious method runs $P_e$ on $0$, then on $1$, and so on, and writes down each input whose run halts. It fails at the first input whose run goes on for ever: the inputs after it are never tried. The cure is to give each run a budget of steps, and to raise the budgets in turns.

::: algorithm alg:halt-dovetail (Dovetailing)
1. input: a program $P$ with one input
2. for $s = 0, 1, 2, \dots$:
3. for $x = 0, 1, \dots, s$: if $x$ is not yet listed and the run of $P$ on $x$ halts within $s - x$ steps, list $x$
:::

This is **dovetailing**: the runs on all inputs advance together, each by a step at a time. At stage $s$ the algorithm runs $P$ on $x$ for $t = s - x$ steps, so it visits the pairs $(x, t)$ with $x + t = s$, one diagonal at a time, in the order of the numbers $\pi(t, x)$ of Chapter 1.

The algorithm never stops; the Go function `Dovetail` stops after a given number of stages. Each stage takes finitely many steps, so every stage is reached.

::: proposition prop:halt-dovetail (Dovetailing lists the domain) {lean="none: the proof is long and is left to a later pass"}
For every program $P$, @alg:halt-dovetail lists each element of the domain of the function that $P$ computes exactly once, and nothing else. If $P$ halts on $x$ after $t$ steps, then $x$ is listed at stage $x + t$.
:::

::: proof
An input is listed only after a run on it halts, and only once. If $P$ halts on $x$ after $t$ steps, a run with a budget of $b$ steps halts exactly when $b \ge t$. At stage $s \ge x$ the budget of $x$ is $s - x$, so the first stage at which $x$ is listed is $s = x + t$.
:::

@fig:halt-dovetail runs the algorithm on HaltsIfEven of Chapter 1, which halts on $x$ exactly when $x$ is even. The run on $2i$ takes $3i + 1$ steps, so $2i$ is listed at stage $5i + 1$, and the odd inputs, whose runs never end, get a larger budget at each stage and block nothing. The test `TestDovetail` checks the first twelve finds.

::: figure fig:halt-dovetail {fig=f5-halt-dovetail width=0.9}
Dovetailing HaltsIfEven for the stages $0$ to $11$. The column $x$ is the input and the row $t$ the budget of steps, time going down. Stage $s$ visits the cells of the diagonal $x + t = s$, from $x = 0$ to $x = s$. A filled cell marks the halt of the run on $x$, at $(2i, 3i + 1)$, and after it the column is no longer visited. The shaded columns are the odd inputs, whose runs never halt. The inputs $0, 2, 4$ are listed at the stages $1, 6, 11$.
:::

The same algorithm with $P_x$ run on $x$ in place of $P$ on $x$ lists $K$, by the proof of @prop:halt-dovetail. In $61$ stages, the function `DovetailK` lists $56$ numbers, all up to $60$ except $22$, $30$, $39$, $49$ and $60$, whose programs begin with the loop $\mathrm{dec}(0, 1)$. The list is not in increasing order: $10$ comes before $9$. No program can put $K$ in increasing order, since a list in increasing order decides membership: $x \in K$ exactly when $x$ appears before the first member larger than $x$, and $K$ is infinite.

A set that an algorithm lists in this way is listable in the sense of F2. Chapter 8 shows that the listable sets are exactly the domains $W_e$, and that a set is decidable when it and its complement are both listable. So no algorithm lists the programs that never halt on their own number.

::: check chk:halt-dovetail
1. At which stage does dovetailing list $x = 6$ for HaltsIfEven? What happens at stage $3$?
2. Dovetailing of $P_{56} = \mathrm{dec}(1, 1)$: which inputs are listed, and at which stages?
3. Why is $K$ infinite? Give an infinite family of programs that halt on every input.
:::
