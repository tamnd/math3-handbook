---
title: Exercises
---

::: exercise exr:lbl-small-egf {level=1}
1. Find the exponential generating functions of the urns of size at least 2, and of the cyclic permutations of even length.
2. Show that the functions from $[n]$ to $[m]$ form the class $\operatorname{SEQ}_m(\mathcal{U})$, and deduce that their series is $\exp(mx)$.
3. Which labelled class has the series $x \exp x$? Count its objects of size $n$.
:::

::: exercise exr:lbl-involutions-small {level=1 lean=true}
1. List the 10 involutions of $[4]$, grouped by their number of 2-cycles.
2. Compute $t_n$ for $n \le 6$ with the sum in @eq:lbl-involutions, and check the recurrence of @prop:lbl-involutions.
:::

::: lean exr:lbl-involutions-small
:::

::: exercise exr:lbl-connected-small {level=1 compute=true}
1. Draw the 4 connected graphs on $[3]$.
2. For each of the six shapes of @fig:lbl-opening, find the number $s$ of its symmetries, and check that $24/s$ is its number of labelled graphs.
3. Run `ConnectedGraphs` of `examples/D2/labelled` up to $n = 12$, and compute the share of the connected graphs among all graphs for $n = 10$ and $n = 12$.
:::

::: exercise exr:lbl-cycles-three {level=2}
Let $a_n$ be the number of permutations of $[n]$ whose cycles all have length at most 3.

1. Show that $A' = (1 + x + x^2) A$, and deduce $a_{n+1} = a_n + n \, a_{n-1} + n (n - 1) \, a_{n-2}$.
2. Compute $a_n$ for $n \le 7$.
3. Check $a_5$ by counting the permutations of $[5]$ that have a cycle of length 4 or 5.
:::

::: exercise exr:lbl-blocks-two-three {level=2 compute=true}
1. Write the series of the partitions of $[n]$ into blocks of size 2 and 3.
2. Compute their number for $n \le 9$ from the series.
3. Check the value for $n = 6$ by counting the partitions of each type, $2 + 2 + 2$ and $3 + 3$.
:::

::: exercise exr:lbl-no-fixed-maps {level=2 lean=true}
1. Count the mappings of $[n]$ with no fixed point directly.
2. Show that their series is $\exp(-T(x))/(1 - T(x))$, by removing the cycles of length 1 in @thm:lbl-mappings.
3. Check the coefficients of this series for $n \le 3$.
:::

::: lean exr:lbl-no-fixed-maps
:::

::: exercise exr:lbl-zigzag-eight {level=2 compute=true}
1. Write the boustrophedon up to row 8 by hand, and read off $E_n$ for $n \le 9$.
2. Check $E_8 = 1385$ with @eq:lbl-zigzag-recurrence.
3. Run `Boustrophedon` of `examples/D2/labelled` up to $n = 20$. Compare $E_n/n!$ with $2 (2/\pi)^{n+1}$, and describe what you see.
:::

::: exercise exr:lbl-fubini {level=2}
Let $a_n$ be the number of ordered set partitions of $[n]$, with the series @eq:lbl-fubini.

1. Show that $a_n = \sum_{k=1}^{n} \binom{n}{k} a_{n-k}$ for $n \ge 1$, from the series and by a choice of the first block.
2. Compute $a_n$ for $n \le 6$.
3. Show that $a_n = \sum_k k! \, S(n, k)$.
:::

::: exercise exr:lbl-rooted-forests {level=2 lean=true}
1. List the rooted forests on $[2]$ and on $[3]$, and check that there are $(n + 1)^{n-1}$ of them.
2. Describe the bijection from the rooted forests on $[n]$ to the rooted trees on $[n + 1]$ with the root $n + 1$, and explain why the rooted trees on $[n + 1]$ with any root are $n + 1$ times as many.
:::

::: exercise exr:lbl-even-cycles {level=2}
Let $b_n$ be the number of permutations of $[n]$ whose cycles all have even length.

1. Show that their series $B$ satisfies $(1 - x^2) B' = x B$ and $B^2 = 1/(1 - x^2)$.
2. Deduce $b_{2m} = \bigl( 1 \cdot 3 \cdots (2m - 1) \bigr)^2$, and $b_n = 0$ for odd $n$.
3. Compare with @eq:lbl-odd-cycles: for even $n$, the permutations with only even cycles are as many as those with only odd cycles. Check this for $n = 4$ by listing.
:::

::: exercise exr:lbl-exp-formula-proof {level=3}
Prove parts 1 and 3 of @thm:lbl-exponential-formula without @thm:lbl-set-cycle, in two steps.

1. Prove @eq:lbl-exp-recurrence by the part that holds the label $n$.
2. Show that the series $\exp C(x)$ has the constant term 1 and satisfies the same recurrence, and deduce $G = \exp C$.
3. Use the recurrence to compute the series of the connected objects for $g_n = 1$ for all $n$, and name the objects.
:::

::: exercise exr:lbl-dobinski-polynomial {level=3}
Let $B_n(u) = \sum_k S(n, k) \, u^k$, so that $B_n(1) = B_n$.

1. Adapt the proof of @thm:lbl-dobinski to show that $B_n(u) = e^{-u} \sum_{m \ge 0} m^n u^m/m!$ for each real $u > 0$.
2. Check the formula for $n = 2$, where $B_2(u) = u + u^2$.
3. Use the derivative of $\exp(u (\exp x - 1))$ in $x$ to show that $B_{n+1}(u) = u \sum_{k} \binom{n}{k} B_k(u)$.
:::

::: exercise exr:lbl-connected-mappings {level=3 compute=true}
Let $c_n$ be the number of connected mappings of $[n]$.

1. Use @eq:lbl-exp-recurrence with $g_n = n^n$ to compute $c_n$ for $n \le 5$.
2. Check numerically that $c_n = \sum_{k=1}^{n} \frac{n!}{(n - k)!} \, n^{n-k-1}$ for $n \le 8$. Explain the term with $k$ by the number $k$ of cyclic points.
3. Compute the share $c_n/n^n$ for $n = 10, 20, 40$, and compare with $\sqrt{\pi/(2n)}$.
:::

::: exercise exr:lbl-mean-cycles {level=3}
1. Use @thm:lbl-stirling-bgf and @thm:smb-mean-variance to show that a permutation of $[n]$ has on average $H_n = 1 + \frac12 + \dots + \frac1n$ cycles.
2. Show in the same way that the variance of the number of cycles is $H_n - \sum_{k=1}^{n} 1/k^2$.
3. Show by linearity of expectation that the mean number of cycles of length $k$ is $1/k$ for each $k \le n$, and deduce part 1 again.
:::

::: exercise exr:lbl-andre {level=4 source=andre1879}
Read [@andre1879], where D. André finds the series of the alternating permutations.

1. Find the equation for the series in the note, and compare it with the proof of @thm:lbl-andre.
2. A decreasing binary tree on $[n]$ is a binary tree whose labels decrease along each path from the root. Use the split by the largest label to give a bijection from the permutations of $[n]$ to these trees.
3. Let $n$ be odd. Show that the up-down permutations of $[n]$ correspond to the trees in which each vertex has 0 or 2 children. Draw the 8 such trees on $[5]$ whose root has a left subtree with 3 vertices.
:::

::: exercise exr:lbl-riddell {level=4 source=riddell1953}
Read the parts of [@riddell1953] that count graphs. R. J. Riddell and G. E. Uhlenbeck needed the connected graphs for the expansion of the pressure of a gas.

1. Find the relation between the series of all graphs and of the connected graphs, and compare it with @thm:lbl-connected-graphs.
2. Give each graph the weight $y^e$, where $e$ is its number of edges. Show that the connected graphs then have the series $\log \sum_n (1 + y)^{\binom{n}{2}} x^n/n!$.
3. Find the connected graphs on $[4]$ by their number of edges, and check that those with 3 edges are the $4^2$ trees of Cayley's formula.
:::

::: exercise exr:lbl-gilbert {level=4 source=gilbert1956}
Read [@gilbert1956], where E. N. Gilbert counts the connected graphs on labelled vertices by their number of lines.

1. Compare his recurrence with @eq:lbl-exp-recurrence and with part 2 of @exr:lbl-riddell.
2. Gilbert also counts graphs with loops ("slings") or with several lines between two vertices. Write the series of all such graphs for one of these kinds, and use the exponential formula to count the connected ones on $[3]$.
:::

::: exercise exr:lbl-joyal {level=4 source=joyal1981}
Read the first section of [@joyal1981], where A. Joyal defines a species of structures.

1. State the definition, and explain how the relabelling of @sec:lbl-classes is the transport of structures along bijections.
2. The derivative of a species puts its structures on a set with one extra point. Show that its series is the derivative of the series.
3. Show that the derivative of the cycles is the sequences, with the series $\bigl( \log \frac{1}{1 - x} \bigr)' = \frac{1}{1 - x}$, and explain it by cutting a cycle at the extra point.
:::
