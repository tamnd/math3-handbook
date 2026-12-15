---
title: Matchings at work
---

A [[matching|matching]] in a [[bipartite-graph|bipartite graph]] with sides $X$ and $Y$ pairs some vertices of $X$ with different vertices of $Y$ along edges. Hall's theorem says when a matching covers all of $X$: exactly when each set $S \subseteq X$ has at least $\lvert S \rvert$ neighbours (@thm:hall). In a problem, the hard part is to see the two sides. This section finds them in a card trick and in a school timetable.

## A degree condition

Hall's condition is about every subset of $X$, and there are many subsets. A count of edges often proves it for all of them at once. In this section the graphs may be [[multigraph|multigraphs]], so two vertices can be joined by several edges; Hall's theorem looks only at the neighbours, so it still holds.

::: lemma lem:ogr-degree-hall (Degrees decide)
Let $G$ be a bipartite multigraph with sides $X$ and $Y$, and let $d \ge 1$. If each vertex of $X$ has degree at least $d$ and each vertex of $Y$ has degree at most $d$, then $G$ has a matching that covers $X$.
:::

::: proof
Let $S \subseteq X$, and let $N(S)$ be the set of vertices of $Y$ joined to some vertex of $S$. At least $d \lvert S \rvert$ edges leave $S$, and each of them ends in $N(S)$. At most $d \lvert N(S) \rvert$ edges end in $N(S)$. So $d \lvert S \rvert \le d \lvert N(S) \rvert$, and $\lvert N(S) \rvert \ge \lvert S \rvert$. By Hall's theorem a matching covers $X$.
:::

With $d = k$ and every degree equal to $k$, the lemma gives a perfect matching in a $k$-regular bipartite graph. This is @cor:match-regular of D1, and its proof there is the same count.

## The five-card trick

A magician and an assistant perform this trick. A member of the audience picks five cards from a deck of 52 and gives them to the assistant. The assistant hides one of the five cards and shows the other four to the magician, one after another. The magician then names the hidden card. There is no secret signal: the only message is the choice of the four cards and their order.

A strategy is a rule that tells the assistant which card to hide and in which order to show the rest, for each hand of five cards. The magician must be able to undo the rule, so two different hands must never lead to the same list of four cards. This is a matching.

::: proposition prop:ogr-card-trick (How large a deck)
For the five-card trick with a deck of $N$ cards, a strategy exists if and only if $N \le 124$.
:::

::: proof
Let $X$ be the set of hands of five cards, and let $Y$ be the set of lists of four different cards in order. Join a hand $H$ to a list $L$ when the cards of $L$ lie in $H$. A strategy is the same as a matching that covers $X$: the assistant shows the list matched with the hand, and the magician recovers the hand from the list and names its fifth card.

A hand has 5 choices of the hidden card and $4! = 24$ orders of the others, so its degree is $5! = 120$. A list of four cards can come from any hand that adds one of the other $N - 4$ cards, so its degree is $N - 4$. If $N \le 124$, then $N - 4 \le 120$, and @lem:ogr-degree-hall with $d = 120$ gives the matching.

If $N \ge 125$, count the vertices. A matching that covers $X$ needs $\lvert X \rvert \le \lvert Y \rvert$, but
$$ \frac{\lvert X \rvert}{\lvert Y \rvert} = \frac{\binom{N}{5}}{N (N - 1)(N - 2)(N - 3)} = \frac{N - 4}{120} > 1 . $$
So no strategy exists.
:::

@fig:ogr-cards shows the same graph for the smallest case, with hands of two cards and one card shown.

::: figure fig:ogr-cards {fig=d11-ogr-cards}
The trick with hands of two cards, where the assistant shows one card. Left: a deck of 3 cards. Each hand and each card has degree 2, and the coloured perfect matching is a strategy: the hidden card is the next one after the shown card in the cycle $1 \to 2 \to 3 \to 1$. Right: a deck of 4 cards. There are 6 hands and only 4 cards to show, so no matching covers the hands.
:::

The proof shows that a strategy exists, but it does not give a rule that a person can remember. For a deck of 52 cards, W. Fitch Cheney found such a rule.

::: example ex:ogr-cheney (Fitch Cheney's rule)
Think of the 13 ranks A, 2, ..., 10, J, Q, K as the numbers 1 to 13 on a clock face. Among five cards, two have the same suit, by the pigeonhole principle with four suits. Of two different ranks on the clock, one is at most 6 steps ahead of the other in the clockwise direction. The assistant hides the card that is ahead, and shows the other card of that suit first. The other three cards have a fixed order, by rank and then by suit (clubs, diamonds, hearts, spades). Call them low, middle and high. Their six orders give the numbers 1 to 6: low-middle-high is 1, low-high-middle is 2, middle-low-high is 3, middle-high-low is 4, high-low-middle is 5 and high-middle-low is 6.

Take the hand 4♣, J♣, 7♦, Q♠, 2♥. The two clubs are J and 4, and 4 is 6 steps ahead of J: Q, K, A, 2, 3, 4. So the assistant hides 4♣, shows J♣ first, and then shows Q♠, 7♦, 2♥, which is high-middle-low, the number 6. The magician counts 6 steps of clubs from J and names the four of clubs.
:::

Fitch Cheney's rule uses only 6 of the 24 orders of the shown cards, and it needs the suits. @prop:ogr-card-trick shows that with all 24 orders a deck of 124 cards is possible. Kleber [@kleber2002] tells the history of the trick and gives the count of @prop:ogr-card-trick. For hands of $k$ cards the same proof gives the largest deck $k! + k - 1$ (@exr:ogr-cards-general).

## Timetables

A school has teachers and classes, and each teacher must give a list of lessons, each to one class. In a period, a teacher gives at most one lesson and a class has at most one lesson. Take the teachers and the classes as the two sides of a bipartite multigraph, with one edge for each lesson. Two lessons of one teacher with one class are two edges between the same pair. A period is then a matching, and a timetable with $k$ periods splits the edges into $k$ matchings.

A teacher with $k$ lessons needs at least $k$ periods. Write $\Delta(G)$ for the largest degree of the multigraph $G$. The answer is that $\Delta(G)$ periods are always enough.

::: proposition prop:ogr-timetable (Kőnig)
The edges of every bipartite multigraph $G$ split into $\Delta(G)$ matchings.
:::

::: proof
Let the sides be $X$ and $Y$, and let $k = \Delta(G)$. First add vertices without edges to the smaller side, so that $\lvert X \rvert = \lvert Y \rvert = n$. The degrees on each side add up to the number $e$ of edges. If some vertex has degree less than $k$, then $e < kn$, so each side has a vertex of degree less than $k$. Join two such vertices, one on each side, by a new edge. Repeat until every degree is $k$.

Now the multigraph is $k$-regular, and @lem:ogr-degree-hall with $d = k$ gives a perfect matching. Remove it. The rest is $(k - 1)$-regular, and if $k - 1 \ge 1$ it has a perfect matching too. After $k$ steps every edge lies in one of $k$ matchings. Delete the added edges and vertices. The matchings stay matchings, and they contain each lesson exactly once.
:::

@fig:ogr-timetable shows a small school with 8 lessons and the timetable from the proof.

::: figure fig:ogr-timetable {fig=d11-ogr-timetable}
Left: three teachers $t_1, t_2, t_3$ and three classes $c_1, c_2, c_3$, with one edge for each of the 8 lessons. The largest degree is 3, and the three colours split the edges into three matchings. Right: the timetable. Each colour is a period, and the entry is the class of the teacher in that period. Teacher $t_2$ has only two lessons and is free in one period.
:::

D. Kőnig proved the regular case in 1916 [@konig1916]. In D1 the same matchings complete a Latin rectangle to a Latin square (@exr:match-latin-square), and the edge colourings of D1 Chapter 13 treat graphs that need not be bipartite. Here is one more use.

::: example ex:ogr-rooks (Rooks on marked cells)
On an $n \times n$ board, some cells are marked, with exactly $k \ge 1$ marked cells in each row and in each column. Then the marked cells split into $k$ sets, each of $n$ cells with one cell in each row and each column. So $n$ rooks on marked cells can be placed with no two in the same row or column. Take the rows and the columns as the two sides, and join a row to a column when their common cell is marked. The graph is $k$-regular, and @prop:ogr-timetable splits it into $k$ perfect matchings. A perfect matching picks one marked cell in each row, all in different columns.
:::

::: check chk:ogr-matchings
1. In @lem:ogr-degree-hall, let $X$ have 3 vertices of degree 2 and $Y$ have 6 vertices of degree 1. Does a matching cover $X$? Does one cover $Y$?
2. For hands of four cards and three cards shown in order, what are the degrees in the graph of @prop:ogr-card-trick, and what is the largest deck?
3. In Fitch Cheney's rule, the two hearts are 3♥ and 9♥. Which one does the assistant hide, and what number must the other three cards show?
4. Teacher $t_1$ gives 4 lessons, and every other teacher and every class has at most 4. How many periods does the timetable need?
:::
