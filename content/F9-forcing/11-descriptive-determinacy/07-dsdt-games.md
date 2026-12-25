---
title: Infinite games
---

We now make the words of Section 11.1 exact. Up to @thm:dsdt-gale-stewart the section works in ZF.

## Strategies

::: definition def:dsdt-strategy (Games and strategies)
Let $X$ be a nonempty set and $A \subseteq X^\omega$. In the **infinite game** $G_X(A)$ two players choose in turn elements of $X$: player I chooses $x_0$, player II chooses $x_1$, player I chooses $x_2$, and so on. The sequence $x = (x_0, x_1, x_2, \dots)$ is the *play*. Player I wins the play if $x \in A$, and II wins it if $x \notin A$. For $X = \omega$ we write $G(A)$.

A *strategy* of I is a function $\tau$ from the finite sequences of even length to $X$. A play *follows* $\tau$ if $x_{2k} = \tau(x \restriction 2k)$ for all $k$. A strategy of II is a function $\rho$ from the finite sequences of odd length to $X$, and a play follows $\rho$ if $x_{2k + 1} = \rho(x \restriction (2k + 1))$ for all $k$. A **winning strategy** is a strategy such that its player wins each play that follows it. The game is a **determined game** if one of the players has a winning strategy.
:::

In Chapters 4 to 9 the letter $G$ was a generic filter. From here on $G(A)$ is a game. Finite sequences are also called *positions*. A strategy looks only at the position, not at the future moves of the other player.

It is impossible that both players have a winning strategy: there is a play that follows both, and only one player wins it. So "I has no winning strategy" follows from "II has one". The converse is the question of determinacy.

Not every rule of a game must be written into $X$. If a move is forbidden, we let the player who makes the first forbidden move lose, and we put this into $A$.

## Open games

The set $X^\omega$ has the topology with the basic open sets $[p] = \{x : p \subseteq x\}$, as for $X = \omega$. Player I wins a game with an open set $A$ if she reaches a position $p$ with $[p] \subseteq A$. So each play that she wins is won after finitely many moves. This is enough to go backwards from the end, but the steps are now counted by ordinals.

::: theorem thm:dsdt-gale-stewart (Gale and Stewart)
Let $X$ be a set with a well-order, and let $A \subseteq X^\omega$ be open or closed. Then $G_X(A)$ is determined. This is a theorem of ZF.
:::

::: proof
Let $A$ be open. We define sets $W_\alpha$ of positions by recursion on the ordinals. Let $W_0$ be the set of the positions $p$ with $[p] \subseteq A$. For $\alpha > 0$ let $W_{< \alpha} = \bigcup_{\beta < \alpha} W_\beta$. A position $p$ is in $W_\alpha$ if

- $p \in W_{< \alpha}$, or
- I has the move in $p$, and $p^\frown m \in W_{< \alpha}$ for some $m \in X$, or
- II has the move in $p$, and $p^\frown m \in W_{< \alpha}$ for all $m \in X$.

Let $W = \bigcup_\alpha W_\alpha$. The *rank* of $p \in W$ is the least $\alpha$ with $p \in W_\alpha$.

*Case 1: $\emptyset \in W$.* Player I plays like this: in a position of $W$ with positive rank she makes the least move that leads to a smaller rank. Each move of II from a position in $W$ of positive rank leads to a smaller rank too. So the ranks decrease until the rank is $0$, after finitely many moves. Then the play is in $A$, whatever happens. So I has a winning strategy.

*Case 2: $\emptyset \notin W$.* If $p \notin W$ and I has the move, then all $p^\frown m$ are outside $W$. If $p \notin W$ and II has the move, then some $p^\frown m$ is outside $W$. Otherwise each $p^\frown m$ would have a rank, and $p$ would be in $W_\alpha$ for each $\alpha$ that is greater than all these ranks. So II always makes the least move that stays outside $W$. Let $x$ be such a play, and suppose that $x \in A$. As $A$ is open, $[x \restriction n] \subseteq A$ for some $n$, so $x \restriction n \in W_0$. This is a contradiction. So II has a winning strategy.

*Closed sets.* If $A$ is closed, then II plays for an open set. We exchange the players in the proof.
:::

This is the **Gale-Stewart theorem**. The well-order of $X$ picks the least good move, so we need no axiom of choice.

::: example ex:dsdt-open-ranks (An open game with infinite ranks)
Player I makes a first move that has no meaning. Then II names a number $n$. Player I wins if each of her next $n$ moves is $1$. She can do this, whatever II does. What are the ranks?

Let $r_k$ be the rank of a position in which I has the move and still must write $k$ ones. Then $r_0 = 0$ and $r_1 = 1$. For $k \ge 2$ she writes a one, then II makes any move, and then she needs $k - 1$ ones. So $r_k = r_{k - 1} + 2$, and $r_k = 2k - 1$ for $k \ge 1$. In the position before II names $n$, all numbers $r_n$ must be smaller than the rank, and the rank is $\omega$. So the rank of the empty position is $\omega + 1$.

The rank $\omega$ says: I will win after finitely many moves, but before II has spoken nobody knows how many.
:::

::: figure fig:dsdt-open-game {fig=f9-dsdt-open-game width=0.95}
The ranks in @ex:dsdt-open-ranks. A circle is a position in which I has the move, and a square is one in which II has the move. Each good move of I and each move of II lowers the rank. From $\omega$ the move of II leads to one of infinitely many finite ranks.
:::

## Finite games as a program

If each play has length $n$ and there are finitely many moves, no ordinals are needed. The recursion goes down to the end of the play and comes back with the winner.

::: algorithm alg:dsdt-finite-game (Winner by backward induction)
*Input:* a length $n$, a number $k$ of possible moves, a set of winning plays for I, and a position $p$. *Output:* the player who can force a win from $p$.

1. If $p$ has length $n$, look if I wins this play, and stop.
2. Let $P$ be the player who has the move. For each move $m < k$ find the winner from $p^\frown m$ by this algorithm. If it is $P$, the answer is $P$, and we stop.
3. The answer is the other player.
:::

```go file=examples/F9/games/games.go region=winner
if len(p) == g.N {
    if g.Win(p) {
        return I
    }
    return II
}
mover := Player(len(p) % 2)
for m := 0; m < g.K; m++ {
    if g.Winner(append(p, m)) == mover {
        return mover
    }
}
return 1 - mover
```

The type `Game` has the length `N`, the number `K` of moves and the function `Win`. The call `append(p, m)` makes the position after the move. The first player who finds a winning move ends the loop. A strategy comes from the same recursion: play the first move that leads to a position that you win. The opening game with five bits has $63$ positions, and $30$ of them are won by I. The tests of the package `examples/F9/games` check the table of @ex:dsdt-table, and they let the strategy play against each possible line of the other player.

## A game that is not determined

::: proposition prop:dsdt-undetermined (Choice gives an undetermined game)
Assume the axiom of choice. Then there is a set $A \subseteq \mathcal{N}$ such that $G(A)$ is not determined.
:::

::: proof
A strategy is a function from a countable set to $\omega$. So each player has $2^{\aleph_0}$ strategies. Let $(\tau_\alpha)$ and $(\rho_\alpha)$ for $\alpha < 2^{\aleph_0}$ be lists of the strategies of I and of II. For a given strategy of one player, the moves of the other player are free, and different moves give different plays. So $2^{\aleph_0}$ plays follow each strategy.

By recursion on $\alpha$ we choose two plays. Let $a_\alpha$ be a play that follows $\tau_\alpha$ and is different from all $b_\beta$ with $\beta < \alpha$. Let $b_\alpha$ be a play that follows $\rho_\alpha$ and is different from all $a_\beta$ with $\beta \le \alpha$. This is possible, since we must avoid fewer than $2^{\aleph_0}$ plays. Let $A = \{b_\alpha : \alpha < 2^{\aleph_0}\}$. No $a_\alpha$ is in $A$.

So the strategy $\tau_\alpha$ is not winning, since I loses the play $a_\alpha$. The strategy $\rho_\alpha$ is not winning, since II loses the play $b_\alpha$. These are all strategies.
:::

The set $A$ comes from a list of all strategies and from many choices. We do not get a definition of it. If $\mathbf{V} = \mathbf{L}$, the order $<_{\mathbf{L}}$ makes the choices, and then a set $A$ of a low projective level is enough. Without such an assumption, how complicated must $A$ be?

::: check chk:dsdt-games
1. Player I wins if $x_1 = x_0 + 1$. What is the rank of the empty position? Who wins?
2. Let $A \subseteq \mathcal{N}$ be a set with one element. Which player wins $G(A)$? Give the strategy.
3. In which step of the proof of @thm:dsdt-gale-stewart do we use that $A$ is open? What goes wrong in this step for the set of the sequences with infinitely many ones?
4. Two players play a game in which each play ends after finitely many moves, but there is no bound for the length. There is no draw. Does one of them have a winning strategy?
:::
