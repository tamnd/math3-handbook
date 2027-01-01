---
title: Game trees
---

A game tree lists every way the play can go. We describe it by its paths: a path from the root is a sequence of moves, and a node is the path that leads to it. This choice avoids drawing and makes games that can last forever no harder than finite ones.

For a sequence $h = (a_1, \dots, a_k)$ and a move $a$ we write $(h, a) = (a_1, \dots, a_k, a)$. A *prefix* of $h$ is a sequence $(a_1, \dots, a_j)$ with $j \le k$, and for an infinite sequence the prefixes are its finite beginnings. The empty sequence is $\varnothing$.

::: definition def:exgm-extensive-game (Extensive game with perfect information) {lean="none: no Lean tie is planned"}
An **extensive game** with perfect information $\Gamma$ consists of the following data.

1. A finite set $N = \{ 1, \dots, n \}$ of players.
2. A set $H$ of finite or infinite sequences, the *histories*, such that $\varnothing \in H$, each prefix of a history is a history, and an infinite sequence whose finite prefixes are all in $H$ is in $H$. A history $h$ is a **terminal history** if it is infinite, or if it is finite and no $(h, a)$ is in $H$. We write $Z$ for the set of terminal histories, and $A(h) = \{ a : (h, a) \in H \}$ for the set of *moves* at a history $h \notin Z$.
3. A *player function* $P \colon H \setminus Z \to N \cup \{ c \}$. The player $P(h)$ moves after $h$, and $c$ stands for *chance*.
4. For each $h$ with $P(h) = c$, a finite set $A(h)$ and probabilities $p_c(a \mid h) > 0$ for $a \in A(h)$ that add up to $1$.
5. For each player $i$, a payoff function $u_i \colon Z \to \mathbb{R}$.

The game is *finite* if $H$ is finite. When $\Gamma$ has chance moves, we assume that $\Gamma$ is finite. A **game with perfect information** is a game of this kind: the player who moves after $h$ knows $h$.
:::

The histories form a [[rooted-tree|rooted tree]] with the root $\varnothing$, in which $(h, a)$ is a child of $h$. The leaves of a finite tree are the terminal histories. In a finite game the *height* of a history $h$ is the largest $m$ such that some $(h, a_1, \dots, a_m)$ is in $H$; terminal histories have height $0$. In the entry game, $H = \{ \varnothing, (\mathrm{Out}), (\mathrm{In}), (\mathrm{In}, F), (\mathrm{In}, A) \}$, $P(\varnothing)$ is the entrant and $P((\mathrm{In}))$ is the incumbent.

## Strategies and the strategic form

Let $H_i = \{ h \in H \setminus Z : P(h) = i \}$ be the set of histories after which player $i$ moves.

A *pure strategy* of player $i$ is a function $s_i$ on $H_i$ with $s_i(h) \in A(h)$ for each $h \in H_i$. We write $S_i$ for the set of pure strategies, $S = S_1 \times \dots \times S_n$, and $s = (s_1, \dots, s_n)$ for a profile.

A strategy says what the player does after every history where she moves, also after histories that her own earlier moves exclude. This is more than a plan for the play that happens, and we need it: to test whether a move is good, we must know what everybody would do afterward.

A profile $s$ and the chance moves together give a probability to each terminal history. A history $z \in Z$ is *consistent* with $s$ if $s_i(h)$ is the next move of $z$ after each prefix $h \in H_i$ of $z$, for every $i$. Let $p_c(z)$ be the product of the numbers $p_c(a \mid h)$ over the chance moves $a$ along $z$, with $p_c(z) = 1$ if there are none. Then $z$ has the probability
$$ \mathbb{P}_s(z) = p_c(z) \ \text{if $z$ is consistent with $s$}, \qquad \mathbb{P}_s(z) = 0 \ \text{otherwise}. $$
These numbers add up to $1$. Without chance moves exactly one $z$ is consistent with $s$: start at $\varnothing$ and follow the moves that $s$ gives. With chance moves, follow $s$ at the moves of the players and branch at the moves of chance. The expected payoff of player $i$ is
$$ U_i(s) = \sum_{z \in Z} \mathbb{P}_s(z) \, u_i(z) . $$ {#eq:exgm-expected-payoff}

The *strategic form* of $\Gamma$ is the game $G(\Gamma)$ with the players $N$, the strategy sets $S_i$ and the payoffs $U_i$, as in @def:sgam-strategic-game. A *Nash equilibrium* of $\Gamma$ is a Nash equilibrium of $G(\Gamma)$ (@def:sgam-nash-equilibrium). If $\Gamma$ is finite, so is $G(\Gamma)$, and mixed strategies of $\Gamma$ are mixed strategies of $G(\Gamma)$ (@def:sgam-mixed-extension).

::: proposition prop:exgm-strategic-form (Size of the strategic form) {lean="none: no Lean tie is planned"}
Let $\Gamma$ be a finite game with perfect information. Then for each player $i$
$$ |S_i| = \prod_{h \in H_i} |A(h)| . $$
:::

::: proof
A pure strategy chooses one element of $A(h)$ for each $h \in H_i$, independently, so $S_i$ is the product of the sets $A(h)$ over $h \in H_i$. A product of finite sets has the product of their sizes as its size.
:::

So the strategic form grows fast. A player who moves at $k$ histories with two moves each has $2^k$ pure strategies, although she has only $2 k$ edges in the tree. Also, many of these strategies are copies of each other: two strategies that differ only after histories that the player's own moves exclude give the same $\mathbb{P}_s$ against every profile of the others.

::: example ex:exgm-depth-three (A game of three moves)
In @fig:exgm-backward, player 1 chooses $L$ or $R$. After $L$, player 2 chooses $a$, with the payoffs $(2, 1)$, or $b$, with $(0, 0)$. After $R$, player 2 chooses $c$, with $(1, 3)$, or $d$. After $(R, d)$, player 1 chooses $x$, with $(3, 1)$, or $y$, with $(0, 2)$.

Player 1 moves at $\varnothing$ and at $(R, d)$, so by @prop:exgm-strategic-form she has $2 \cdot 2 = 4$ pure strategies, which we write $L x$, $L y$, $R x$ and $R y$. Player 2 moves at $(L)$ and at $(R)$, and his four strategies $a c$, $a d$, $b c$ and $b d$ give the move after $L$ first. The strategies $L x$ and $L y$ differ only at $(R, d)$, which $L$ excludes, so they give the same outcome against each strategy of player 2.

The profile $(R x, b c)$ leads to $(R, c)$ with the payoffs $(1, 3)$. It is a Nash equilibrium of the strategic form. Against $b c$, the strategies of player 1 give $0$, $0$, $1$ and $1$, so $R x$ is a best response. Against $R x$, the strategies of player 2 give $3$, $1$, $3$ and $1$, so $b c$ is a best response. But the move $b$ is again a threat that player 2 would not carry out: after $L$, he gets $1$ with $a$ and $0$ with $b$.
:::

::: figure fig:exgm-backward {fig=c21-exgm-backward width=0.65}
The game of @ex:exgm-depth-three. Each node shows its backward induction value. The thick edges give the strategies $L x$ and $a c$, and the play goes along $L$ and $a$ to the payoffs $(2, 1)$.
:::

## Infinite games

In an infinite game the strategies are functions on infinite sets, and terminal histories can be infinite. In the bargaining game of @sec:exgm-bargaining the players make offers in turn, the history is the list of offers and answers so far, and an infinite history means that they never agree. Each history after which a player makes an offer has infinitely many children, one for each offer in $[0, 1]$. Nothing in the definitions above needs finiteness, except the sums over chance moves. The infinite games of the text have no chance moves; @exr:exgm-breakdown says how to treat one that has them.

::: check chk:exgm-trees
1. In the entry game, list $Z$ and the sets $H_i$, and count the pure strategies with @prop:exgm-strategic-form.
2. A game has three rounds. In each round player 1 says "left" or "right", then player 2, who has heard all earlier words, says "left" or "right". How many pure strategies does each player have?
:::
