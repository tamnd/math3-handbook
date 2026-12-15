---
title: Exercises
---

::: exercise exr:ogr-regular-count {level=1}
(a) For which $n$ is there a graph on $n$ vertices in which every degree is 3? (b) Seven people each shake hands with some of the others. Can each of them shake hands with exactly 5 others? With exactly 4?
:::

::: exercise exr:ogr-insert-run {level=1}
In the tournament of @fig:ogr-opening, the player $u$ beats $v$ when $v - u \bmod 6$ is 1 or 2, or when it is 3 and $u \le 2$. Run @alg:ogr-insertion with the players in the order $0, 1, 4, 2, 5, 3$. Which games does the search in step 4 look at, and which path comes out?
:::

::: exercise exr:ogr-transitive {level=1}
A tournament is transitive. (a) Show that some player beats every other player. (b) Show that the players can be listed so that each player beats every later player, and that the scores are $0, 1, \dots, n - 1$. (c) Show the converse: if the scores are $0, 1, \dots, n - 1$, the tournament is transitive.
:::

::: exercise exr:ogr-label-small {level=1}
Label the edges of $K_4$ and of the cycle $C_5$ by the walks in the proof of @prop:ogr-imo1991. Check the condition at each vertex.
:::

::: exercise exr:ogr-goodman-values {level=1}
Evaluate the bound @eq:ogr-goodman for $n = 10$, $11$ and $12$, and round it up to an integer. What fraction of all triangles is this for $n = 12$?
:::

::: exercise exr:ogr-cards-three {level=1}
In a smaller trick, the audience picks three cards from a deck of $N$, and the assistant shows two of them in order. (a) Find the degrees of the hands and of the lists in the graph of @prop:ogr-card-trick. (b) Show that a strategy exists for $N = 8$, and that each list of two cards is then used by exactly one hand. (c) Show that no strategy exists for $N = 9$.
:::

::: exercise exr:ogr-complement-connected {level=2}
Show that for each graph $G$, the graph $G$ or its [[complement-graph|complement]] is connected. (If $G$ is not connected, take $u$ and $v$ and look at whether they lie in the same component of $G$.)
:::

::: exercise exr:ogr-three-cycle {level=2}
Show that a tournament that has a cycle, $v_1 \to v_2 \to \dots \to v_k \to v_1$ with $k \ge 3$ different players, also has a cycle of three players. Deduce that a tournament without a cycle of three players is transitive.
:::

::: exercise exr:ogr-king-source {level=2}
In a tournament, no player beats every other player. (a) Let $x$ be a king, and let $W$ be the set of players that beat $x$. Show that a king of the tournament on the players of $W$ is a king of the whole tournament. (b) Deduce that there are at least three kings.
:::

::: exercise exr:ogr-rademacher {level=2}
Let $n$ be even, and let a graph on $n$ vertices have $n^2/4 + 1$ edges. (a) Show by @prop:ogr-many-triangles that it has more than $n/3$ triangles. (b) For $n = 4$, find a graph with 5 edges and exactly as many triangles as the bound promises.
:::

::: exercise exr:ogr-landau-necessary {level=2}
A tournament on $n$ players has the scores $s_1 \le s_2 \le \dots \le s_n$. Show that $s_1 + \dots + s_k \ge \binom{k}{2}$ for each $k$, with equality for $k = n$. (Look at the games among the $k$ players with the smallest scores.)
:::

::: exercise exr:ogr-gallai-odd {level=2}
Let $G$ be a graph. Add a new vertex $w$ and join it to every vertex of $G$. Apply @thm:ogr-gallai-even to the new graph, and deduce that the vertices of $G$ split into two sets $A$ and $B$ such that all degrees inside $A$ are odd and all degrees inside $B$ are even.
:::

::: exercise exr:ogr-even-half {level=2}
(a) Show that every graph on $n$ vertices has an induced subgraph on at least $n/2$ vertices in which every degree is even. (b) Find such an induced subgraph on 3 vertices of the path with 5 vertices. Which induced subgraphs of the triangle have all degrees even?
:::

::: exercise exr:ogr-timetable-run {level=2}
Teacher $t_1$ teaches the classes $c_1, c_2, c_3$ once each. Teacher $t_2$ teaches $c_1, c_2, c_4$ once each. Teacher $t_3$ teaches $c_3$ once and $c_4$ twice. Draw the bipartite multigraph, find its largest degree, and write a timetable with that number of periods.
:::

::: exercise exr:ogr-cheney-run {level=2}
Use the rule of @ex:ogr-cheney. (a) The hand is 2♠, 9♦, K♠, 5♥, 10♣. Which four cards does the assistant show, and in which order? (b) The magician sees 6♦, 8♣, 3♥, Q♠ in this order. Which card is hidden?
:::

::: exercise exr:ogr-piles {level=2}
The 52 cards of a deck are dealt into 13 piles of 4 cards. (a) Show that one card can be chosen from each pile so that the 13 chosen cards have 13 different ranks. (b) Show that the whole deck can be split into 4 such choices.
:::

::: exercise exr:ogr-random {level=2 compute=true}
Extend the program examples/D11/tournament to count the paths through all players. For all $2^{10}$ tournaments on 5 numbered players, find the counts that occur and the largest count, and check that every count is odd. How many of the tournaments have exactly one such path?
:::

::: exercise exr:ogr-camion {level=3}
A tournament has $n \ge 3$ players, and each player can reach each other player along a path. Show that some cycle goes through all the players. This is a theorem of P. Camion [@camion1959].
:::

::: exercise exr:ogr-k4-free {level=3}
Show that a graph on $n$ vertices with no $K_4$ has at most $n^2/3$ edges. (Remove the three vertices of a triangle and use induction on $n$ in steps of three.) For $n$ divisible by 3, find a graph that attains the bound.
:::

::: exercise exr:ogr-cards-general {level=3}
In the trick with hands of $k \ge 2$ cards, the assistant shows $k - 1$ of them in order. Show that a strategy exists if and only if $N \le k! + k - 1$.
:::

::: exercise exr:ogr-goodman-sharp {level=3}
Let $n = 2k$. Colour the edges of $K_n$ as follows: split the vertices into two sets of $k$, colour the edges inside each set red and the edges between the sets blue. Count the monochromatic triangles, and show that the count equals the bound @eq:ogr-goodman.
:::

::: exercise exr:ogr-friendship {level=4 source=erdos1966}
In a finite group of people, each two people have exactly one common friend. Show that one person is a friend of everybody. This is the friendship theorem of P. Erdős, A. Rényi and V. T. Sós.
:::

::: exercise exr:ogr-two-rooms {level=4 source=imo2007}
In a mathematical competition some competitors are friends, and friendship is mutual. A clique is a group of competitors in which each two are friends; a group of fewer than two competitors is also a clique. The largest size of a clique is even. Show that the competitors can be put in two rooms so that the largest size of a clique in one room equals the largest size of a clique in the other room. This is Problem 3 of the 48th International Mathematical Olympiad, held in Hanoi in 2007.
:::

## Talk about it

- Each problem of this chapter starts with a choice of vertices and edges. Discuss with a friend the other choices for @ex:ogr-committees and @ex:ogr-knights, and why they make the problems harder.
- Teach the five-card trick to a friend with a real deck. Perform it with the rule of @ex:ogr-cheney, let your friend guess the method, and then explain why a deck of 124 cards is possible but not a deck of 125.
- A small project: extend the program `examples/D11/tournament` to list all kings of a tournament. Run it on many random tournaments, and look for tournaments in which every player is a king.
