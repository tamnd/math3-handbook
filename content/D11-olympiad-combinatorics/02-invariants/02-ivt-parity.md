---
title: Parity
---

The simplest invariant is a parity: a count or a sum taken modulo 2. A move that changes a count by an even amount keeps its parity, and many moves do that without being designed to.

## Cups on a table

Seven cups stand upside down on a table. A move turns over exactly two of the cups. Can all seven cups stand upright after some moves?

Let $u$ be the number of upright cups. A move turns two cups. If both were upright, $u$ falls by 2; if both were upside down, $u$ grows by 2; if one was each way, $u$ stays the same. So $u$ modulo 2 is an invariant. At the start $u = 0$, and at the target $u = 7$, which is odd. By @prop:ivt-unreachable, the target cannot be reached.

Change the move: now it turns over exactly three cups. Then $u$ changes by $-3$, $-1$, $1$ or $3$, and its parity changes at every move, so parity is no longer an invariant. In fact the target can now be reached. Number the cups 1 to 7 and turn over the cups $\{1, 2, 3\}$, then $\{1, 4, 5\}$, then $\{1, 6, 7\}$. Cup 1 is turned three times and every other cup once, so every cup is turned an odd number of times and ends upright.

This is the pattern of the chapter. A suitable invariant proves that a target cannot be reached; when no invariant forbids the target, we look for the moves.

## The handshake lemma as an invariant

The handshake lemma of D1, @thm:handshake, says that the degrees of a graph add up to twice the number of edges. One of its consequences, @thm:odd-degree-even, says that every graph has an even number of vertices of odd [[vertex-degree|degree]]. Here is a proof by an invariant.

Build the graph from its vertices with no edges, and add the edges one at a time. Let $q$ be the number of vertices of odd degree. At the start $q = 0$. Adding an edge $uv$ raises the degrees of $u$ and $v$ by 1 and does not change the other degrees. Each of $u$ and $v$ goes from odd to even or from even to odd, so $q$ changes by $-2$, $0$ or $+2$. The parity of $q$ is an invariant of the process "add an edge", so $q$ is even for every graph.

The proof replaces a count by a process that builds the object one step at a time. The same trick works for many statements about finite objects: build the object, and watch a quantity during the building.

## Lamps in a row

Ten lamps stand in a row, numbered 1 to 10, and all of them are off. A move picks three neighbouring lamps, $k$, $k + 1$ and $k + 2$, and switches each of them: a lamp that is on goes off, and a lamp that is off goes on. Can we reach the state in which lamp 1 is on and all the others are off?

The number of lamps that are on changes by an odd amount at each move, so its parity is not an invariant. Look closer at the three lamps of a move. Their numbers $k$, $k + 1$, $k + 2$ leave the three remainders 0, 1 and 2 on division by 3, one each. So sort the lamps into three [[residue-class|residue classes]] modulo 3, as the shades in @fig:ivt-lamps do. Let $c_0$, $c_1$ and $c_2$ be the numbers of lamps that are on in the three classes.

::: figure fig:ivt-lamps {fig=d11-ivt-lamps}
Ten lamps, shaded by the remainder of their number on division by 3. A filled circle is a lamp that is on. The move switches the lamps 4, 5 and 6, one lamp of each shade, so each of the three counts of lit lamps changes by 1.
:::

A move switches one lamp of each class, so each of $c_0$, $c_1$, $c_2$ changes by $\pm 1$. All three parities change together, and the parities of $c_0 + c_1$ and $c_1 + c_2$ do not change.

::: proposition prop:ivt-lamps (Lamps switched in threes)
In a row of $n \ge 3$ lamps, numbered 1 to $n$, let a move switch three neighbouring lamps. Then $c_0 + c_1$ and $c_1 + c_2$ modulo 2 are invariants. In particular, if all lamps are off at the start, no sequence of moves ends with exactly one lamp on.
:::

::: proof
The first claim was shown above. At the start all three counts are 0. With exactly one lamp on, one count is 1 and the others are 0, and then $c_0 + c_1$ or $c_1 + c_2$ is odd, whichever pair contains the class of the lit lamp. By @prop:ivt-unreachable that state cannot be reached.
:::

::: lean prop:ivt-lamps
:::

The invariant is a pair of parities, not one number. This is common: when one parity fails, a few parities of parts of the state may work together. Section 6 shows that this pair tells the whole story: every state of the row with both sums even can be reached.

::: check chk:ivt-parity
1. A knight starts on a square of a chessboard and makes 25 moves. Can it be back on its first square?
2. With eight cups upside down and a move that turns over three cups, show that the number of moves to make all cups upright must be even. Then find four moves that do it.
3. In a row of 5 lamps, all off, with the moves of @prop:ivt-lamps, can you reach the state with the lamps 1 and 5 on and the others off?
:::
