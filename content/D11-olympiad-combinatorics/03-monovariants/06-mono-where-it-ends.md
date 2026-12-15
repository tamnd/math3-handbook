---
title: Where it ends
---

A monovariant that stops falling tells us something about the states where it stays. If $f$ is a natural number that never rises, then $f$ is constant from some step on, and every later move keeps $f$ fixed. When we know which moves keep $f$ fixed, we know much about how the process ends. The last problem of the chapter uses this idea.

## The Bank of Oslo

::: example ex:mono-oslo (IMO 2022, Problem 1)
The Bank of Oslo issues coins of aluminium, A, and of bronze, B. Marianne has $n$ coins of each kind, in a row in any order. A chain is a run of neighbouring coins of the same kind. Fix $k$ with $1 \le k \le 2n$. She repeats this move: she takes the longest chain that contains the $k$-th coin from the left, and moves it, in the same order, to the left end of the row. Find all pairs $(n, k)$ such that, for every starting row, at some moment the leftmost $n$ coins are all of the same kind.
:::

This was Problem 1 at the olympiad held in Oslo [@imo2022]. The problem gives the example $n = 4$, $k = 4$, with the rows AABBBABA, BBBAAABA, AAABBBBA, BBBBAAAA, after which the row stays the same. @fig:mono-oslo shows a run with $n = 4$ and $k = 5$.

::: figure fig:mono-oslo {fig=d11-mono-oslo}
The move of the Bank of Oslo with $n = 4$ and $k = 5$. The triangle marks the fifth place. In each row the outlined chain contains the fifth coin, and it moves to the left end to give the next row. The number of chains falls from 6 to 5, 4 and 2, and the last row has four coins A on the left.
:::

Split the row into its blocks, the longest chains, so that neighbouring blocks have different kinds. Each move takes a whole block to the front. The leftmost $n$ coins are all of one kind exactly when the first block holds all $n$ coins of its kind, that is, when the row has 2 blocks. So we watch the number of blocks, $c$.

## The number of blocks never rises

The blocks alternate in kind, so the first and the last block have the same kind exactly when $c$ is odd. A move takes the block $X$ that holds the $k$-th coin to the front. There are three cases.

- $X$ is the first block. Nothing changes, and nothing will ever change, since the $k$-th coin stays in the first block.
- $X$ lies strictly between the first and the last block. Its two neighbours have the same kind, and when $X$ leaves they join: $c$ falls by 2. At the front, $X$ joins the old first block if the two have the same kind; otherwise $X$ is a new block. So $c$ falls by 1 or 2.
- $X$ is the last block, and $c \ge 2$. Its removal lowers $c$ by 1, and no blocks join. At the front, $X$ joins the old first block exactly when the two have the same kind, that is, when $c$ is odd. So $c$ falls by 1 when $c$ is odd and stays the same when $c$ is even.

In every case $c$ never rises, so $c$ is a monovariant. It is a natural number, so from some move on it stays constant. Then each later move either takes the first block, and the row never changes again, or takes the last block while $c$ is even. In the second case the move puts the last block in front and shifts the others one place to the right, so it turns the order of the blocks round by one step.

## The answer

::: proposition prop:mono-oslo (The coins of the Bank of Oslo)
For every starting row the leftmost $n$ coins are at some moment all of one kind if and only if $n \le k \le \lceil 3n/2 \rceil$.
:::

::: proof
First let $n \le k \le \lceil 3n/2 \rceil$. From some move on, $c$ stays constant. If $c = 2$ we are done, so suppose $c \ge 3$ for ever, and look at the moves after $c$ has become constant.

Suppose some move takes the first block. Then the first block contains the $k$-th coin, so it has at least $k \ge n$ coins. It holds all $n$ coins of its kind, and the row has 2 blocks, against $c \ge 3$.

So every move takes the last block, and $c$ is even, so $c \ge 4$. The move turns the order of the blocks round by one step, so within $c$ moves every block is the last block once. The last block always contains the $k$-th coin, so it reaches from place $k$ or earlier to place $2n$, and it has at least $2n - k + 1$ coins. So every block has at least $2n - k + 1$ coins. At least two blocks are made of A, since $c \ge 4$, and there are only $n$ coins A. Hence $2(2n - k + 1) \le n$, that is, $k \ge \frac{3n}{2} + 1$. This is more than $\lceil 3n/2 \rceil$, against our choice of $k$. So $c = 2$ at some moment.

Now let $k < n$. Start with $\mathrm{A}^{n-1}\mathrm{B}^n\mathrm{A}$, that is, $n - 1$ coins A, then $n$ coins B, then one coin A. The $k$-th coin lies in the first block, so the row never changes, and its leftmost $n$ coins are $n - 1$ coins A and one coin B.

Last, let $k > \lceil 3n/2 \rceil$, so that $n \ge 2$. Write $p = \lceil n/2 \rceil$ and $q = \lfloor n/2 \rfloor$, so that $p + q = n$ and $q \ge 1$. Start with $\mathrm{A}^p \mathrm{B}^p \mathrm{A}^q \mathrm{B}^q$. The last block has $q$ coins and fills the places from $2n - q + 1 = \lceil 3n/2 \rceil + 1$ to $2n$, so it holds the $k$-th coin. The move gives $\mathrm{B}^q \mathrm{A}^p \mathrm{B}^p \mathrm{A}^q$, again with a last block of $q$ coins. The next move gives $\mathrm{A}^q \mathrm{B}^q \mathrm{A}^p \mathrm{B}^p$, whose last block has $p \ge q$ coins and so also holds the $k$-th coin. The rows go round in a cycle of four rows, or of two when $p = q$, each with 4 blocks, and the leftmost $n$ coins are never of one kind.
:::

For $n = 4$ the good values of $k$ are 4, 5 and 6. For $n = 5$ they are 5 to 8. A computer search over all starting rows confirms the answer for every $n$ up to 7. The upper bound $\lceil 3n/2 \rceil$ came out of the proof. The proof did not guess it; the case of a cycle of blocks forced it, and the cycle of rows in the last part shows that it is right.

## Reading the end of a process

The proof has a pattern that works in many problems. A monovariant $c$ stays constant from some step on. Then every later move keeps $c$ fixed, so it belongs to a small set of moves, here "take the first block" and "take the last block when $c$ is even". These moves are simple enough to follow for ever, and they give the shape of the row at the end. Then we compare that shape with the numbers of the problem, and either it is the goal or it breaks a count.

The monovariant does not need to fall at every step for this. It needs only to stop falling, and it must, since a natural number that never rises falls only finitely often. This is a weaker use of @thm:mono-stops: the process may go on for ever, but its monovariant settles down.

::: check chk:mono-where-it-ends
1. Run the process from ABABBABA with $n = 4$ and $k = 5$, and record the number of blocks after each move.
2. With $n = 4$ and $k = 7$, check that the row AABBAABB comes back after two moves. With $n = 5$ and $k = 9$, run the process from AAABBBAABB until a row comes back.
3. Explain why a move of the middle case can lower $c$ by 2 but never by 3.
:::
