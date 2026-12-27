---
title: Good enough?
---

Three people each have a problem that is too hard for them.

- The first one packs a bag. Each item has a weight and a value, and the bag holds a fixed weight. This is the [[knapsack-problem|knapsack problem]].
- The second one divides the vertices of a graph into two sides. Many edges shall run between the sides. This is [[max-cut|MAX-CUT]].
- The third one plans a tour through $n$ cities with given distances. This is the [[travelling-salesman-problem|travelling salesman problem]].

Each problem has the same decision form: is there a solution of value at least $k$, or a tour of length at most $k$? All three questions are $\mathrm{NP}$-complete (@cor:ckl-knapsack-partition and @cor:ckl-tsp for the bag and the tour, @thm:inap-apx-hard for the cut). So if $\mathrm{P} \neq \mathrm{NP}$, none of the three people finds the best solution with a fast method for all inputs. As decision problems they look the same.

Now the three ask for less. The solution need not be the best one, but it must come with a promise about its value.

*The bag.* You name an error, say one percent. Then a fast algorithm finds a packing with at least $99$ percent of the largest value. For a smaller error the algorithm needs more time, but each error $\varepsilon > 0$ can be reached (@prop:inap-knapsack).

*The cut.* Half of all edges is easy: put one vertex after the other on the side where it cuts more of the edges to the earlier vertices. No cut has more than all edges, so this is at least half of the best one. Section 12.8 reaches $87.8$ percent with vectors on a sphere. But there is a number below $100$ percent that no fast algorithm can promise if $\mathrm{P} \neq \mathrm{NP}$.

*The tour.* Here nothing can be promised. If the distances are arbitrary and $\mathrm{P} \neq \mathrm{NP}$, then no fast algorithm finds tours that are at most a hundred times too long, or a million times (@prop:inap-tsp).

@fig:inap-scale puts these problems and some others on one line. The number is the part of the best value that is reached. For a problem in which small values are good, we divide the other way: a tour with twice the least length reaches the part $\frac12$.

::: figure fig:inap-scale {fig=d14-inap-scale width=1}
Seven problems and the part of the optimum. The dark bars show what an algorithm of this chapter or of an earlier book reaches. The hatched bars show what the results of this chapter exclude, if $\mathrm{P} \neq \mathrm{NP}$. For cliques and tours the part goes to $0$ for large inputs.
:::

What makes the difference? $\mathrm{NP}$-completeness is about one step: the value $k$ or the value $k - 1$. The usual reductions keep only this step. An algorithm that is wrong by one percent does not see it. To exclude such an algorithm we need a reduction that leads to two groups of instances with a wide gap between their values. The [[pcp-theorem|PCP theorem]] of Chapter 11 gives a first gap, for $3$-CNF formulas (@cor:pcpg-max-three-sat). In this chapter we carry the gap from problem to problem and make it wider on the way.

::: check chk:inap-opening
1. An algorithm for MAX-CUT always returns a cut with at least $\frac{9}{10}$ of the largest number of edges. For which largest values $k$ does it find a best cut?
2. An algorithm finds tours of at most twice the least length. Which part of the optimum is this on the line of @fig:inap-scale?
3. Why does the answer to "is there a tour of length at most $k$?" for all $k$ give the length of the best tour?
:::
