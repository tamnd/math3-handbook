---
title: Positions and winning
---

A game in this chapter has two players, who move in turn. Both players see the whole position, and no dice or cards decide anything. We first make this precise, and then we find out which positions are won.

## Games and positions

::: definition def:cgt-impartial (Combinatorial game, impartial game)
A **combinatorial game** has a set of positions and a start position. For each position there is a set of positions that a move can reach, the options of the position. Two players move in turn from the start, and each move goes from the current position to one of its options. We ask that the game be finite: there are finitely many positions, and no play visits a position twice. A position with no option is a terminal position.

The game is an **impartial game** when both players have the same options at each position. It is played under the **normal play** rule when the player who cannot move, at a terminal position, loses.
:::

::: lean def:cgt-impartial
:::

A game in this sense is a [[state-graph|state graph]], as in @def:ivt-state-graph, with an arrow from each position to each of its options. The condition that no play visits a position twice says that the arrows form no cycle. So every play ends, and its length is at most the number of positions.

The heap of @fig:cgt-opening is an impartial game. Its positions are the heaps $0, 1, \dots, n$, the options of $k$ are $k - 1$ and $k - 2$ when they are at least 0, and the only terminal position is 0. In chess and in tic-tac-toe the two players have different pieces, so these games are not impartial. They are partisan games. Most of the theory in this chapter is about impartial games under normal play, but Sections 2 and 3 also treat some partisan games.

Since both players have the same moves in an impartial game, the outcome of a position depends only on whether the player to move or the other player wins it.

::: definition def:cgt-p-position (P-position and N-position)
Let $x$ be a position of an impartial game under normal play. Then $x$ is a **P-position** if the previous player, the one who moved last, can force a win from $x$. It is an **N-position** if the next player, the one who must move now, can force a win from $x$.
:::

::: lean def:cgt-p-position
:::

To force a win means to have a strategy: a rule that chooses a move at each turn, such that every play that follows the rule ends with a win, whatever the other player does. The definition does not say that each position is one of the two kinds. The next theorem proves this.

## Labelling from the end

::: theorem thm:cgt-zermelo (Every position has a winner)
In a finite impartial game under normal play, each position is either a P-position or an N-position, and not both. A position is a P-position exactly when each of its options is an N-position. In particular, every terminal position is a P-position.
:::

::: proof
For a position $x$ let $r(x)$ be the length of the longest play that starts at $x$. It is finite, since no play visits a position twice. Each option $y$ of $x$ has $r(y) < r(x)$, because a play from $y$ with one more move in front is a play from $x$. We use strong induction on $r(x)$.

If $r(x) = 0$, then $x$ is terminal. The player to move loses at once, so $x$ is a P-position, and it is not an N-position.

Let $r(x) \ge 1$. By induction each option of $x$ is a P-position or an N-position, and not both. Suppose some option $y$ is a P-position. Then the player to move goes to $y$, and from then on plays the strategy that wins $y$ for the previous player. This wins, so $x$ is an N-position. The other player has no strategy that wins $x$, since that strategy would have to beat every move, the move to $y$ as well.

Suppose instead that every option of $x$ is an N-position. Whatever move the player to move makes, the other player is then the next player at an N-position, and has a winning strategy there. So $x$ is a P-position, and as before it is not an N-position.
:::

::: lean thm:cgt-zermelo
:::

The proof is an algorithm. Label the terminal positions P. Then label a position N as soon as one of its options has the label P, and label it P as soon as all its options have the label N. The positions with the smallest $r(x)$ get their labels first. In @fig:cgt-opening the labels go up the tree from the leaves.

A winning strategy also comes out of the proof. From an N-position, move to a P-position. The other player then moves to an N-position, since every option of a P-position is an N-position, and you move again to a P-position. The play ends at a terminal position, which is a P-position, and the player who reaches it with the last move wins.

E. Zermelo wrote about chess in 1913, a partisan game that can end in a draw [@zermelo1913]. Books often state his result as a theorem of this kind, though his paper asked other questions [@schwalbe2001]. The same induction proves it. Take a finite game with two players, full information and no chance, where a play can end with a win for either player or a draw. Then exactly one of three things holds: the first player can force a win, the second player can force a win, or each player can force at least a draw. We use this form for tic-tac-toe and for Hex in Section 3.

## Subtraction games

Let $S$ be a set of positive integers. In the subtraction game with the set $S$, the position is a heap of stones, and a move takes $s$ stones for some $s$ in $S$. The player who cannot move loses. The game of @fig:cgt-opening is the subtraction game with $S = \{1, 2\}$.

::: example ex:cgt-take-one-two (Take one or two)
In the subtraction game with $S = \{1, 2\}$, a heap of $n$ stones is a P-position exactly when $3$ divides $n$.

We check the condition of @thm:cgt-zermelo for the set $P = \{0, 3, 6, \dots\}$. The heap 0 is in $P$. From a heap $3m$ with $m \ge 1$, the moves lead to $3m - 1$ and $3m - 2$, which are not in $P$. From a heap $3m + 1$, the move that takes one stone leads to $3m$, in $P$. From a heap $3m + 2$, taking two stones leads to $3m$. So each position outside $P$ has an option in $P$, and the options of positions in $P$ lie outside $P$. By strong induction on $n$, the P-positions are exactly the positions in $P$.
:::

The proof in the example has a form that we use again and again. To prove that a set $P$ of positions is the set of P-positions, it is enough to check two things:

1. no move leads from a position of $P$ to a position of $P$;
2. from each position outside $P$, some move leads into $P$.

The terminal positions then lie in $P$ by the second condition, since they have no move. An induction on $r(x)$ as in the proof of @thm:cgt-zermelo shows that $P$ is exactly the set of P-positions.

::: example ex:cgt-one-three-four (Take one, three or four)
In the subtraction game with $S = \{1, 3, 4\}$, a heap of $n$ stones is a P-position exactly when $n$ leaves the remainder 0 or 2 on division by 7.

Let $P$ be the set of these heaps. For the first condition, take $n$ in $P$ and $s$ in $S$. The remainders of $n - s$ for $n \equiv 0$ are $6, 4, 3$, and for $n \equiv 2$ they are $1, 6, 5$, all modulo 7. None of them is 0 or 2. For the second condition, a heap with the remainder 1, 3, 4, 5 or 6 has a move into $P$. Take 1 from the remainders 1 and 3, take 4 from 4 and from 6, and take 3 from 5. These moves are legal, since the heap is at least as large as its remainder.
:::

@fig:cgt-subtraction shows the P-positions of this game on the left. Written in rows of 7, they fill two columns. A small set $S$ often gives such a period. Section 6 proves that every finite $S$ does. An infinite $S$ can give P-positions with no pattern. The right side of the figure shows the game of the next problem.

::: figure fig:cgt-subtraction {fig=d11-cgt-subtraction}
Left: the heaps 0 to 34 of the subtraction game with $S = \{1, 3, 4\}$, in rows of 7. The P-positions are shaded; they are the heaps with the remainder 0 or 2. Right: the heaps 0 to 71 of the game of @prop:cgt-prime-heap, where a move takes one less than a prime number of stones, in rows of 12. The P-positions up to 71 are 0, 3, 8, 11, 32, 35, 56, 59, 64 and 67.
:::

::: proposition prop:cgt-prime-heap (Putnam 2006, Problem A2)
Alice and Bob play a game in which they take turns removing stones from a heap that initially has $n$ stones. The number of stones removed at each turn must be one less than a prime number. The winner is the player who takes the last stone. Alice plays first. Prove that there are infinitely many $n$ such that Bob has a winning strategy. (For example, if $n = 17$, then Alice might take 6 leaving 11; then Bob might take 1 leaving 10; then Alice can take the remaining stones to win.)

This is Problem A2 of the Putnam competition of 2006 [@putnam2006].
:::

Bob wins from $n$ exactly when $n$ is a P-position of the subtraction game with $S = \{p - 1 : p \text{ prime}\} = \{1, 2, 4, 6, 10, 12, \dots\}$. We need infinitely many P-positions. Our list up to 71 has ten of them, but it shows no rule, so we argue by contradiction.

::: proof
Suppose that the set of P-positions is finite. It contains 0, so it has a largest element $M \ge 0$. Let
$$ n = (M + 2)! + M + 1 . $$
Then $n > M$, so $n$ is an N-position. By @thm:cgt-zermelo it has a P-position $b$ as an option, with $0 \le b \le M$. The move takes $n - b$ stones, so $n - b + 1$ is a prime. But
$$ n - b + 1 = (M + 2)! + (M + 2 - b) , $$
and $2 \le M + 2 - b \le M + 2$. So $M + 2 - b$ divides $(M + 2)!$, and it divides $n - b + 1$ as well. As $n - b + 1 > M + 2 - b \ge 2$, the number $n - b + 1$ is not a prime. This contradiction shows that there are infinitely many P-positions, and Bob wins from each of them.
:::

The proof finds no P-position. It shows only that beyond each $M$ there is a heap with no move to a heap of at most $M$ stones. The numbers $(M + 2)! + 2, \dots, (M + 2)! + M + 2$ are a run of $M + 1$ composite numbers, and the proof uses this run to block every move from $n$ to the set $\{0, \dots, M\}$.

::: check chk:cgt-positions
1. Is a heap of 15 stones a P-position or an N-position of the subtraction game with $S = \{1, 2\}$? Give a winning move if there is one.
2. In the subtraction game with $S = \{1, 3, 4\}$, find a winning move from 20 and from 26.
3. Why is every terminal position a P-position under normal play?
4. In the proof of @prop:cgt-prime-heap with $M = 3$, what is $n$, and which numbers of stones can a move from $n$ take if it is to reach a heap of at most 3?
:::
