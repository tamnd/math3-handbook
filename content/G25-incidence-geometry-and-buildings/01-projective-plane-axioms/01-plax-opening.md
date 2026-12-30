---
title: A deck of cards
---

A deck has cards with $k$ different pictures on each card, for some $k \ge 2$. It obeys two rules. Any two cards share exactly one picture, and no picture is on all cards. The second rule is there because a deck where the sun is on each card, and all other pictures occur once, is no fun. Such a deck can have any number of cards.

With the second rule, the number of cards is bounded. To see why, take a picture $x$ that is on some card, and take a card $c$ that does not show $x$. Each card with $x$ shares a picture with $c$. Two cards with $x$ share only $x$, so they share different pictures with $c$. The card $c$ has $k$ pictures, so at most $k$ cards show $x$.

::: proposition prop:plax-deck (How many cards) {lean="none: this library has not stated it yet"}
Let $k \ge 2$. Let a deck with at least one card have $k$ different pictures on each card, such that any two cards share exactly one picture and no picture is on all cards.

1. Each picture is on at most $k$ cards, and the deck has at most $k^2 - k + 1$ cards.
2. Suppose that the deck has exactly $k^2 - k + 1$ cards. Then $k^2 - k + 1$ different pictures occur, each on exactly $k$ cards, and any two of them are together on exactly one card. If also $k \ge 3$, then the pictures as points and the cards as lines are a projective plane of order $k - 1$.
:::

::: proof
*Part 1.* The first claim was shown before the proposition. Fix a card $c$. Each other card shares exactly one picture with $c$. Each of the $k$ pictures of $c$ is on at most $k - 1$ other cards. So there are at most $k(k - 1)$ other cards.

*Part 2.* Now part 1 holds with equality for each card $c$. So each picture on $c$ is on exactly $k$ cards, and $c$ was any card. Let $v$ be the number of pictures and $b$ the number of cards. The number of pairs of a picture and a card that shows it is $v k$ and also $b k$. So $v = b = k^2 - k + 1$.

Take a picture $x$. The $k$ cards with $x$ show $k(k - 1)$ other pictures. These are all different, since two of the cards share only $x$. Their number is $v - 1$, so each picture $y \ne x$ is on exactly one card together with $x$.

Let $k \ge 3$. We check the axioms of @def:rpp-projective-plane. The last paragraph is P1, and the rule of the deck is P2. For P3 take two cards $c$ and $d$ and their common picture $x$. Take two more pictures $a, a'$ on $c$ and two more pictures $b, b'$ on $d$. Three of the pictures $a, a', b, b'$ always contain $a, a'$ or $b, b'$. The only card with $a$ and $a'$ is $c$, and $c$ shows neither $b$ nor $b'$. The only card with $b$ and $b'$ is $d$, and $d$ shows neither $a$ nor $a'$. So no card shows three of the four. A line has $k$ points, so the order is $k - 1$.
:::

The converse holds too. Let $\Pi$ be a projective plane of order $n$. By @thm:rpp-counts its lines are $n^2 + n + 1$ cards with $n + 1$ pictures on each. Any two share exactly one picture, and each picture is on $n + 1$ cards only. So with $k = n + 1$ this is a deck with $k^2 - k + 1$ cards. For $k \ge 3$, a full deck with $k$ pictures on a card and a projective plane of order $k - 1$ are the same thing.

::: example ex:plax-small-decks (Small decks)
For $k = 2$ the bound is $3$, and the cards $\{0, 1\}$, $\{1, 2\}$, $\{0, 2\}$ reach it. They form a triangle: three points, and the three lines that join two of them. This is no projective plane, since it has no four points.

For $k = 3$ the bound is $7$. Take the pictures $0, 1, \dots, 6$ as residues modulo $7$, and the cards
$$ L_i = \{ i, \ i + 1, \ i + 3 \} \pmod 7, \qquad i = 0, 1, \dots, 6 . $$ {#eq:plax-fano-lines}
The differences of two different elements of $\{0, 1, 3\}$ are $1 - 0 = 1$, $3 - 1 = 2$, $3 - 0 = 3$ and their negatives $6, 5, 4$. So each residue $d \ne 0$ is such a difference in exactly one way. The card $L_i$ contains $x$ and $y$ when $x - i$ and $y - i$ are both in $\{0, 1, 3\}$. Their difference is $x - y$, so there is exactly one such $i$ for $x \ne y$. In the same way $L_i$ and $L_j$ share exactly one picture for $i \ne j$. The picture $x$ is on the three cards $L_x$, $L_{x-1}$, $L_{x-3}$, and not on all. This is the deck of @fig:plax-deck, and it is the [[fano-plane|Fano plane]] by @prop:rpp-fano.

For $k = 8$ the bound is $57$. The plane $\mathbf{P}^2(\mathbb{F}_7)$ has the order $7$, and its $57$ lines are a full deck with eight pictures on a card. For $k = 7$ the bound is $43$, and for $k = 11$ it is $111$. No deck reaches these two bounds, because there is no plane of order $6$ and none of order $10$. Chapter 5 tells how this is known.
:::

So the search for full decks is the search for finite projective planes. For which $n$ is there a plane of order $n$? How many different ones are there? Must a plane come from a field? These are three of the questions of this book. This chapter does not answer them. It collects what follows from the axioms, and it shows by two examples what does not follow.

## Conventions of the volume

In this volume a plane means a projective plane, unless the text says "affine". We recall its axioms.

- P1. Two different points lie on exactly one common line.
- P2. Two different lines have exactly one common point.
- P3. There are four points of which no three lie on one line.

The line through two points $P \ne Q$ is $PQ$, and the common point of two lines $L \ne M$ is $L \cap M$. Four points as in P3 are called a quadrangle. The dual of a statement exchanges points and lines, joining and meeting. By @thm:rpp-duality the dual of a theorem on planes is a theorem.

All lines of a plane have the same number of points. If this number is finite, it is $n + 1$ where $n$ is the order, and $n \ge 2$. Then each point lies on $n + 1$ lines, and there are $n^2 + n + 1$ points and as many lines. A line of an infinite plane has infinitely many points. All this is @thm:rpp-counts.

A collineation acts on the points and on the lines, and we write $\alpha(P)$ and $\alpha(L)$. The product $\alpha \beta$ means first $\beta$, then $\alpha$. The identity is $1$. The inverse of a collineation is a collineation, and the collineations of a plane form a group. Points of $\mathbf{P}^2(F)$ are $[x : y : z]$, and a line is given by an equation $ax + by + cz = 0$.

::: check chk:plax-opening
1. How many cards can a deck with six pictures on each card have at most? Is there a deck with this number of cards?
2. All seven cards of a deck show the sun, and any two cards share only the sun. Each card has three pictures. How many pictures does the deck have, and which rule fails?
3. One card of a full deck with 57 cards is lost. Which statement of @prop:plax-deck about pairs of pictures fails now, and for how many pairs?
:::
