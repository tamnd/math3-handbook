---
title: Summary
---

- A problem about people, flights or committees becomes a graph problem after a choice of vertices and edges. The handshake lemma makes the sum of the degrees even, so nine people cannot each know exactly three others (@ex:ogr-nine-people). The four knights move on a cycle of eight cells, so they keep their order and need 16 moves (@ex:ogr-knights). A least degree of at least $(n - 1)/2$ puts any two vertices at distance at most 2 (@prop:ogr-close).
- Every tournament has a path through all its players (@thm:ogr-redei). Insertion with a halving search builds the path with about $n \log_2 n$ games (@alg:ogr-insertion). A player with the largest score $s(v)$ reaches every other player in at most two steps, so it is a king (@prop:ogr-king).
- A graph with no triangle has at most $n^2/4$ edges, by induction on the two ends of an edge (@prop:ogr-triangle). A graph with $m$ edges has at least $m (4m - n^2)/(3n)$ triangles, from common neighbours on each edge (@prop:ogr-many-triangles).
- A walk along unused edges gives each vertex two consecutive labels, which settles IMO 1991 (@prop:ogr-imo1991). The vertices of every graph split into two sets with all degrees even inside each, by removing a vertex of odd degree and complementing the edges among its neighbours (@thm:ogr-gallai-even).
- If the degrees on one side of a bipartite multigraph are at least $d$ and on the other side at most $d$, a matching covers the first side (@lem:ogr-degree-hall). This decides the five-card trick: a strategy exists exactly for decks of at most 124 cards (@prop:ogr-card-trick). A bipartite multigraph splits into $\Delta(G)$ matchings, which gives timetables with the least number of periods (@prop:ogr-timetable).
- Seventeen people with three topics have three who write about one topic (@prop:ogr-scientists). Mixed angles count the monochromatic triangles: at least $\binom{n}{3} - \frac{n}{2} \lfloor (n - 1)^2/4 \rfloor$ of them (@prop:ogr-goodman). In IMO 1992, 33 coloured segments among nine points force a triangle of one colour, and 32 do not (@prop:ogr-imo1992).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s(v)$ | the score of a player $v$ of a tournament, the number of players that $v$ beats | @sec:ogr-tournaments |
