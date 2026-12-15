---
title: Graphs in olympiad problems
---

Six players meet in a tournament, and each pair plays one game with no draws. @fig:ogr-opening draws each game as an arrow from the winner to the loser. Can we always list all the players so that each player beat the next one on the list? In the figure the list 4, 0, 1, 2, 3, 5 works. Rédei proved in 1934 that such a list exists for every tournament, and the proof is a short induction that a program can run.

::: figure fig:ogr-opening {fig=d11-ogr-opening}
A tournament on six players. There is one arrow between each two players, from the winner to the loser. The coloured arrows form a path through all six players, $4 \to 0 \to 1 \to 2 \to 3 \to 5$, in which each player beat the next.
:::

Most problems in this chapter do not mention graphs. They speak of people who know each other, players who meet, letters about topics and cards in a hand. The first step is to choose the vertices and the edges, and after that step the tools of D1 apply: the handshake lemma, Euler's theorem, Hall's theorem and Ramsey's theorem. The second step is to use them as olympiad problems need them, with a counting idea, an induction or an extremal choice from the earlier chapters.

Section 1 turns word problems into graphs. Section 2 studies tournaments: every tournament has a path through all players, and a player with the most wins reaches every other player in at most two steps. Section 3 shows that many edges force a triangle, and counts the triangles that they force. Section 4 uses parity: the labelling of IMO 1991 and Gallai's split of every graph into two parts with even degrees inside. Section 5 applies Hall's theorem to a card trick and to timetables. Section 6 solves the seventeen correspondents of IMO 1964 and the nine points of IMO 1992.

## Goals

After this chapter you can:

- turn a problem about people, games or objects into a graph, and choose which things are vertices and which are edges;
- find a path through all players of a tournament by insertion, and prove that a player with the most wins is a king;
- prove that more than $n^2/4$ edges force a triangle, and give a lower bound on the number of triangles;
- use the parity of degrees and walks along unused edges, and split the vertices of any graph into two parts with even degrees inside;
- apply Hall's theorem through degrees, as in the card trick of Fitch Cheney and in timetables;
- solve Ramsey-type problems by the split at a vertex and by counting monochromatic triangles.

## Prerequisites

You need the graphs of D1 Chapters 9 to 14: [[vertex-degree|degrees]] and the handshake lemma (@thm:handshake), [[connected-graph|connected graphs]] and [[eulerian-circuit|Eulerian circuits]], [[matching|matchings]] and Hall's theorem, and the [[ramsey-number|Ramsey numbers]] of the party problem. From this volume you need [[proof-by-induction|induction]] in the style of Chapter 1, the [[pigeonhole-principle|pigeonhole principle]] of Chapter 5 and the counts of Chapter 6.
