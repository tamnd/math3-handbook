---
title: A game with boxes
---

## A game with a fixed length

Look again at @fig:onot-opening. The rule fixes two things: a box of level 1 or 2 is replaced by exactly three boxes, and each of them is exactly one level lower. The player chooses only which box to take next.

The choice makes no difference for the length. A box never acts on another box, so we can count the moves that each box causes. A box of level 0 causes one move. A box of level 1 causes its own move and the moves of three boxes of level 0, so $1 + 3 \cdot 1 = 4$ moves. A box of level 2 causes $1 + 3 \cdot 4 = 13$ moves. The game ends after 13 moves, whatever the player does.

With $b$ new boxes in the place of three, let $M_b(l)$ be the number of moves that one box of level $l$ causes. Then
$$ M_b(0) = 1, \qquad M_b(l + 1) = 1 + b \cdot M_b(l) . $$ {#eq:onot-moves}
So $M_{10}(2) = 1 + 10 \cdot 11 = 111$. For fixed $b$ and a fixed start, a number that we know before the first move bounds the game.

## A game without a bound

Now the rule becomes free. A move takes one box away and puts any finite number of boxes in its place, of any levels below the level of the old box. The player chooses the box, the number of new boxes and their levels, and chooses again in each move.

Start with one box of level 1. For each number $n$, the player can make a game of $n + 1$ moves: the first move puts $n$ boxes of level 0. So no number bounds the length before the first move. After the first move a number does. From one box of level 2, the player can put $n$ boxes of level 1 and make a new choice at each of them.

Does each game end? We look for a quantity that becomes smaller in each move. The number of boxes can go up. The largest level can stay the same for a long time. But the boxes of the level at which the move happens become fewer, and the boxes above that level do not change. Ordinals count in this way. A state with $c_i$ boxes of level $i$, for $i = 0, \dots, m$, gets the ordinal
$$ \omega^m \cdot c_m + \dots + \omega \cdot c_1 + c_0 . $$ {#eq:onot-state}

::: example ex:onot-game-ends (Each free game ends)
A move takes a box of level $i$. The numbers $c_m, \dots, c_{i + 1}$ stay, $c_i$ goes down by one, and $c_{i - 1}, \dots, c_0$ can become anything. Leave out the terms with $c_j = 0$. Then @eq:onot-state is a [[cantor-normal-form|Cantor normal form]], and by @prop:oar-normal-compare the first difference between two such forms decides which is smaller. The first difference is at level $i$, and there the new state has less. So the ordinal of the new state is smaller. There is no infinite descending sequence of ordinals (part 4 of @prop:wo-basic-facts), so the game ends.
:::

Here is the game with 13 moves again, with three new boxes one level lower, when the player always takes a box of the smallest level:
$$ \begin{gathered} \omega^2 > \omega \cdot 3 > \omega \cdot 2 + 3 > \omega \cdot 2 + 2 > \omega \cdot 2 + 1 > \omega \cdot 2 > \omega + 3 \\ > \omega + 2 > \omega + 1 > \omega > 3 > 2 > 1 > 0 . \end{gathered} $$ {#eq:onot-thirteen}
These are 14 ordinals and 13 steps. The first ordinal is a limit, and it does not say how long the game will be. A step from a limit is a choice of a number.

## From levels to codes

All ordinals in @eq:onot-state are below $\omega^\omega$, because the levels are natural numbers. But the proof used only that the levels can be compared and do not go down for ever. The states of the game have this property too, so they can be levels for a second game. A box of the second game has an ordinal below $\omega^\omega$ as its level, and a state of it is an ordinal below $\omega^{\omega^\omega}$. The states of the second game are the levels of a third, and so on. The ordinals that appear in some game of this row are the ordinals below $\varepsilon_0$.

Each of these objects is finite: a box that holds a list of boxes, which hold lists of boxes, and the innermost lists are empty. So we can put them into a computer. The next section does this.

::: check chk:onot-opening

1. How many moves does the game have from one box of level 2, if two new boxes come that are one level lower?
2. In the free game from one box of level 2, can the player make a game with exactly 100 moves?
3. Change the free rule: a new box may also have the same level as the old one. Does each game still end, and which step of @ex:onot-game-ends fails?
:::
