---
title: Nested quantifiers and their order
---

The cards and doors of the opening had two quantifiers in a row. Let $P(c, d)$ be the predicate "the card $c$ opens the door $d$". The manager said $\forall d \, \exists c \, P(c, d)$: for each door there is a card that opens it. The cleaner said $\exists c \, \forall d \, P(c, d)$: there is a card that opens each door. In this section you learn to read such statements, to decide their truth, and to see why the order matters.

## Reading from the left

Read a statement with nested quantifiers from left to right, one quantifier at a time. Each quantifier makes a statement about the predicate to its right, which still has the letters of the quantifiers further right.

::: example ex:quant-order-integers (Two orders over the integers)
Let $P(x, y)$ be "$x < y$" on pairs of integers.

1. $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; x < y$. For each integer $x$, the statement $\exists y, \; x < y$ is true, with the witness $y = x + 1$. So the whole statement is true: each integer has a larger one.
2. $\exists y \in \mathbb{Z}, \; \forall x \in \mathbb{Z}, \; x < y$. This says that some integer $y$ is larger than each integer. It is false. For each $y$, the statement $\forall x, \; x < y$ fails, with the counterexample $x = y$.
:::

The two statements have the same quantifiers and the same predicate. Only the order differs, and one is true and the other false. In item 1 the witness $y = x + 1$ depends on $x$: each $x$ gets its own $y$. In item 2 one $y$ must serve all $x$ at once. That is the difference between the manager and the cleaner.

## A picture on a grid

On a small domain you can see the difference. Let both letters run through the numbers 1 to 5, and draw a dot at the point $(x, y)$ of a grid when $P(x, y)$ is true. Then $\forall x \, \exists y \, P(x, y)$ says that each column has at least one dot. The statement $\exists y \, \forall x \, P(x, y)$ says that some row is full of dots. @fig:quant-quantifier-grid shows the two patterns.

::: figure fig:quant-quantifier-grid {fig=f1-quantifier-grid width=0.9}
Two predicates on the pairs of numbers from 1 to 5, with a dot where the predicate is true. (a) For $x + y = 6$ each column has one dot, so $\forall x \, \exists y$ holds, but no row is full, so $\exists y \, \forall x$ fails. (b) For $x \le y$ the top row is full, so $\exists y \, \forall x$ holds, with the witness $y = 5$, and then each column has a dot as well.
:::

A full row gives a dot in each column. So "there is a row that is full" implies "each column has a dot". This holds for each predicate, not only on a grid.

::: proposition prop:exists-forall-implies-forall-exists ($\exists\forall$ implies $\forall\exists$)
Let $P(x, y)$ be a predicate of two letters. If $\exists y \, \forall x \, P(x, y)$ is true, then $\forall x \, \exists y \, P(x, y)$ is true.
:::

::: proof
Assume that $\exists y \, \forall x \, P(x, y)$ is true. Then there is an object $b$ such that $P(x, b)$ is true for each $x$. Now let $a$ be an arbitrary object of the domain of $x$. Then $P(a, b)$ is true, so $b$ is a witness for $\exists y \, P(a, y)$. Since $a$ was arbitrary, $\forall x \, \exists y \, P(x, y)$ is true.
:::

::: lean prop:exists-forall-implies-forall-exists
:::

The converse is false. The predicate $x + y = 6$ of @fig:quant-quantifier-grid is a counterexample, and so is $x < y$ on $\mathbb{Z}$ in @ex:quant-order-integers. A hotel can have a card for each door and no master card.

::: remark rem:quant-same-kind (Two quantifiers of the same kind)
Two quantifiers of the same kind can change places. The statements $\forall x \, \forall y \, P(x, y)$ and $\forall y \, \forall x \, P(x, y)$ both say that $P(a, b)$ is true for all pairs, so they have the same truth value. In the same way $\exists x \, \exists y \, P(x, y)$ and $\exists y \, \exists x \, P(x, y)$ both say that $P(a, b)$ is true for at least one pair. Only a $\forall$ and an $\exists$ side by side must keep their order. We write $\forall x, y$ for $\forall x \, \forall y$, and $\exists x, y$ for $\exists x \, \exists y$.
:::

## Statements as games

There is a way to decide the truth of a nested statement that works well with three or more quantifiers. Think of the statement as a game of two players. The Prover wants to show the statement true, and the Doubter wants to show it false. They read the quantifiers from left to right. At each $\exists$ the Prover chooses a value of the letter. At each $\forall$ the Doubter chooses a value. Each player sees the earlier choices. At the end the predicate is a statement, and the Prover wins when it is true. The statement is true exactly when the Prover has a way to win against each play of the Doubter.

::: example ex:quant-game-integers (A game over the integers)
Take $\forall x \in \mathbb{Z}, \; \exists y \in \mathbb{Z}, \; x + y = 0$. The Doubter moves first and chooses $x$, say $x = 17$. The Prover then chooses $y = -17$, and $17 + (-17) = 0$ is true. The Prover has a rule that always wins: answer $y = -x$. So the statement is true.

Now swap the order: $\exists y \in \mathbb{Z}, \; \forall x \in \mathbb{Z}, \; x + y = 0$. The Prover moves first and chooses $y$, say $y = 5$. The Doubter sees it and chooses $x = 0$, and $0 + 5 = 0$ is false. For each $y$ the Doubter has the answer $x = 1 - y$, which gives $x + y = 1$. So the statement is false.
:::

The order of the moves is the order of the quantifiers. The player who moves later sees more, and so has an advantage. In $\forall x \, \exists y$ the Prover sees $x$ before choosing $y$. In $\exists y \, \forall x$ the Prover must choose $y$ blind. This is the reason behind @prop:exists-forall-implies-forall-exists. @fig:quant-quantifier-game draws the two games.

::: figure fig:quant-quantifier-game {fig=f1-quantifier-game width=1}
The statements $\forall x \, \exists y, \; x + y = 0$ and $\exists y \, \forall x, \; x + y = 0$ over $\mathbb{Z}$ as games. The Doubter chooses at $\forall$, and the Prover at $\exists$. (a) The Prover sees $x$ and answers $-x$, and wins. (b) The Prover must choose $y$ first, and the Doubter answers with an $x$ that makes the sum 1.
:::

The game also gives the negation. The negation of a statement is the same game with the roles of the players exchanged. This is the swap rule of @sec:negating-quantifiers: each $\forall$ becomes an $\exists$, and each $\exists$ a $\forall$.

## A preview of limits

Here is the most important statement with three quantifiers in this book. Look at the numbers $a_n = \tfrac1n$ for $n = 1, 2, 3, \dots$, that is, $1, \tfrac12, \tfrac13, \tfrac14, \dots$. They come closer and closer to 0. To say this precisely, we say that for each allowed error $\varepsilon > 0$, from some index $N$ on, each $a_n$ is within $\varepsilon$ of 0:
$$ \forall \varepsilon > 0, \; \exists N \in \mathbb{N}, \; \forall n \ge N, \; |a_n - 0| < \varepsilon . $$
This is the definition of "$a_n$ tends to 0" that N1 will give in full. As a game it has three moves. The Doubter chooses an error $\varepsilon > 0$, as small as the Doubter likes. The Prover chooses an index $N$. Then the Doubter chooses any $n \ge N$, and the Prover wins when $|a_n| < \varepsilon$.

::: example ex:quant-limit-game (The Prover wins for $1/n$)
Let the Doubter choose $\varepsilon = \tfrac{1}{100}$. The Prover chooses $N = 101$. For each $n \ge 101$ we get $\tfrac1n \le \tfrac{1}{101} < \tfrac{1}{100}$, so the Prover wins. For an arbitrary $\varepsilon > 0$ the Prover chooses a natural number $N > \tfrac1\varepsilon$. Then for each $n \ge N$ we get $n > \tfrac1\varepsilon$, so $\tfrac1n < \varepsilon$. The Prover has a rule that wins against each play, and so the statement is true.
:::

In the game the index $N$ depends on $\varepsilon$: a smaller error asks for a later index. @fig:quant-limit-preview shows the band of width $\varepsilon$ around 0 and the index $N$ after which all points stay in the band.

::: figure fig:quant-limit-preview {fig=f1-limit-preview width=0.9}
The numbers $a_n = 1/n$ as points over $n = 1, 2, \dots, 20$. The shaded band holds the numbers within $\varepsilon = 0.15$ of 0. From the index $N = 7$ on, each point lies in the band. A smaller $\varepsilon$ needs a larger $N$.
:::

Now the swap rule tells you what it means that the numbers $b_n$ do not tend to 0:
$$ \exists \varepsilon > 0, \; \forall N \in \mathbb{N}, \; \exists n \ge N, \; |b_n| \ge \varepsilon . $$
There is an error $\varepsilon$ such that, however late you start, some later term is at least $\varepsilon$ away from 0. For $b_n = (-1)^n$ the error $\varepsilon = \tfrac12$ works: each term has $|b_n| = 1 \ge \tfrac12$.

::: pitfall pit:quant-order-limit (Swapping the order in a definition)
Swap the first two quantifiers in the definition of a limit, and you get $\exists N, \; \forall \varepsilon > 0, \; \forall n \ge N, \; |a_n| < \varepsilon$. This says that one index $N$ works for all errors at once, so that $|a_n| < \varepsilon$ for each $\varepsilon > 0$, and so $a_n = 0$ for all $n \ge N$. The numbers $\tfrac1n$ do not have this property. Never change the order of a $\forall$ and an $\exists$ in a definition.
:::

::: check chk:quant-nested
1. Give the truth value of each statement over $\mathbb{N}$. (a) $\exists x \, \forall y, \; x \le y$. (b) $\forall y \, \exists x, \; x < y$. (c) $\forall x \, \exists y, \; y = x^2$. (d) $\exists y \, \forall x, \; y = x^2$.
2. In the limit game for $a_n = \tfrac1n$, the Doubter chooses $\varepsilon = 0.003$. Give an index $N$ that wins for the Prover.
3. Negate $\forall x \in \mathbb{R}, \; \exists y \in \mathbb{R}, \; y^2 = x$. Which one is true, the statement or its negation?
:::
