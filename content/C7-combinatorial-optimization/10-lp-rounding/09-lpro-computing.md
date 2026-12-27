---
title: Computing
---

A theorem speaks about the worst case. What happens on an ordinary day? Each algorithm of this chapter hands over a bound for its own run, so we can measure this without knowing the optimum.

## A forest with its proof

The function `SteinerForest` returns the bought edges, the kept edges and all moats, in exact fractions. A test of the result needs no trust in the program. Check that the kept edges connect all pairs, add up the moats that cross each edge and compare with its cost, and divide the cost of the forest by the sum of all moats.

We took $n$ random points in a square, all pairs of points as edges, and $\frac n4$ random pairs that must be connected. So there are $k = \frac n2$ ends. The table has the cost divided by the dual value, for 20 instances of each size.

| $n$ | $k$ | $2 - \frac2k$ | All bought edges, mean | Kept edges, mean | Kept edges, maximum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 4 | 1.500 | 1.672 | 1.268 | 1.449 |
| 16 | 8 | 1.750 | 2.167 | 1.566 | 1.680 |
| 32 | 16 | 1.875 | 2.454 | 1.755 | 1.819 |
| 64 | 32 | 1.938 | 2.814 | 1.858 | 1.895 |

The last step matters: without it the quotient goes above 2. With it the quotient is still near the bound of the theorem. Does this mean that the forests are bad? No. The quotient compares with the dual value and not with the optimum, and both numbers contribute to it. In the plane, the moats often meet when a good part of each edge is paid twice, as for spanning trees.

For set cover we took families of $2n$ random sets on $n$ elements. Each element is in a set with the probability $\frac14$, the costs are 1 to 10, and each element also has a set of its own with the cost 10. The numbers are means over 30 families.

| $n$ | Greedy divided by $L$ | Rounding divided by $L$ |
| ---: | ---: | ---: |
| 5 | 1.065 | 1.000 |
| 10 | 1.100 | 1.029 |
| 20 | 1.160 | 1.682 |

For small families the program often has an integer solution, and then rounding is perfect. For larger ones $f$ grows and with it the number of sets that pass the border $\frac1f$. Greedy stays within 16 percent of the bound, far below $H_k$. In practice one runs several methods, keeps the best result, removes what is not needed, and uses $L$ as a proof of quality.

## The best known ratios

How far can one go? For each problem there are two questions: the best ratio of a polynomial algorithm, and a limit below which no polynomial algorithm can come under some hypothesis. The table has refereed results only.

| Problem | Ratio | Limit | Hypothesis |
| --- | --- | --- | --- |
| Vertex cover | 2 (@thm:lpro-half-integral) | 1.36 [@dinursafra2005] | P $\neq$ NP |
| Set cover, $n$ elements | $H_k$ (@thm:lpro-greedy-set-cover) | $(1 - \varepsilon) \ln n$ [@dinursteurer2014] | P $\neq$ NP |
| Clauses with 3 literals | $\frac78$ (@exr:lpro-three-literals) | $\frac78 + \varepsilon$ [@hastad2001] | P $\neq$ NP |
| Steiner tree | $\ln 4 + \varepsilon < 1.39$ [@byrka2013] | $\frac{96}{95}$ [@chlebikchlebikova2008] | P $\neq$ NP |
| Steiner forest | $2 - 10^{-11}$ [@ahmadi2025] | as for the tree | P $\neq$ NP |
| Facility location, metric | 1.488 [@li2013] | 1.463 [@guhakhuller1999] | stronger than P $\neq$ NP |
| Jobs on machines | 2 (@thm:lpro-scheduling) | $\frac32$ [@lenstrashmoystardos1990] | P $\neq$ NP |

The limit $\frac78 + \varepsilon$ is for clauses with exactly three literals. In the table $\varepsilon$ is any positive number. Under the unique games conjecture, vertex cover has no ratio $2 - \varepsilon$ [@khotregev2008]. For facility location the hypothesis is that not all problems in NP can be solved in $n^{O(\log \log n)}$ steps. The volume D14 explains such limits.

Three claims are from the last weeks before this chapter was written. We looked at them again on December 27, 2026. They were preprints without a referee, and nothing in this chapter uses them. A text of December 14, 2026 claims a ratio a little below $\ln 4$ for the Steiner tree [@hajiaghayi2026]. Another one, of December 17, claims 1.288 for the same problem [@lizeng2026]. A text of November 25 claims a ratio that comes to 1.463 for facility location [@hajiaghayimahdian2026].

::: check chk:lpro-computing
1. In the first table, why can the mean for all bought edges be larger than $2 - \frac2k$ without contradicting the theorem?
2. A run returns a forest with the cost 540 and moats with the sum 300. What do you know about the optimum?
3. Why does the row for the Steiner forest have at least the limit of the Steiner tree?
:::
