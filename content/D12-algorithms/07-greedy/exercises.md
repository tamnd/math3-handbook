---
title: Exercises
---

::: exercise exr:grd-intervals-hand {level=1}
Run @alg:grd-interval-scheduling on the intervals $[1, 4)$, $[3, 5)$, $[0, 6)$, $[5, 7)$, $[3, 9)$, $[5, 9)$, $[6, 10)$, $[8, 11)$, $[8, 12)$, $[2, 14)$, $[12, 16)$. Then find the depth and run @alg:grd-interval-partitioning.
:::

::: exercise exr:grd-huffman-hand {level=1}
Build a Huffman code for the letters $a, b, c, d, e, f$ with the frequencies $45, 13, 12, 16, 9, 5$. Give its cost and compare it with a code of fixed length.
:::

::: exercise exr:grd-kraft-sum {level=1}
Compute the Kraft sum of the code $\{00, 01, 100, 101, 110\}$. Is the code a prefix code? Add a code word so that the sum becomes 1, and draw the tree.
:::

::: exercise exr:grd-earliest-start {level=2}
Give three intervals for which the rule "pick the interval that starts first, and repeat" accepts fewer intervals than @alg:grd-interval-scheduling. Can this rule be worse by a factor larger than 2?
:::

::: exercise exr:grd-shortest {level=2}
Give intervals for which the rule "pick the shortest interval, and repeat" is not optimal. Show that this rule always accepts at least half as many intervals as an optimal set.
:::

::: exercise exr:grd-smith-exchange {level=2}
1. Show that Smith's rule (@prop:grd-smith) with all weights 1 runs the shortest job first, and that this order also minimizes the mean finish time.
2. Give jobs for which EDF does not minimize $\sum_j C_j$, and jobs for which the shortest job first does not minimize $L_{\max}$.
3. Give jobs for which EDF does not minimize the number of late jobs.
:::

::: exercise exr:grd-coins-us {level=2}
Show that the greedy rule pays every amount with the fewest coins for the coins $1, 5, 10, 25$. Hint: an optimal way to pay uses at most four coins of 1, at most one coin of 5 and at most two coins of 10. Two coins of 10 exclude a coin of 5.
:::

::: exercise exr:grd-reverse-delete {level=2}
The reverse-delete algorithm takes the edges from the heaviest down and removes each edge that lies on a cycle of the remaining graph. Prove with @prop:grd-cycle-property that it gives the minimum spanning tree when the weights are distinct.
:::

::: exercise exr:grd-ternary-huffman {level=3}
A ternary code uses the digits $0, 1, 2$. Show that an optimal ternary prefix code has a full tree in which each inner node has three children, after adding a letter of frequency 0 if $n$ is even. Extend @alg:grd-huffman to merge three trees at a time, and prove it optimal along the lines of @thm:grd-huffman. What goes wrong for $n = 4$ without the extra letter?
:::

::: exercise exr:grd-any-weights {level=3}
Let the weights $w(e)$ be any real numbers. Show that the greedy algorithm that rejects every element of negative weight returns an independent set of largest weight in a matroid. Show that the greedy algorithm without this change returns a base of largest weight, and use it to find a base of least weight.
:::

::: exercise exr:grd-uniform-transversal {level=3}
1. Show that $U_{k,n}$ is a matroid and give its rank function.
2. Let $A_1, \dots, A_k$ be subsets of $E$. A set $I \subseteq E$ is a partial transversal if its elements can be matched to different sets $A_j$ with each element in its set. Show that the partial transversals form a matroid. Hint: take the symmetric difference of two matchings.
:::

::: exercise exr:grd-unit-jobs {level=3}
Unit jobs $1, \dots, n$ each take time 1, and job $j$ has the deadline $d_j$ and the penalty $w_j \ge 0$, paid when it finishes after $d_j$. Call a set of jobs independent if all of them can finish on time. Show that a set $A$ is independent exactly when $|\{j \in A : d_j \le t\}| \le t$ for each $t$, that these sets form a matroid, and that greedy by decreasing penalty minimizes the total penalty.
:::

::: exercise exr:grd-boruvka-tight {level=3}
For $n = 2^k$, give a graph with distinct weights on which @alg:grd-boruvka needs exactly $k$ phases. Then show that a phase on a planar graph can be followed by a merging of parallel edges that keeps $O(n)$ edges, so that the whole algorithm takes $O(n)$ steps on planar graphs.
:::

::: exercise exr:grd-huffman-paper {level=4 source=huffman1952}
Huffman [@huffman1952] writes the messages in order of probability and states the conditions of an optimum code as a list of rules. Read them and match each rule with a step of @lem:grd-siblings or @thm:grd-huffman. Then follow his treatment of codes with $D$ digits, and check it on the case of @exr:grd-ternary-huffman.
:::

::: exercise exr:grd-edmonds-paper {level=4 source=edmonds1971}
Edmonds [@edmonds1971] describes the convex hull of the independent sets of a matroid by the inequalities $x \ge 0$ and $\sum_{e \in A} x_e \le r(A)$ for all $A$. Read how the greedy algorithm proves this. Check it for $U_{1,2}$ by drawing the polygon in the plane.
:::

::: exercise exr:grd-rado-paper {level=4 source=rado1957}
Rado [@rado1957] proves that choosing by decreasing weight works for every system with his independence axioms. Read his axioms and find the statement that corresponds to the first half of @thm:grd-rado-edmonds. Then show that property 3 of @def:grd-matroid follows from its special case $|J| = |I| + 1$.
:::

::: exercise exr:grd-gale-paper {level=4 source=gale1968}
Gale [@gale1968] shows that the greedy base of a matroid is optimal in a strong sense. Its $r$-th best element is at least as good as the $r$-th best element of any independent set. Compare this with the first half of the proof of @thm:grd-rado-edmonds. Use it to show that the greedy base is optimal for every weight that preserves the order of the elements.
:::

::: exercise exr:grd-mst-history {level=4 source=graham1985}
Graham and Hell [@graham1985] trace the minimum spanning tree to Borůvka [@boruvka1926] and Jarník. Read their account. Write Borůvka's method in the notation of @alg:grd-boruvka, and list the algorithms in their paper that run in $O(m \log \log n)$ steps.
:::

::: exercise exr:grd-english-compute {level=2 compute=true}
Take a long English text, such as a novel from a public archive. Count the 26 letters and the space, ignoring case and other signs. Build a Huffman code with `Huffman`, and compare its mean length in bits per letter with the 5 bits of a fixed code and with the entropy $H$.
:::
