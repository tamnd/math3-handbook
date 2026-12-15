---
title: Solutions
---

## Check yourself

::: answer chk:ogr-models
1. Seven people: no, since $7 \cdot 3 = 21$ is odd and @eq:ogr-handshake needs an even sum. Eight people: yes. Seat them at a round table, and let each person know the two neighbours and the person directly opposite.
2. The graph is $K_6$, so the club has $\binom{6}{2} = 15$ members, and each committee has $5$ members.
3. The cells $(1, 2)$ and $(2, 1)$. Every knight's move from the centre leaves the board, so the centre has no edges, and no knight can enter it.
4. In $C_6$ with the vertices $1, \dots, 6$ in order, the vertices 1 and 4 are at distance 3. The least degree is 2, which is less than $(6 - 1)/2 = 2.5$, so @prop:ogr-close does not apply.
:::

::: answer chk:ogr-tournaments
1. The player with score 4 beats all four others. The player with score 3 loses to the first player, so it beats the other three. In the same way each player beats exactly the players with smaller scores. Then each player beats every later player in the list, and there is no cycle, since a cycle would need a player to beat an earlier one.
2. $v$ does not beat $a$, and $c$ does not beat $v$, so step 4 starts with $lo$ at $a$ and $hi$ at $c$. The middle player $b$ beats $v$, so $lo$ moves to $b$. Now $hi - lo = 1$, and $v$ goes in front of $c$: the path is $a \to b \to v \to c$.
3. All three. The player $u$ beats $v$, and reaches $w$ by $u \to v \to w$; the other two are the same with the names turned.
4. Such a player has no arrow that leaves it, so it reaches nobody, not even in two steps.
:::

::: answer chk:ogr-many-edges
1. The complete bipartite graph $K_{2,3}$ has 6 edges and no triangle. By @prop:ogr-triangle a graph on 5 vertices with no triangle has at most $25/4 = 6.25$ edges, so not 7.
2. At most $n - 1 = 5$ edges.
3. With $n = 4$ and $m = 6$ the bound is $6 \cdot (24 - 16)/12 = 4$, and $K_4$ has $\binom{4}{3} = 4$ triangles. The bound is attained.
4. $20 \cdot (80 - 64)/24 = 40/3$, so at least 14 triangles.
:::

::: answer chk:ogr-parity
1. Call the path $a - b - c - d$. From $a$ the walk gives $ab = 1$, $bc = 2$, $cd = 3$; the vertex $b$ has $1, 2$ and the vertex $c$ has $2, 3$. From $b$, say towards $c$, the first walk gives $bc = 1$ and $cd = 2$ and stops at $d$. The second walk starts at $b$ and gives $ba = 3$. Then $b$ has the labels $1, 3$ and $c$ has $1, 2$. Both labellings satisfy the condition.
2. In $K_3$ every degree is 2, so $A = \{1, 2, 3\}$ and $B = \varnothing$. For the path $a - b - c$, take $A = \{a, c\}$ and $B = \{b\}$; neither set has an edge inside, so all degrees inside are 0.
3. $a = 1$ is odd and $b = 2$ is even, so $v$ goes into $B$.
4. If $\deg(v)$ is even, then $a$ and $b$ have the same parity, and they may both be odd. Then $v$ has an odd number of neighbours in each set.
:::

::: answer chk:ogr-matchings
1. Yes: with $d = 2$, each vertex of $X$ has degree at least 2 and each vertex of $Y$ at most 2, so a matching covers $X$. No matching covers $Y$, because $Y$ has 6 vertices and $X$ only 3.
2. A hand has degree $4! = 24$ and a list of three cards has degree $N - 3$. The largest deck is $24 + 3 = 27$.
3. Clockwise from 3, the rank 9 is 6 steps ahead, so the assistant hides 9♥ and shows 3♥ first. The other three cards must show the number 6, the order high-middle-low.
4. Four periods: $t_1$ needs four, and @prop:ogr-timetable gives a timetable with $\Delta(G) = 4$ periods.
:::

::: answer chk:ogr-ramsey
1. The colouring of $K_{16}$ by Greenwood and Gleason uses three colours and has no monochromatic triangle. So 16 people can write about three topics with no three people on one topic.
2. $35 - \frac{7}{2} \cdot 9 = 3.5$, so at least 4.
3. Then at most 2 segments are uncoloured. Removing one end of each leaves at least 7 points, all joined by coloured segments, and @thm:r33 applies.
4. The groups of 1, 3 and 5 stand at three consecutive corners. The segments 1, 3 and 3, 5 have the colour of two sides of the pentagon, and the segment 1, 5 has the colour of a diagonal. So the triangle has two sides of one colour and one of the other.
:::

## Exercises

::: solution exr:ogr-regular-count
(a) The sum of the degrees is $3n$, and it must be even, so $n$ is even; also $n \ge 4$, since a vertex needs three neighbours. For each even $n \ge 4$, take the cycle $C_n$ and join each vertex to the vertex opposite on the cycle. Each vertex then has degree 3. (b) Five each: no, since $7 \cdot 5 = 35$ is odd. Four each: yes. Seat the seven at a round table, and let each person shake hands with everyone except the two neighbours.
:::

::: solution exr:ogr-insert-run
Player 0 starts the path. Player 1 loses to 0, so it goes to the back: $0, 1$. Player 4 beats 0, so it goes to the front: $4, 0, 1$. Player 2 beats 4, so $2, 4, 0, 1$. Player 5 loses to the first player 2 and beats the last player 1. So the search starts with $lo = 0$ and $hi = 3$. It looks at the game of 4 and 5: 4 wins, so $lo = 1$. Then it looks at the game of 0 and 5: 5 wins, so $hi = 2$. Player 5 goes in front of 0: $2, 4, 5, 0, 1$. Player 3 loses to the last player 1, so the path is $2 \to 4 \to 5 \to 0 \to 1 \to 3$.
:::

::: solution exr:ogr-transitive
(a) Take a path through all players (@thm:ogr-redei), $v_1 \to v_2 \to \dots \to v_n$. We show by induction on $j \ge 2$ that $v_1 \to v_j$. This holds for $j = 2$. If $v_1 \to v_j$ and $v_j \to v_{j+1}$, then $v_{j+1} \to v_1$ would give the cycle $v_1 \to v_j \to v_{j+1} \to v_1$, so $v_1 \to v_{j+1}$. (b) The same argument from $v_i$ shows that $v_i$ beats every later player. Then the score of $v_i$ is $n - i$, and the scores are $0, 1, \dots, n - 1$. (c) This is the argument of @chk:ogr-tournaments: the player with score $n - 1$ beats everyone, the player with score $n - 2$ beats everyone except the first, and so on. Each player beats exactly the later players, and there is no cycle of three players.
:::

::: solution exr:ogr-label-small
For $K_4$ on $1, 2, 3, 4$, one walk from 1 is $1 \to 2 \to 3 \to 1 \to 4 \to 2$ with the labels 1 to 5. It stops at 2. The last edge $3 4$ gets the label 6, by a walk from 3. The vertex 1 has the labels $1, 3, 4$; the vertex 2 has $1, 2, 5$; the vertex 3 has $2, 3, 6$; the vertex 4 has $4, 5, 6$. Each set contains two consecutive numbers. For $C_5$, one walk goes round the whole cycle with the labels 1 to 5; each vertex has two consecutive labels, and the start has $1$ and $5$.
:::

::: solution exr:ogr-goodman-values
For $n = 10$: $120 - 5 \cdot 20 = 20$. For $n = 11$: $165 - \frac{11}{2} \cdot 25 = 27.5$, so 28. For $n = 12$: $220 - 6 \cdot 30 = 40$. This is $40/220 = 2/11$ of all triangles, a little less than a quarter.
:::

::: solution exr:ogr-cards-three
(a) A hand has 3 choices of the hidden card and 2 orders of the other two, so degree $3! = 6$. A list of two cards is in each hand that adds one of the other $N - 2$ cards, so degree $N - 2$. (b) For $N = 8$ every degree is 6, and @lem:ogr-degree-hall gives a matching that covers the hands. There are $\binom{8}{3} = 56$ hands and $8 \cdot 7 = 56$ lists, so the matching is perfect, and each list is used once. (c) For $N = 9$ there are $\binom{9}{3} = 84$ hands and only $9 \cdot 8 = 72$ lists.
:::

::: solution exr:ogr-complement-connected
Suppose $G$ is not connected, and let $u$ and $v$ be two vertices. If they lie in different components of $G$, they are not joined in $G$, so they are joined in the complement. If they lie in the same component, take a vertex $w$ in another component. Then $u$ and $v$ are both not joined to $w$ in $G$, so $u - w - v$ is a path in the complement. So the complement is connected.
:::

::: solution exr:ogr-three-cycle
Take a cycle with the least number $k$ of players, $v_1 \to v_2 \to \dots \to v_k \to v_1$. Suppose $k \ge 4$. If $v_3 \to v_1$, then $v_1 \to v_2 \to v_3 \to v_1$ is a cycle of three players. Otherwise $v_1 \to v_3$, and $v_1 \to v_3 \to \dots \to v_k \to v_1$ is a cycle of $k - 1$ players. Both contradict the choice of $k$, so $k = 3$. A tournament with no cycle of three players then has no cycle at all, and the definition of transitive is satisfied.
:::

::: solution exr:ogr-king-source
(a) $W$ is not empty, since $x$ does not beat every player. Let $y$ be a king of the tournament on $W$, which exists by @prop:ogr-king. Then $y$ reaches each player of $W$ in at most two steps. It beats $x$. And for each player $z$ that $x$ beats, $y \to x \to z$. So $y$ is a king of the whole tournament, and $y \ne x$. (b) Start with the king $x$ of the largest score, and let $y$ be the king of part (a). Apply part (a) to $y$: the players that beat $y$ contain a king $z$ of the whole tournament. Then $z$ beats $y$, so $z \ne y$. Also $y$ beats $x$, so $x$ does not beat $y$, and $z \ne x$. So $x$, $y$ and $z$ are three different kings.
:::

::: solution exr:ogr-rademacher
(a) With $m = n^2/4 + 1$, we have $4m - n^2 = 4$, and the bound is $t \ge 4m/(3n) = (n^2 + 4)/(3n) > n/3$. (b) For $n = 4$ the bound is $20/12 = 5/3$, so at least 2 triangles. The graph $K_4$ less one edge has 5 edges and exactly 2 triangles.
:::

::: solution exr:ogr-landau-necessary
The $k$ players with the smallest scores play $\binom{k}{2}$ games among themselves, and each game gives a win to one of them. So the sum of their scores is at least $\binom{k}{2}$. For $k = n$ the sum counts every game once, so it equals $\binom{n}{2}$.
:::

::: solution exr:ogr-gallai-odd
Let $G^+$ be $G$ with the new vertex $w$. By @thm:ogr-gallai-even its vertices split into $A^+$ and $B$, with all degrees even inside each set. Name the sets so that $w \in A^+$, and let $A = A^+ \setminus \{w\}$. The set $B$ does not contain $w$, so the degrees inside $B$ are the same in $G$ as in $G^+$, and they are even. A vertex $u \in A$ is joined to $w$, so its degree inside $A$ in $G$ is its degree inside $A^+$ in $G^+$ less 1. This is odd.
:::

::: solution exr:ogr-even-half
(a) By @thm:ogr-gallai-even the vertices split into $A$ and $B$ with all degrees even inside each. One of the two sets has at least $n/2$ vertices. (b) In the path $1 - 2 - 3 - 4 - 5$, the set $\{1, 3, 5\}$ has no edge inside, so all its degrees are 0. In the triangle, two vertices induce one edge with degrees 1. So the induced subgraphs with all degrees even are the empty one, the three single vertices, and the whole triangle.
:::

::: solution exr:ogr-timetable-run
The degrees are 3, 3, 3 for the teachers and 2, 2, 2, 3 for the classes, so the largest degree is 3. One timetable with three periods is the following. Period 1: $t_1$ with $c_1$, $t_2$ with $c_2$, $t_3$ with $c_4$. Period 2: $t_1$ with $c_2$, $t_2$ with $c_4$, $t_3$ with $c_3$. Period 3: $t_1$ with $c_3$, $t_2$ with $c_1$, $t_3$ with $c_4$. In each period the three classes are different.
:::

::: solution exr:ogr-cheney-run
(a) The spades are 2 and K. Clockwise from K, the rank 2 is 2 steps ahead (A, 2). So the assistant hides 2♠ and shows K♠ first. The other cards are 5♥ (low), 9♦ (middle) and 10♣ (high), and the number 2 is low-high-middle. The assistant shows K♠, 5♥, 10♣, 9♦. (b) The first card is 6♦. The other cards are 3♥ (low), 8♣ (middle) and Q♠ (high), shown middle-low-high, which is 3. The hidden card is 3 steps after 6 in diamonds, the nine of diamonds.
:::

::: solution exr:ogr-piles
(a) Take the 13 piles as one side and the 13 ranks as the other, with one edge for each card, between its pile and its rank. Each pile has 4 cards and each rank has 4 cards, so the multigraph is 4-regular. @lem:ogr-degree-hall gives a perfect matching, which picks one card from each pile with all ranks different. (b) By @prop:ogr-timetable the edges split into 4 matchings. Each has 13 edges, since the multigraph has 52 edges and a matching has at most 13. So each matching is perfect, and each is a choice as in part (a).
:::

::: solution exr:ogr-random
A count by brute force tries the $5! = 120$ orders of the players for each tournament. The counts that occur are $1, 3, 5, 9, 11, 13$ and $15$, all odd, and the largest is 15. Exactly 120 tournaments have one path: these are the transitive tournaments, one for each order of the five players.
:::

::: hint exr:ogr-camion
First find a cycle. If $u \to v$, then $v$ reaches $u$ along a path, and with the game $u \to v$ this path closes a cycle. Take a longest cycle $C$, and suppose a player is not on it. If some player $v$ off $C$ beats one player of $C$ and loses to another, then going round $C$ there are consecutive players $c_i \to c_{i+1}$ with $c_i \to v \to c_{i+1}$, and $v$ fits in between. Otherwise each player off $C$ beats all of $C$ or loses to all of $C$. Both kinds exist, because players of $C$ reach the players off $C$, and the players off $C$ reach $C$. A path from a player that loses to all of $C$ back to $C$ gives a game $\ell \to b$, where $\ell$ loses to all of $C$ and $b$ beats all of $C$. Then $c_1 \to \ell \to b \to c_3 \to \dots$ replaces $c_2$ by two players, a longer cycle.
:::

::: solution exr:ogr-k4-free
Use induction on $n$ in steps of three. For $n \le 3$, a graph has at most $\binom{n}{2} \le n^2/3$ edges. Let $n \ge 4$. If the graph has no triangle, @prop:ogr-triangle gives at most $n^2/4$ edges. Otherwise take a triangle $T$. No other vertex is joined to all three vertices of $T$, since that would make a $K_4$. So at most $2(n - 3)$ edges join $T$ to the rest, and $T$ has 3 edges inside. The rest has no $K_4$ and at most $(n - 3)^2/3$ edges. In total
$$ e \le \frac{(n - 3)^2}{3} + 2(n - 3) + 3 = \frac{n^2 - 6n + 9 + 6n - 18 + 9}{3} = \frac{n^2}{3} . $$
For $n = 3k$, split the vertices into three sets of $k$ and join each two vertices in different sets. A $K_4$ would need two vertices in one set. The graph has $3k^2 = n^2/3$ edges.
:::

::: solution exr:ogr-cards-general
Let $X$ be the hands of $k$ cards and $Y$ the lists of $k - 1$ different cards in order, joined as in @prop:ogr-card-trick. A hand has $k$ choices of the hidden card and $(k - 1)!$ orders, so degree $k!$. A list has degree $N - k + 1$. If $N \le k! + k - 1$, then $N - k + 1 \le k!$, and @lem:ogr-degree-hall gives the strategy. If $N > k! + k - 1$, then
$$ \frac{\lvert X \rvert}{\lvert Y \rvert} = \binom{N}{k} \frac{(N - k + 1)!}{N!} = \frac{N - k + 1}{k!} > 1 , $$
so no matching covers $X$.
:::

::: solution exr:ogr-goodman-sharp
A blue triangle would need three vertices with each two in different sets, which is impossible with two sets. A red triangle lies inside one set, so there are $2 \binom{k}{3}$ monochromatic triangles. On the other side, $(2k - 1)^2/4 = k^2 - k + 1/4$, so the floor is $k^2 - k$, and
$$ \binom{2k}{3} - k (k^2 - k) = \frac{2k (2k - 1)(k - 1)}{3} - k^2 (k - 1) = \frac{k (k - 1)(k - 2)}{3} = 2 \binom{k}{3} . $$
So the colouring attains the bound.
:::
