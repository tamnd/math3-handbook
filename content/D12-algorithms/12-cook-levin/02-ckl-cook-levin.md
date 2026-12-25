---
title: The Cook-Levin theorem
---

## The tableau of a run

Let $A$ be a problem in NP, with a verifier $V$ and a polynomial $p$ as in @def:npc-verifier. The goal is a reduction from $A$ to CNF-SAT: for each instance $x$ of $A$, a formula $\varphi_x$ that is satisfiable exactly when some certificate $y$ makes $V$ accept. The formula describes a whole run of $V$, step by step. Its variables say which symbol each cell of the tape holds at each step. Its clauses say that the run starts on $x$ and a certificate, follows the rules of $V$, and accepts.

By Chapter 11 (@exr:npc-one-tape), a verifier can be a one-tape Turing machine (@def:npc-turing-machine), and it is one in this section. Its tape starts with $x$, a new separator symbol $\#$ and $y$, and $V$ halts within $q(n)$ steps for a polynomial $q$, where $n = |x|$ and $|y| \le p(n)$. A configuration of $V$ is written as a row of symbols: each cell holds its tape symbol, and the cell under the head holds the pair $(r, a)$ of the state $r$ and the symbol $a$. The rows use the alphabet $S = \Gamma \cup (Q \times \Gamma)$.

::: definition def:ckl-tableau (Tableau)
Let $M$ be a one-tape Turing machine, $w$ an input and $T \ge |w|$ the number of steps. The **tableau** of $M$ on $w$ for $T$ steps is the table with rows $0, \dots, T$ and cells $0, \dots, T$ in each row. Row $i$ is the configuration of $M$ after $i$ steps, or the last configuration if $M$ halts after fewer than $i$ steps.
:::

::: lean def:ckl-tableau
:::

In $T$ steps the head moves at most $T$ cells from cell 0, so $T + 1$ cells hold the whole run. A halted machine repeats its last row, and so the tableau has exactly $T + 1$ rows. The run accepts within $T$ steps if and only if row $T$ holds the state $q_{\mathrm{acc}}$. @fig:ckl-tableau shows the tableau of a machine that accepts the strings with an odd number of ones, on the input 10.

::: figure fig:ckl-tableau {fig=d12-ckl-tableau width=0.8}
The tableau of a machine with states even, odd and yes on the input 10, for $T = 3$ steps. Each row is a configuration, and the cell under the head holds the state. One window is marked: the three cells above a cell fix that cell.
:::

## Windows

One step changes the tape only near the head. So each cell of row $i + 1$ depends only on the three cells above it in row $i$.

::: definition def:ckl-window (Window)
For a cell $j$ of row $i + 1$, the **window** is the cells $j - 1$, $j$, $j + 1$ of row $i$, with contents $a$, $b$, $c$, together with cell $j$ of row $i + 1$. A cell outside $0, \dots, T$ is left out. The window is legal if cell $j$ of row $i + 1$ holds $\nu(a, b, c)$, where $\nu$ is the following rule:

1. if $b = (r, s)$ with $r$ a halting state, then $\nu = b$;
2. if $b = (r, s)$ and $\delta(r, s) = (r', s', D)$, then $\nu = (r', s')$ when the head cannot move, at cell 0 with $D = \mathrm{L}$; otherwise $\nu = s'$;
3. if $b$ is a tape symbol, $\nu = (r', b)$ when the head moves into cell $j$, which means $a = (r, s)$ with $\delta(r, s)$ moving right, or $c = (r, s)$ with $\delta(r, s)$ moving left; otherwise $\nu = b$.
:::

::: lean def:ckl-window
:::

::: lemma lem:ckl-windows (Windows fix the next row) {lean="none: the proof checks each window against the step of the machine, and it is long"}
Let row $i$ be a configuration of $M$ with the head at a cell $h \le T - 1$. A row of $T + 1$ symbols is the successor configuration of row $i$ if and only if all its windows with row $i$ are legal.
:::

::: proof
Each window fixes the lower cell as a function of the row above, so at most one row has all windows legal. It remains to show that the successor $R'$ of row $i$ has all windows legal. A step with the head at $h$ writes a new symbol at $h$, and moves the head to $h - 1$ or $h + 1$, or keeps it at $h = 0$. Cells other than $h$ and the new place of the head keep their symbols. Take a cell $j$. If $j = h$, case 1 or 2 of the rule gives the cell of $R'$. If the head moves from $h$ into $j$, then $h = j - 1$ or $h = j + 1$, so $a$ or $c$ holds the head, and case 3 gives $(r', b)$. Row $i$ has one head, so the two parts of case 3 do not both apply. In all other cases $b$ is a tape symbol, no neighbour sends the head into $j$, and $\nu = b$ is the cell of $R'$. Since $h \le T - 1$, the head never leaves the cells $0, \dots, T$.
:::

@fig:ckl-windows shows legal and illegal windows for one rule. The rule $\nu$ depends only on $\delta$, so it is a fixed table of $|S|^3$ entries, and its size does not depend on $x$.

::: figure fig:ckl-windows {fig=d12-ckl-windows width=0.95}
Windows for the rule $\delta(\text{odd}, 0) = (\text{odd}, 0, \mathrm{R})$. The two windows on the left are legal: the head enters the blank cell, and the cell that it leaves keeps the 0. The two on the right are illegal: the head is lost, and a symbol changes with no head near it.
:::

In the Go package the function `next` computes $\nu(a, b, c)$ from the rules of the machine, with missing cells passed as `nil`.

## The theorem

::: theorem thm:ckl-cook-levin (Cook-Levin) {lean="none: the proof needs the lemma that the windows fix the next row, which this library has not stated yet"}
CNF-SAT is NP-complete.
:::

::: proof
CNF-SAT is in NP by @prop:ckl-sat-in-np. Let $A \in \mathrm{NP}$ with $V$, $p$ and $q$ as above, and let $x$ be an instance with $n = |x|$. Let $T$ be the larger of $q(n)$ and $n + 1 + p(n)$, so that $T$ is a polynomial in $n$. For each row $i$, cell $j$ and symbol $s \in S$, the formula $\varphi_x$ has a variable $z_{i,j,s}$, meant to say that cell $j$ of row $i$ holds $s$. Its clauses are in four groups.

1. Cells. For each $i$ and $j$, the clause $\bigvee_{s} z_{i,j,s}$ and the clauses $(\neg z_{i,j,s} \vee \neg z_{i,j,s'})$ for $s \ne s'$. So each cell holds exactly one symbol.
2. Start. Unit clauses fix cells $0, \dots, n$ to the start configuration on $x\#$, with the pair $(q_0, \cdot)$ in cell 0. The $p(n)$ free cells after $\#$ each hold $0$, $1$ or $\sqcup$, and the clause $(\neg z_{0,j,\sqcup} \vee z_{0,j+1,\sqcup})$ forbids a bit after a blank. All other cells hold $\sqcup$.
3. Moves. For each $i < T$, each cell $j$ and each triple $a, b, c$ with at most one head, the clause $(\neg z_{i,j-1,a} \vee \neg z_{i,j,b} \vee \neg z_{i,j+1,c} \vee z_{i+1,j,\nu(a,b,c)})$, with the literals for missing cells left out. It says that the window at cell $j$ of row $i + 1$ is legal.
4. Accept. The clause $\bigvee_{j,a} z_{T,j,(q_{\mathrm{acc}},a)}$.

The alphabet $S$ is fixed by $V$, so $\varphi_x$ has $O(T^2)$ variables and $O(T^2)$ clauses, each with $O(1)$ literals or, in groups 1 and 4, $O(T)$ literals. Loops over $i$, $j$ and the symbols write it in time polynomial in $n$.

Suppose that $V$ accepts $x\#y$ for some $y$ with $|y| \le p(n)$. Give each variable its value in the tableau of $V$ on $x\#y$ for $T$ steps. Groups 1 and 2 hold for this table. Group 3 holds by @lem:ckl-windows, since the head stays at a cell $\le i$ in row $i$. Group 4 holds because $V$ accepts within $q(n) \le T$ steps. So $\varphi_x$ is satisfiable.

Conversely, let an assignment satisfy $\varphi_x$. By group 1 it fills each cell with one symbol. By group 2, row 0 is the start configuration on $x\#y$, where $y$ is the string of bits before the first blank of the free cells. By group 3 and @lem:ckl-windows, row $i$ is the configuration of $V$ after $i$ steps, for $i = 1, \dots, T$, by induction on $i$. By group 4, $V$ has accepted $x\#y$, so $x \in A$. Hence $x \in A$ if and only if $\varphi_x$ is satisfiable, and $A \le_p$ CNF-SAT.
:::

This result is the **Cook-Levin theorem**. Its proof uses nothing about $A$ but its verifier. This is the source of the theorem's strength: it turns the definition of NP into one concrete problem. The certificate appears as the free cells of row 0. The formula says "some way to fill these cells leads to acceptance", and a satisfying assignment fills them.

The Go function `NewTableau` writes $\varphi_x$ for a machine, an input, the number of free cells and $T$. It takes certificates of one fixed length, so its free cells hold bits only. The tests build the formula for two machines and all inputs of length at most 3, and check with `DPLL` that it is satisfiable exactly when the machine accepts within $T$ steps. For the parity machine on the input 1, the formula has 1,984 clauses for $T = 2$, 7,516 for $T = 4$ and 29,548 for $T = 8$. The number grows by about four when $T$ doubles, as the bound $O(T^2)$ says. The construction is polynomial, but it is no way to decide a problem in practice.

::: check chk:ckl-cook-levin
1. How many rows and cells does the tableau of a verifier with $q(n) = n^2$ have for $n = 10$, if $p(n) = n$?
2. Why must the clauses of group 2 forbid a bit after a blank?
3. Which clause of $\varphi_x$ fails when $V$ rejects every certificate?
:::
