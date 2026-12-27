---
title: A tree with all colors
---

Look at @fig:mati-opening again. We call the villages 1 to 6 and the firms *colors*. The lanes are the edges of a graph:

| Edge | a | b | c | d | e | f | g | h | i |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ends | 12 | 14 | 15 | 23 | 25 | 35 | 36 | 45 | 56 |
| Color | 1 | 2 | 3 | 4 | 2 | 1 | 4 | 5 | 4 |

We look for a spanning tree in which no color comes twice. It has five edges, so it uses each of the five colors once.

## The greedy choice fails

Go through the edges from a to i, and take an edge if both rules still hold. The edges a, b, c, d have the colors 1, 2, 3, 4 and contain no cycle. We take them all. Now e has the color 2, which is used. The edge f has the color 1, and g and i have the color 4. The edge h has the new color 5, but it closes the cycle 1, 4, 5. So we are stuck with four edges, and the village 6 has no lane.

::: example ex:mati-two-rules (What each rule says)
The set $\{a, b, c, d\}$ can grow for each rule. If we only want to avoid cycles, we may add $g$ or $i$. If we only want different colors, we may add $h$. But no edge is good for both rules. Compare this with one rule: a forest that is not yet a spanning tree of a connected graph always has an edge that can be added. This is the exchange axiom of a matroid (@def:grd-matroid), and it is lost when we combine two matroids.
:::

## A chain of exchanges

Do not start again. We add $g$, because the village 6 needs a lane. Now the color 4 comes twice, so we take out $d$. The village 3 now hangs on 6 only, and we can join it again by $f$. The color 1 comes twice, so $a$ goes out. The village 2 has lost its last lane, and $e$ brings it back. The color 2 comes twice, so $b$ goes out. At last $h$ joins the village 4, and its color 5 is new. The chain is
$$ g, \ d, \ f, \ a, \ e, \ b, \ h . $$ {#eq:mati-chain}
The letters at the odd places come in, and the others go out. The new set is $\{c, e, f, g, h\}$, on the right of @fig:mati-opening. It is a spanning tree with the colors 3, 2, 1, 4, 5.

Read the chain again, step by step. When we exchange $g$ with $d$, $f$ with $a$ and $e$ with $b$, the colors stay the same. When we exchange $d$ with $f$, $a$ with $e$ and $b$ with $h$, we repair the network. So the exchanges for the two rules take turns. The first edge $g$ is free for the first rule, and the last edge $h$ is free for the second rule. Section 8.6 turns this into an algorithm.

How many solutions are there? The program tried all sets of five edges. Only $\{c, e, f, g, h\}$ and $\{c, e, f, h, i\}$ are spanning trees with all colors. A lucky order of the edges finds one of them, but we cannot know this order before.

## When no tree exists

The firm with the color 1 sells its lane $f$ to the firm with the color 4. Is there still a solution? The program finds only four edges, and here is a reason that needs no program. Take out all lanes of the color 4. These are now $d, f, g, i$. The lanes $a, b, c, e, h$ are left, and they join only the villages 1, 2, 4, 5. The villages 3 and 6 are single. So there are three parts, and we need at least two lanes of the color 4 to join them. But one is allowed.

This argument always works in one direction. If the removal of all edges of $k$ colors leaves more than $k + 1$ parts, then no spanning tree with different colors exists. Is it the only reason? In Section 8.5 we show that it is: if no such tree exists, then some set of colors proves it. The proof is not about colors and trees. It works for any two matroids.

::: check chk:mati-opening
1. Start the chain with $i$ instead of $g$. Which edges go in and out, and which tree do you get?
2. Take the edges in the order from i back to a. Does the greedy choice find a tree with all colors?
3. Now $f$ has the color 4, and the firm 4 may build two lanes. Find a spanning tree that keeps the rules.
4. A connected graph with six vertices has edges of only four colors. Why does it have no spanning tree with different colors? Which $k$ shows it?
:::
