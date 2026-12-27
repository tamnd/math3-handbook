---
title: What stays the same
---

Write the numbers $1, 2, \dots, 10$ on a board. A move erases two of the numbers, say $a$ and $b$, and writes $\lvert a - b \rvert$ in their place. Each move leaves one number fewer, so after nine moves one number is left. Can that number be 8?

Before you read on, try a few games, as in @fig:ivt-board. The last number changes from game to game, and we do not yet know which values are possible. But one thing does not change. The sum of the board falls at each move, and it falls by an even number: the move removes $a + b$ and adds $\lvert a - b \rvert$, and
$$ a + b - \lvert a - b \rvert = 2 \min(a, b) . $$
So the parity of the sum never changes. At the start the sum is $1 + 2 + \dots + 10 = 55$, which is odd. At the end the sum is the last number, so the last number is odd, and it cannot be 8.

::: figure fig:ivt-board {fig=d11-ivt-board}
One game on the numbers 1 to 10. Each row is the board after one more move, and the two shaded numbers are erased by the next move. The sum falls from 55 to 35, and it stays odd.
:::

The argument did not follow any particular game. It found a quantity that no move changes, and compared its value at the start with its value at the target. This chapter is about such quantities.

## States, moves and the state graph

A puzzle or a game with one player has positions and rules for going from one position to another. We describe it in a uniform way.

::: definition def:ivt-state-graph (State graph)
A process is a set $S$ of states together with a set of moves: each move takes a state $s$ to a state $t$. The **state graph** of the process is the directed graph with vertex set $S$ and an edge from $s$ to $t$ for each move from $s$ to $t$. A state $t$ is reachable from $s$ if a finite sequence of moves, possibly empty, takes $s$ to $t$, that is, if the state graph has a directed [[walk|walk]] from $s$ to $t$.
:::

::: lean def:ivt-state-graph
:::

In the board game the states are the lists of numbers that can stand on the board, in any order, and a move is one erasure. In the fifteen puzzle the states are the arrangements of the tiles and the empty cell.

Often each move can be undone by another move. In the fifteen puzzle we slide the tile back. Then every edge of the state graph has a reverse edge, and we may read the graph as an undirected graph. The states reachable from $s$ are then the [[connected-component|connected component]] of $s$, and being reachable is an [[equivalence-relation|equivalence relation]]. The board game cannot be undone, since each move makes the board shorter.

::: definition def:ivt-invariant (Invariant of a process)
A function $f$ on the set of states of a process is an **invariant of a process** if $f(t) = f(s)$ for every move from a state $s$ to a state $t$.
:::

::: lean def:ivt-invariant
:::

The values of $f$ can be numbers, residues, pairs of residues or anything else. The definition asks for one thing only: no single move changes $f$.

::: proposition prop:ivt-unreachable (The invariant test)
Let $f$ be an invariant of a process. If $t$ is reachable from $s$, then $f(t) = f(s)$. So if $f(t) \ne f(s)$, then $t$ cannot be reached from $s$.
:::

::: proof
Let $s = s_0, s_1, \dots, s_k = t$ be the states along a sequence of moves from $s$ to $t$. We show $f(s_i) = f(s)$ by [[proof-by-induction|induction]] on $i$. For $i = 0$ it holds since $s_0 = s$. If $f(s_i) = f(s)$, then $f(s_{i+1}) = f(s_i) = f(s)$, since a move takes $s_i$ to $s_{i+1}$. For $i = k$ we get $f(t) = f(s)$.
:::

::: lean prop:ivt-unreachable
:::

The proof is the proof that a [[loop-invariant|loop invariant]] holds when the loop stops, as in D1 Chapter 16: think of a program whose loop makes one move per pass.

For a small process we can draw the whole state graph. Put three coins on a table, and let a move turn over any two of them. The eight states are the strings of H and T, and @fig:ivt-state-graph shows the graph. A move changes the number of heads by $-2$, $0$ or $+2$, so the parity of the number of heads is an invariant. It splits the states into two groups of four, and the picture shows that inside each group every state can reach every other.

::: figure fig:ivt-state-graph {fig=d11-ivt-state-graph}
The state graph of three coins when a move turns over two of them. Each state has three neighbours. The graph falls into two components, the states with an even number of heads (left) and those with an odd number (right).
:::

## How to look for an invariant

There is no rule that produces an invariant, but there are good places to look. Write down what one move does to the state, in symbols, and ask what it does not change. The candidates of this chapter are the following.

- A sum or a count, taken modulo 2: Section 2.
- A sum, a count or a weighted sum, taken modulo some $n$: Section 3.
- A sum of squares, a product or another symmetric expression in the numbers of the state: Section 4.
- The parity of a permutation: Section 5.

Often the first candidate fails, and the way it fails points to the next one. On the board, the sum itself changes, but only by even amounts, and that led to the sum modulo 2.

An invariant can prove only that something cannot happen. It never proves that something can happen: two states with the same value may still lie in different components. Section 6 comes back to this.

::: check chk:ivt-what-stays
1. On the board $1, 2, \dots, 10$, let a move erase $a$ and $b$ and write $a + b$ instead. What is the last number, and why?
2. Draw the state graph of two coins when a move turns over one coin. Then draw it when a move turns over both coins. How many components does each graph have?
3. Go back to the moves $a, b \mapsto \lvert a - b \rvert$. Show that the largest number on the board never grows. What does this say about the last number?
:::
