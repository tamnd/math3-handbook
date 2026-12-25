---
title: Variants
---

The definition of @sec:turm-machine made choices: one tape, infinite in both directions, one head, any finite alphabet. Other choices give other machines, and this section shows that they compute the same functions. A tape with a left end, two symbols, or several tapes change only the number of steps, and by an amount that we can bound. The bound for several tapes is a square, and Chapter 14 uses it.

## A tape with one end

The machine of D12 (@def:npc-turing-machine) has a tape with the cells $0, 1, 2, \dots$, and a move left at cell $0$ keeps the head at cell $0$. Call a machine of @def:turm-machine with such a tape a *one-way machine*. Its runs are defined as in @def:turm-configuration, with $i - 1$ replaced by $\max(i - 1, 0)$ for a move left.

::: theorem thm:turm-one-way (One-way and two-way tapes) {lean="none: the proof builds a simulation of one machine by another, and it is long"}
1. For every one-way machine $M$ there is a machine $M'$ with a two-way tape such that, on every input, $M'$ halts exactly when $M$ halts. It then has the same tape on the cells $0, 1, 2, \dots$, a marker $\triangleright$ on the cell $-1$, and blanks on the cells $-2, -3, \dots$. If $M$ halts after $t$ steps, then $M'$ halts after at most $2t + 2$ steps.
2. For every machine $M$ with a two-way tape there is a one-way machine $M'$ such that, on every input, $M'$ halts exactly when $M$ halts, and after the same number of steps. The tape of $M'$ holds the tape of $M$ folded at cell $0$.
:::

::: proof
1. $M'$ first writes a new symbol $\triangleright$ in the cell $-1$ and returns to cell $0$, in $2$ steps. It then runs the rows of $M$. When a move left lands on $\triangleright$, it moves right again, one more step, and this puts the head on cell $0$, as the move of $M$ does. Each step of $M$ costs at most $2$ steps of $M'$. The marker stays on the cell $-1$; a machine that must leave a clean tape can erase it at the end, at the cost of a walk to it and back.

2. The cell $i \ge 0$ of $M'$ holds a pair $(\tau(i), \tau(-i - 1))$: the upper track holds the cells $0, 1, 2, \dots$ of $M$ and the lower track the cells $-1, -2, \dots$, folded under them. A symbol $a$ of the input is read as the pair $(a, \sqcup)$. The states of $M'$ are the pairs $(q, s)$, with $s \in \{ \mathrm{up}, \mathrm{down} \}$ the track that the head of $M$ is on. On the upper track a move of $M$ is the same move of $M'$. On the lower track it is the opposite move: a move left of $M$, from $-i - 1$ to $-i - 2$, is a move right of $M'$. The fold is at cell $0$. A move left of $M$ from cell $0$ goes to cell $-1$, which is the lower track of the same cell. $M'$ makes it by a move left at cell $0$, which keeps the head there, and a change of track in the state. A move right from $-1$ goes back in the same way. To know that it is at cell $0$, $M'$ marks that cell in its first step, when the start state tells it where it is, and reads the mark later. So each step of $M$ is one step of $M'$.
:::

## Two symbols

A machine may use any finite alphabet, and a large alphabet saves steps and states. But two symbols suffice. Fix $\ell \ge 1$ with $2^\ell \ge |\Gamma|$ and a code $c \colon \Gamma \to \{ \sqcup, 1 \}^\ell$ that is one-to-one and has $c(\sqcup) = \sqcup^\ell$. The code of a tape replaces each cell by the block of $\ell$ cells that holds the code of its symbol.

::: proposition prop:turm-two-symbols (Two symbols suffice) {lean="none: the proof builds a simulation of one machine by another, and it is long"}
For every Turing machine $M$ with the tape alphabet $\Gamma$ there is a machine $M_2$ with the tape alphabet $\{ \sqcup, 1 \}$ with the following property. On the code of every word $w$, $M_2$ halts exactly when $M$ halts on $w$, and then with the code of the last tape of $M$. If $M$ halts after $t$ steps, $M_2$ halts after at most $(3\ell + 2)t + \ell$ steps.
:::

::: proof
$M_2$ keeps its head on the first cell of the block of the cell of $M$ under the head. To carry out a step, it reads the block in $\ell$ steps to the right, writing back what it reads and keeping the bits in its state. It now knows the symbol $a$ under the head of $M$. If $\delta(q, a)$ is undefined, it halts. If $\delta(q, a) = (b, D, p)$, it steps back left and writes $c(b)$ from right to left, in $\ell + 1$ steps, and ends on the last cell of the block before. It then moves to the first cell of the block before, in $\ell - 1$ steps, or of the block after, in $\ell + 1$ steps, and it enters the state that stands for $p$. A step of $M$ costs at most $3\ell + 2$ steps, and the halt costs $\ell$. The states of $M_2$ are triples: a state of $M$, the bits read so far, and the phase of the step. There are finitely many of them.
:::

Unary inputs and outputs use only $1$ and $\sqcup$, so for the functions on $\mathbb{N}$ of @def:turm-computable the code is needed only inside the run. Rewriting the input into codes with two symbols takes some care, since a blank cannot mark anything. @exr:turm-two-symbols-proof takes a shorter route, through register machines, to the same end: every Turing computable function is computed by a machine with the tape alphabet $\{ \sqcup, 1 \}$.

## Several tapes

::: definition def:turm-multitape (Machine with several tapes)
A **multi-tape Turing machine** with $k \ge 1$ tapes has $k$ tapes, each with its own head, and a transition function
$$ \delta \colon Q \times \Gamma^k \rightharpoonup \Gamma^k \times \{ \mathrm{L}, \mathrm{R}, \mathrm{S} \}^k \times Q . $$
In a step it reads the $k$ symbols under the heads, writes a symbol under each head, moves each head left, right or not at all ($\mathrm{S}$, stay), and changes the state. The input is on tape $1$ with the other tapes blank, the output is read on tape $1$ as in @def:turm-computable, and the other tapes may hold anything at the halt.
:::

::: lean def:turm-multitape
:::

The machine Pal2 with two tapes decides the palindromes in a linear number of steps. It copies the input to tape $2$, moves the head of tape $1$ back to the start, and then reads tape $1$ forwards while it reads tape $2$ backwards, erasing tape $1$ as it goes. On a palindrome of length $n$ it takes $3n + 4$ steps. With one tape, Pal took $\frac{(n + 1)(n + 2)}{2} + 1$ steps, and the left half of @fig:turm-slowdown compares the two.

A second tape does not add power, only speed. A machine with one tape can keep $k$ tapes as tracks of one tape, as in @fig:turm-multitape. Each cell of its tape is a column with $2k$ tracks, the symbol of each of the $k$ tapes at that place and a mark for each head that is there. The alphabet of columns is $(\Gamma \times \{ 0, 1 \})^k$, finite. End markers frame the columns that a head has visited.

::: figure fig:turm-multitape {fig=f5-turm-multitape width=0.9}
Three tapes as one tape. Above, a machine with three tapes, its heads on the cells $2$, $0$ and $3$. Below, one tape whose cells are columns of six tracks: for each tape the symbols, and under them a dot where the head of that tape is. The markers $\triangleright$ and $\triangleleft$ frame the columns.
:::

::: algorithm alg:turm-multitape (Simulate $k$ tapes on one tape)
1. input: a machine $M$ with $k$ tapes and a word $w$ of length $n$
2. write $\triangleright$ left of $w$. Sweep right, turning each symbol $a$ of $w$ into the column with $a$ on track $1$, blanks on the other tracks, and all head marks in the first column. Write $\triangleleft$ after the last column, at least one column from $\triangleright$, and walk back to $\triangleright$
3. sweep right to $\triangleleft$, keeping in the state the symbol under each head mark; let $a_1, \dots, a_k$ be the symbols read
4. if $\delta(q, a_1, \dots, a_k)$ is undefined, halt; otherwise let it be $(b_1, \dots, b_k, D_1, \dots, D_k, p)$
5. sweep left to $\triangleright$; at the mark of head $i$, write $b_i$ on track $i$ and move the mark one column by $D_i$. If the mark moves onto $\triangleleft$ or $\triangleright$, first move that marker one cell outwards, which adds a blank column
6. set $q \leftarrow p$ and go to step 3
:::

::: theorem thm:turm-multitape (One tape simulates several) {lean="none: the proof builds a simulation of one machine by another, and it is long"}
For every multi-tape Turing machine $M$ with $k$ tapes there is a Turing machine $M'$ with one tape that computes the same partial function. If $M$ halts after $t$ steps on an input of length $n$, then $M'$ simulates the $t$ steps and halts in at most
$$ (t + 1)(2n + 2t + 2k + 5) + 2n + 3 $$ {#eq:turm-square-bound}
steps, with $n$ read as $1$ when the input is empty. It then needs $O(n + t)$ more steps to write the output. So $M'$ takes $O((n + t)^2)$ steps, which is $O(t^2)$ when $t \ge n$.
:::

::: proof
$M'$ carries out @alg:turm-multitape. Its states hold the state of $M$, the symbols read so far in the sweep, the action chosen, and the phase of the step, finitely many. The columns between the markers hold the $k$ tapes of $M$ on the cells that the heads have visited. Every other cell of the $k$ tapes is blank, so the tracks hold all of each tape. Step 3 finds the symbols under the heads, and step 5 writes and moves as $M$ does. By induction on the steps of $M$, the tracks after $i$ rounds hold the configuration of $M$ after $i$ steps. So $M'$ halts exactly when $M$ halts, and it then turns track $1$ into a plain tape, erases the rest, and moves its head to the mark of head $1$. That is one sweep and a walk back, $O(n + t)$ steps.

We count the steps of the simulation. Let $w_i$ be the distance from $\triangleright$ to $\triangleleft$ after $i$ rounds. At the start $w_0 = n + 1$. A head moves at most one cell in a step, so each marker moves out by at most one cell in a round, and $w_i \le n + 1 + 2i$. Step 2 takes $1 + 2(n + 1) = 2n + 3$ steps. Round $i$ sweeps right and left, $2w_i$ steps. A mark that moves right costs $2$ more steps, out and back, and a marker that moves out costs at most $3$ more for both markers together. So the round costs at most $2w_i + 2k + 3$ steps. There are $t$ rounds and one more sweep that finds no transition, so the total is at most
$$ 2n + 3 + \sum_{i = 0}^{t} \bigl( 2(n + 1 + 2i) + 2k + 3 \bigr) = 2n + 3 + (t + 1)(2n + 2t + 2k + 5) . $$
:::

The Go function `SimulateOneTape` carries out @alg:turm-multitape with one head that moves a cell at a time, and counts every move. On $0^{40}$ it simulates the $124$ steps of Pal2 in $10\,795$ steps, below $124^2 = 15\,376$ and well below the bound @eq:turm-square-bound, $42\,208$. The right half of @fig:turm-slowdown plots the count against $t^2$. The square is the price of the sweeps: each step of $M$ costs a walk over all that $M$ has visited. Hennie's lower bound for the palindromes shows that no simulation with one tape avoids a loss of this order in general.

::: figure fig:turm-slowdown {fig=f5-turm-slowdown width=1.0}
What a second tape saves, and what the simulation costs, on the inputs $0^n$ for $n \le 40$. Left, the steps of Pal with one tape, $\frac{(n + 1)(n + 2)}{2} + 1$, and of Pal2 with two tapes, $3n + 4$. Right, the steps of the one-tape simulation of Pal2 (solid) against $t^2$ for the $t = 3n + 4$ steps of Pal2 (dashed). From $n = 4$ on the simulation stays below $t^2$.
:::

A machine with several heads on one tape is simulated in the same way, with a track of marks for each head. So are machines with a two-dimensional tape, by the rows-one-after-another argument of @sec:turm-analysis. Each variant computes the same partial functions as the machine of @def:turm-machine, at a cost in steps that is bounded by a polynomial.

::: check chk:turm-variants
1. In part 2 of @thm:turm-one-way, which cell of $M'$ and which track hold the cell $-3$ of $M$? Where does a move left of $M$ from cell $-3$ take the head of $M'$?
2. A machine has $5$ symbols. Which $\ell$ does @prop:turm-two-symbols use, and how many steps of $M_2$ can one step of $M$ cost?
3. Evaluate the bound @eq:turm-square-bound for $k = 2$, $n = 8$ and $t = 28$, the run of Pal2 on $0^8$, and compare it with the $651$ steps that the package counts.
:::
