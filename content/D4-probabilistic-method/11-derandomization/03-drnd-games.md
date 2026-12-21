---
title: The Erdős-Selfridge theorem
---

In a game the moves of the opponent are not random. Still, a conditional mean can guide a player. P. Erdős and J. Selfridge used it in 1973 to show that one player of a game wins by keeping a potential small [@erdosselfridge1973].

## Maker-Breaker games

::: definition def:drnd-maker-breaker (Maker-Breaker game)
Let $V$ be a finite set of points, and let $\mathcal{F}$ be a family of subsets of $V$, the winning sets. In the **Maker-Breaker game** on $(V, \mathcal{F})$, two players, Maker and Breaker, take turns, and Maker moves first. In each move a player claims one point that no player has claimed yet. Maker wins if Maker claims all points of some winning set. Breaker wins if all points are claimed and Maker has no winning set.
:::

A game ends with a winner, since it has at most $\lvert V \rvert$ moves. Breaker wins exactly when Breaker owns a point of every winning set at the end. Breaker does not need a winning set of Breaker's own; this is the difference from tic-tac-toe. On the 3 by 3 board with the 8 lines as winning sets, Maker wins the Maker-Breaker game (@exr:drnd-tic-tac-toe). A *strategy* for a player is a rule that gives the next move for every position, and it wins if the player wins against every sequence of moves of the other player.

## The potential

Consider a position of the game. Call a winning set *dead* if Breaker owns one of its points, and *alive* otherwise. For an alive set $A$ let $f(A)$ be the number of its points that are still free. The potential of the position is
$$ \Phi = \sum_{A \text{ alive}} 2^{-f(A)} . $$ {#eq:drnd-potential}
It is a conditional mean. Suppose that each free point goes to Maker with probability $1/2$, independently. An alive set then becomes a winning set of Maker with probability $2^{-f(A)}$, and a dead set never does. So $\Phi$ is the mean number of winning sets of Maker after a random end of the game. A winning set of Maker is alive with $f(A) = 0$, so it adds 1 to $\Phi$.

For a free point $y$ let the weight $w(y)$ be the sum of $2^{-f(A)}$ over the alive sets $A$ that contain $y$. When Breaker claims $y$, these sets die, and $\Phi$ falls by $w(y)$. When Maker claims $x$, each alive set through $x$ loses a free point, and its term doubles, so $\Phi$ rises by $w(x)$.

::: algorithm alg:drnd-breaker (The strategy of Erdős and Selfridge)
1. at each move of Breaker, compute the weight $w(y)$ of each free point $y$
2. claim a free point with the largest weight
:::

::: theorem thm:drnd-erdos-selfridge (Erdős and Selfridge)
Let $\mathcal{F}$ be a family of winning sets on a finite set $V$ with
$$ \sum_{A \in \mathcal{F}} 2^{-\lvert A \rvert} < \frac12 . $$ {#eq:drnd-es-condition}
Then the strategy of @alg:drnd-breaker wins the Maker-Breaker game on $(V, \mathcal{F})$ for Breaker.
:::

::: proof
At the start all sets are alive with $f(A) = \lvert A \rvert$, so $\Phi_0 < 1/2$ by @eq:drnd-es-condition. Maker's first move claims some $x$, and $\Phi$ rises by $w(x) \le \Phi_0$, since $w(x)$ is a part of the sum $\Phi_0$. So after the first move $\Phi \le 2 \Phi_0 < 1$.

Now take a round of a move $y$ of Breaker and the next move $x$ of Maker, and let $w$ be the weights before the round. Breaker's move lowers $\Phi$ by $w(y)$. Let $w'(x)$ be the weight of $x$ after the move of Breaker. The alive sets through $x$ after that move are the alive sets through $x$ before it that miss $y$, with the same $f(A)$. So $w'(x) \le w(x) \le w(y)$, by the choice of $y$. Maker's move raises $\Phi$ by $w'(x)$. So the round changes $\Phi$ by $w'(x) - w(y) \le 0$. A last move of Breaker with no reply only lowers $\Phi$.

Hence $\Phi < 1$ after every move. If Maker owned a winning set $A$ at some time, then $A$ would be alive with $f(A) = 0$, and $\Phi \ge 2^0 = 1$. So Maker never owns a winning set, and Breaker wins.
:::

The proof is the method of conditional expectations in the form that minimizes, applied to the mean number of winning sets of Maker. Maker's moves may raise the mean, but the strategy makes each round lower it at least as much. The function `BreakerMove` keeps the weights as integers, multiplied by $2^L$ for the size $L$ of the largest winning set. Its main step reads:

```go file=examples/D4/derandom/derandom.go region=breaker
weight := make([]*big.Int, len(owner))
for y := range weight {
    weight[y] = new(big.Int)
}
for _, a := range sets {
    free, alive := 0, true
    for _, x := range a {
        alive = alive && owner[x] != Breaker
        if owner[x] == Free {
            free++
        }
    }
    if !alive || free == 0 {
        continue
    }
    w := new(big.Int).Lsh(big.NewInt(1), uint(maxLen-free))
    for _, x := range a {
        if owner[x] == Free {
            weight[x].Add(weight[x], w)
        }
    }
}
best := -1
for y, o := range owner {
    if o == Free && (best < 0 || weight[y].Cmp(weight[best]) > 0) {
        best = y
    }
}
```

The test plays 300 random boards with the sum of @eq:drnd-es-condition less than $1/2$, against a Maker who plays at random and against a Maker who claims the point of largest weight. Breaker never loses. The bound $1/2$ cannot be raised to "at most $1/2$". On three points $\{0, 1, 2\}$ with the winning sets $\{0, 1\}$ and $\{0, 2\}$ the sum is $1/2$, and Maker wins by claiming 0 first, since Breaker cannot block both sets. If Breaker moves first, the same proof works with $\Phi_0 < 1$ (@exr:drnd-breaker-first).

::: figure fig:drnd-game {fig=d4-drnd-game width=1}
The Maker-Breaker game on the 15 edges of $K_6$, with the edge sets of the 15 copies of $K_4$ as winning sets, so $\Phi_0 = 15/64$. Maker claims a point of largest weight, and Breaker plays @alg:drnd-breaker; ties go to the first edge in lexicographic order. (a) The end: the 8 edges of Maker solid, the 7 edges of Breaker dashed. (b) The potential after each move. It rises to $21/64$ after the first move of Maker and is 0 from move 8 on, when every $K_4$ holds an edge of Breaker.
:::

::: figure fig:drnd-potential {fig=d4-drnd-potential width=1}
The potential over a game of 40 moves on 40 points, with 120 random winning sets of 8 points each (seed 2026), so $\Phi_0 = 15/32$. Breaker plays @alg:drnd-breaker. Against a Maker who claims a point of largest weight, $\Phi$ peaks at $77/128 \approx 0.60$ after the first move and reaches 0 at move 22. Against a Maker who claims a random free point (seed 7), it peaks at $147/256 \approx 0.57$ and reaches 0 at move 18. After each round the potential is at most its value before.
:::

@fig:drnd-game and @fig:drnd-potential show the potential in two games. It goes up at each move of Maker and down at each move of Breaker, and after each round it is lower than before.

## The Ramsey game

Let the points be the $\binom{n}{2}$ edges of $K_n$, and let the winning sets be the edge sets of the copies of $K_k$. In this game Maker tries to claim all edges of a clique of size $k$. At the end Maker owns about half of the edges. By Chapter 3 the random graph $G(n, 1/2)$ has cliques of size near $2 \log_2 n$ (@thm:smm-clique-two-point). So a Maker who claimed a random half of the edges would hold a clique of about that size. Breaker can prevent it.

::: proposition prop:drnd-ramsey-game (The Ramsey game)
Let $n \ge 1$ and $k \ge 3$ be integers with $k \ge 2 \log_2 n$. In the Maker-Breaker game on the edges of $K_n$ whose winning sets are the copies of $K_k$, Breaker has a winning strategy.
:::

::: proof
There are $\binom{n}{k}$ winning sets of size $\binom{k}{2}$. By $\binom{n}{k} \le n^k / k!$ and $n \le 2^{k/2}$,
$$ \sum_{A} 2^{-\lvert A \rvert} = \binom{n}{k} 2^{-\binom{k}{2}} \le \frac{1}{k!} \big( n \, 2^{-(k-1)/2} \big)^k \le \frac{1}{k!} \big( 2^{1/2} \big)^k = \frac{2^{k/2}}{k!} . $$
Let $g(k) = 2^{k/2}/k!$. Then $g(3) = 2^{3/2}/6 \approx 0.471 < 1/2$, and $g(k+1)/g(k) = 2^{1/2}/(k + 1) < 1$. So $g(k) < 1/2$ for all $k \ge 3$, and @thm:drnd-erdos-selfridge applies.
:::

The game with $k = 3$ needs $n \le 2$, which has no triangle; the proposition becomes useful for large $k$. So in the Ramsey game Breaker holds Maker below cliques of size $2 \log_2 n$, the size a random half of the edges would give.

::: check chk:drnd-games
1. Compute $\Phi_0$ for the game on the edges of $K_5$ with the copies of $K_4$ as winning sets. Does @thm:drnd-erdos-selfridge apply?
2. In a position, the alive sets through a free point $y$ are $\{y, z\}$ with $z$ free and $\{y, u, v\}$ with $u$ owned by Maker and $v$ free. What is $w(y)$?
3. Why does the proof need the first move of Maker to be handled apart from the rounds?
:::
