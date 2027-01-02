---
title: Long paths
---

@thm:lmkh-lemke-howson bounds the length of a path only by the number of vertex pairs, and this number can grow exponentially in $m + n$. In the examples of @sec:lmkh-algorithm every path was short. Savani and von Stengel showed that this is not the rule: there are games in which every path is long, for every choice of the dropped label [@savanivonstengel2006].

::: theorem thm:lmkh-savani-von-stengel (Savani and von Stengel, stated) {lean="none: stated only"}
For each even $d \ge 2$ there is a nondegenerate $d \times d$ bimatrix game with exactly one Nash equilibrium, and its data have a size polynomial in $d$. The equilibrium has full supports, and for every label $k \in [2d]$ the Lemke-Howson path from $(0, 0)$ has at least $c \varphi^{3d/4}$ steps, where $\varphi = (1 + \sqrt 5)/2$ and $c > 0$ does not depend on $d$ or $k$.
:::

The theorem is Corollary 9 of the paper, and Corollary 4 there gives the unique equilibrium. For odd $d$ the paper adds a strictly dominated strategy for each player to the game of size $d - 1$. The construction takes $P$ and $Q$ to be dual cyclic polytopes, with $2d$ facets in dimension $d$. A vertex of such a polytope is coded by a string of $2d$ bits, with a $1$ for each facet that contains the vertex. Gale's evenness condition says which strings with $d$ ones are vertices: each maximal block of the form $0 1 \cdots 1 0$ has even length. The facets of $P$ carry the labels $1, \dots, 2d$ in order, and the facets of $Q$ carry them with most pairs of neighbors exchanged. Each step of the path flips two bits, and the paper follows the bit strings along the paths.

The lengths are Fibonacci numbers. Let $f_0 = 1$, $f_1 = 2$ and $f_{t + 1} = f_t + f_{t - 1}$, and let $N(d, k)$ be the length of the path with the dropped label $k$. The paper proves that
$$ N(d, 1) = f_{3d/2} - 1 , $$
and this is the longest path. For $d = 2, 4, 6$ it gives $4$, $20$ and $88$ steps. The paths with the dropped label $3d/2$ are about the shortest, and their lengths are $4, 10, 16, 42, 68, 178$ for $d = 2, 4, \dots, 12$, twice the Fibonacci numbers with every third one left out [@savanivonstengel2006, Section 3]. They grow like the square root of the longest lengths. For $d$ divisible by $4$ the label $d/2$ gives a path that is two steps shorter, as the paper notes there. @fig:lmkh-long-path shows both lengths.

::: figure fig:lmkh-long-path {fig=c21-lmkh-long-path width=0.7}
The lengths of the Lemke-Howson paths in the games of Savani and von Stengel, against the size $d$, on a logarithmic scale. The upper points are the longest paths, $N(d, 1) = f_{3d/2} - 1$; the lower points are the paths with the dropped label $3d/2$. Both grow exponentially. The numbers are from Section 3 of the paper.
:::

The unique equilibrium has full supports, so support enumeration finds it fast if it tries the large supports first. The paper closes this way out too. In its Section 4 it builds games of size $d \times 2d$ in which every Lemke-Howson path is still exponentially long. In these games support enumeration, with the columns in a random order, tests an exponential number of supports on average. No known method finds an equilibrium of every bimatrix game in polynomial time. @sec:lmkh-ppad gives a reason to think that none exists.

::: check chk:lmkh-long-paths
1. Compute $N(8, 1)$ from the formula of the text.
2. The game of @thm:lmkh-savani-von-stengel has one equilibrium. Why does @prop:lmkh-odd not contradict this?
3. Why does the unique equilibrium of the theorem not make the game hard for support enumeration?
:::
