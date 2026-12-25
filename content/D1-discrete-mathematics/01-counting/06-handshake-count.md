---
title: The handshake count
---

At a meeting some pairs of people shake hands. Each person counts the hands they shook, and we add up the counts. The total is always even. This section proves it with double counting, and uses it to show that some meetings cannot happen.

## Handshakes

Let $P$ be a finite set of people and let $H$ be a set of handshakes, where a handshake is a set $\{p, q\}$ of two different people. For $p \in P$, let $\deg(p)$ be the number of handshakes that contain $p$. Chapter 9 calls $P$ and $H$ a graph and $\deg(p)$ the [degree]{.idx} of $p$; here we need only the words.

::: proposition prop:handshake-count (Handshake count)
With $P$, $H$ and $\deg$ as above,
$$ \sum_{p \in P} \deg(p) = 2 \lvert H \rvert . $$ {#eq:cnt-handshake}
:::

::: proof
Let $R$ be the set of pairs $(p, h)$ with $p \in P$, $h \in H$ and $p \in h$. Count $R$ by people. The person $p$ is in $\deg(p)$ handshakes, so $\lvert R \rvert = \sum_p \deg(p)$. Count $R$ by handshakes. Each handshake has exactly two people, so $\lvert R \rvert = 2 \lvert H \rvert$. By @thm:double-counting the two counts agree.
:::

::: lean prop:handshake-count
:::

::: corollary cor:cnt-odd-handshakes (Odd counts come in pairs)
In any meeting, the number of people who shook an odd number of hands is even.
:::

::: proof
Split the sum in @eq:cnt-handshake into the people with even $\deg(p)$ and the people with odd $\deg(p)$. The total is even, and the first part is a sum of even numbers, so it is even. Thus the second part is even. A sum of odd numbers is even only if it has an even number of terms.
:::

::: lean cor:cnt-odd-handshakes
:::

::: example ex:cnt-nine-three (An impossible meeting)
Can 9 people each shake exactly 3 hands? Then the sum of the counts is $9 \cdot 3 = 27$, which is odd. This contradicts @prop:handshake-count, so no such meeting exists. With 10 people the parity test passes, and @exr:cnt-handshake-parity builds such a meeting.
:::

The corollary is a statement about every meeting, and no one needs to look at a single meeting to know it. This is the strength of a counting argument: it gives a fact that holds for all cases at once, and so it can show that a case does not exist.

## Faces, edges and corners

The same double count works for solids. A soccer ball is sewn from 12 pentagons and 20 hexagons. Each seam is an edge shared by exactly two faces, and at each corner exactly three faces meet.

::: example ex:cnt-soccer-ball (The soccer ball)
Let $R$ be the set of pairs (face, edge) with the edge on the side of the face. By faces, $\lvert R \rvert = 12 \cdot 5 + 20 \cdot 6 = 180$. By edges, $\lvert R \rvert = 2e$, where $e$ is the number of edges. So $e = 90$. Now let $R'$ be the set of pairs (face, corner) with the corner on the face. By faces, $\lvert R' \rvert = 180$ again. By corners, $\lvert R' \rvert = 3v$. So $v = 60$ corners. As a test, $v - e + f = 60 - 90 + 32 = 2$, which agrees with the formula of Euler for solids that Chapter 9 proves for plane graphs.
:::

::: example ex:cnt-squares-triangles (A solid of squares and triangles)
A solid has only square and triangular faces, with 4 faces at each of its 24 corners and 2 faces at each edge. How many edges does it have? Count the pairs (corner, edge) with the corner at an end of the edge. Each corner has 4 edges, since at a corner the faces and the edges alternate, and each edge has 2 ends. So $2e = 24 \cdot 4 = 96$ and $e = 48$.
:::

Euler stated the handshake count in his paper on the bridges of Königsberg [@euler1741]. He needed it to show that the walk the people of the town asked for does not exist, and Chapter 9 tells that story.

::: pitfall pit:cnt-count-each-once (Count each handshake once)
A list of the handshakes as pairs $(p, q)$ with an order has each handshake two times: as $(p, q)$ and as $(q, p)$. This is the factor 2 in @eq:cnt-handshake. Forget it and the number of handshakes comes out twice too large.
:::

::: check chk:cnt-handshake
1. Six people each shake hands with all the others. Use @eq:cnt-handshake to find the number of handshakes.
2. Can 7 people shake hands so that their counts are $1, 1, 2, 2, 2, 2, 1$?
3. A solid has only triangular faces and 12 edges, and each edge lies on exactly 2 faces. How many faces does it have?
:::
