---
title: A set that uses itself
---

Let $I$ be the set of the persons who hear the rumor. Is 28 in $I$? Yes: 1 calls 2, person 2 calls 7, person 7 calls 14, and 14 calls 28. Is 10 in $I$? Only 5 and 3 call 10, and nobody calls 3 or 5. So nobody in the group calls 10, and the answer is no.

## Two ways to know

For 28 we used a chain of calls from 1. It shows a member *from inside*. For 10 we can also argue *from outside*. The set of all positive whole numbers except 3, 5 and 10 is closed: it contains 1, and with $n$ it contains $2n$ and $3n + 1$. So there is a closed set without 10, and 10 is not in the smallest one.

Both ways fit together if we write one step as a map $\Phi$ from sets to sets:
$$ \Phi(X) = \{ 1 \} \cup \{ 2n : n \in X \} \cup \{ 3n + 1 : n \in X \} . $$ {#eq:impd-rumor}

A set $X$ is closed if $\Phi(X) \subseteq X$. From inside, we start with the empty set and apply $\Phi$ again and again. We say that $x$ has the *stage* $n$ if it comes in at round $n$. So 1 has the stage 0, and 28 has the stage 4. From outside, $I$ is the intersection of all closed sets:
$$ x \in I \quad \Longleftrightarrow \quad \forall X \, \bigl( \Phi(X) \subseteq X \rightarrow x \in X \bigr) . $$ {#eq:impd-outside}

The right side speaks about all sets of numbers, and $I$ is one of them. For a person who makes sets one after the other, in levels as in @sec:pdic-ramified, this is a circle. She can take the intersection of all closed sets *of lower levels*, and the result has a higher level. That it is smaller than each closed set of *its own* level does not follow from the definition.

Here the circle does no harm, since the view from inside gives the same set. Each number needs finitely many rounds, and "there is a finite chain of calls from 1 to $x$" is a formula of arithmetic. But this luck has a reason: a person needs only *one* call to be in. What if something comes in only after infinitely many others?

## A game without a bound

Two players move in turns. A player who cannot move loses, and we do not care who wins. We ask only: does the game end after finitely many moves, whatever is played? Call a position *safe* if it does.

::: example ex:impd-game (Say a number)
The position $k$, for a natural number $k$, has a single move, to $k - 1$, and the position 0 has none. In the position *say*, the player says any natural number $k$, and this is the next position. In the position *start*, the only move is to *say*. There is one more position, *pass*, with a single move to *pass* again.

A position is safe if each move from it leads to a safe position. So the safe positions come in by rounds again. In round 0 comes the position 0, since it has no move. The position 1 comes in round 1, and $k$ comes in round $k$. When does *say* come in? All positions $0, 1, 2, \dots$ have to be in before. This is so after all finite rounds and not earlier. So *say* has the stage $\omega$, and *start* has the stage $\omega + 1$ (@fig:impd-game). The position *pass* never comes in.
:::

::: figure fig:impd-game {fig=f13-impd-game width=0.9}
The positions of the game with their stages. Each move goes to a position with a smaller stage, so no play that begins at *start* is infinite. The position *pass* has no stage.
:::

From *start* each play ends, but before the first number is said nobody can tell a bound for its length. The stage $\omega + 1$ is the exact answer to the question how long the game can last. In other games the stages go much further. We ask three questions about such definitions in this chapter. Do the two views always agree? What can we prove if we may use such sets? And how far do the stages go that a theory can control?

::: check chk:impd-opening

1. Is 85 in $I$? If yes, what is its stage?
2. Why is the set of all positive whole numbers that are not multiples of 3 closed?
3. Add a position *new* to the game, with moves to *start* and to 5. What is its stage?
:::
