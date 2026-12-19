---
title: Model it as a graph
---

An olympiad problem about graphs rarely says "graph". It speaks of people who know each other, cities with flights, players who meet or committees that share members. The first step is a choice: which things are the vertices, and which relation gives the edges. A good choice makes the problem a question about degrees, paths or cycles, and D1 has the tools for these. A poor choice hides the structure. This section shows the step on four problems.

## Vertices, edges and degrees

A [[simple-graph|graph]] has a set of vertices and a set of edges, and each edge joins two different vertices. The [[vertex-degree|degree]] $\deg(v)$ of a vertex $v$ is the number of edges at $v$. The handshake lemma (@thm:handshake) counts the pairs of a vertex and an edge at it in two ways:
$$ \sum_{v} \deg(v) = 2e , $$ {#eq:ogr-handshake}
where $e$ is the number of edges. So the sum of the degrees is even, and the number of vertices of odd degree is even (@thm:odd-degree-even). This parity is often the whole solution.

::: example ex:ogr-nine-people (Nine people, three friends each)
Can each of nine people at a party know exactly three of the others? Take the people as vertices and join two people who know each other. Each degree would be 3, and the sum of the degrees would be $9 \cdot 3 = 27$. This sum is odd, so @eq:ogr-handshake rules it out. Each of nine people can know exactly four others: seat them at a round table, and let each person know the two neighbours on each side.
:::

The vertices need not be the people. Sometimes the people are the edges.

::: example ex:ogr-committees (Committees that share one member)
A club has five committees. Each two committees have exactly one common member, and each member sits on exactly two committees. How many members does the club have? Take the committees as vertices, and draw an edge for each member, between the two committees of that member. Two committees share exactly one member, so each two vertices are joined by exactly one edge. The graph is the [[complete-graph|complete graph]] $K_5$, and the club has $\binom{5}{2} = 10$ members. Each committee has $\deg(v) = 4$ members. With $k$ committees the same model gives $\binom{k}{2}$ members and $k - 1$ members in each committee.
:::

With the members as vertices, the second condition says only that each member lies in two of the five sets, and the count is harder to see. In the model with committees as vertices, each condition of the problem is a property of the graph.

## The four knights

The next puzzle is several centuries old. Its moves look tangled on the board, and a graph untangles them.

::: example ex:ogr-knights (Four knights on a small board)
On a board of three by three cells, two white knights stand in the top corners and two black knights in the bottom corners, as on the left of @fig:ogr-model. A move takes one knight by a knight's move to an empty cell. How many moves are needed to swap the white and the black knights?
:::

Take the nine cells as vertices, and join two cells that are a knight's move apart. A knight on the centre cell $(1, 1)$ has no move that stays on the board, so the centre is a vertex without edges. Each of the eight outer cells has exactly two knight moves, and the moves form one cycle:
$$ (0, 0) \to (1, 2) \to (2, 0) \to (0, 1) \to (2, 2) \to (1, 0) \to (0, 2) \to (2, 1) \to (0, 0) . $$
The right side of @fig:ogr-model draws this cycle as a regular octagon. Number its cells $0, 1, \dots, 7$ in this order. The black knights stand at $0$ and $2$, and the white knights at $4$ and $6$.

::: figure fig:ogr-model {fig=d11-ogr-model}
Left: the board with the white knights (hollow) in the top corners and the black knights (filled) in the bottom corners. The lines join the centres of cells that are a knight's move apart. Right: the same graph drawn as a cycle of eight cells. The knights stand at every second cell, in the order black, black, white, white.
:::

On the cycle, a move takes a knight to a neighbouring cell, and only if that cell is empty. So two knights never pass each other, and the order of the four knights around the cycle never changes. Call the knights $k_1, k_2, k_3, k_4$, at the cells $0, 2, 4, 6$. At the end the black knights $k_1$ and $k_2$ stand at the cells $4$ and $6$. The order around the cycle stays $k_1, k_2, k_3, k_4$, so $k_1$ ends at $4$, $k_2$ at $6$, $k_3$ at $0$ and $k_4$ at $2$. Each knight goes four cells around the cycle, the largest distance on a cycle of length 8. So at least $4 \cdot 4 = 16$ moves are needed.

Sixteen moves are enough. Move $k_4$ one cell forward, from $6$ to $7$, then $k_3$ from $4$ to $5$, then $k_2$ and then $k_1$. Each knight moves into a cell that the knight ahead left one move before. Four such rounds move every knight four cells forward. The program behind @fig:ogr-model confirms both bounds by a breadth-first search. Of the 420 positions of two white and two black knights on the outer cells, 280 can be reached, and the swap needs 16 moves.

## Two steps are enough

The last model of this section has an extremal flavour. Write $\delta(G)$ for the least degree of a graph $G$.

::: proposition prop:ogr-close (One change of planes)
A country has $n \ge 2$ cities. Each city has direct flights, in both directions, to at least $(n - 1)/2$ other cities. Then any two cities are joined by a direct flight or by a route with exactly one change.
:::

::: proof
Take the cities as vertices and the direct flights as edges, so $\delta(G) \ge (n - 1)/2$. Let $u$ and $v$ be two cities with no direct flight. The neighbours of $u$ and the neighbours of $v$ lie among the $n - 2$ other cities, since $u$ and $v$ are not neighbours of each other. Together they number at least $(n - 1)/2 + (n - 1)/2 = n - 1 > n - 2$. By the pigeonhole principle, some city $w$ is a neighbour of both. The route $u \to w \to v$ has one change.
:::

::: lean prop:ogr-close
:::

The bound cannot be lowered much. For even $n$, split the cities into two groups of $n/2$, with direct flights between any two cities of the same group and none between the groups. Each city has $n/2 - 1$ flights, and no route joins the two groups. In the language of D1, @prop:ogr-close says that the graph is [[connected-graph|connected]] and that any two vertices are at distance at most 2.

The same kind of count proves a fact from D1: in each graph on $n \ge 2$ vertices, two vertices have the same degree (@exr:graph-same-degree). Both proofs compare the number of possible values with the number of objects that must take them.

::: check chk:ogr-models
1. Can each of seven people know exactly three others? Can each of eight people?
2. In @ex:ogr-committees with six committees, how many members does the club have, and how many sit on each committee?
3. In @ex:ogr-knights, which two cells are next to the cell $(0, 0)$ on the cycle? Why does no knight ever stand on the centre cell?
4. The cycle $C_6$ has six vertices, each of degree 2. Find two vertices at distance 3. Why does this not contradict @prop:ogr-close?
:::
