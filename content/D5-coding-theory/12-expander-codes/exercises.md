---
title: Exercises
---

::: exercise exr:expc-extended-tanner {level=1}
Add a parity bit to the code of @ex:expc-seven, and add a check of all eight positions to its three checks. Find the degrees in the Tanner graph of this $[8, 4, 4]$ code. Show that no $(2, 4)$-regular graph with 8 positions has this code.
:::

::: exercise exr:expc-rate-36 {level=1}
How many checks has a $(3, 6)$-regular graph with 1200 positions, and what does @prop:expc-ldpc-rate say about the dimension of its code? Answer the same questions for a $(4, 8)$-regular graph.
:::

::: exercise exr:expc-no-unique {level=1}
In the graph of @ex:expc-seven find a smallest nonempty set of positions without a unique neighbour. Then find such a set that is not the set of the letters 1 of a codeword. Why does this not contradict the proof of @thm:expc-distance?
:::

::: exercise exr:expc-flip-seven {level=1}
Run @alg:expc-flip on the graph of @ex:expc-seven. The zero word is sent, and one letter arrives wrong, at position 7. Repeat this for position 3. Which single errors does the algorithm correct? Compare with the syndrome decoder of the $[7, 4, 3]$ code.
:::

::: exercise exr:expc-irregular {level=2}
In a Tanner graph with at least one edge let $\bar{c}$ be the mean degree of the positions and $\bar{d}$ the mean degree of the checks. Prove that the code has rate at least $1 - \bar{c}/\bar{d}$. Half of the positions have degree 2 and half have degree 3, and all checks have degree 5. What is the bound?
:::

::: exercise exr:expc-one-or-two {level=2}
Let $G$ be a $(c, \gamma, \alpha)$ bipartite expander, and let $S$ be a nonempty set of at most $\gamma n$ positions. Prove that more than $(3\alpha - 1)c|S|/2$ checks have one or two edges to $S$. For which $\alpha$ does this say something that @thm:expc-unique does not?
:::

::: exercise exr:expc-inner-checks {level=2}
Let $G$ be a $(c, \gamma, \alpha)$ bipartite expander with checks of degree exactly $d$. At each check we ask that the $d$ letters form a word of an inner code with minimum distance $d_0 \ge 2$, in some fixed order. Prove: if $\alpha \ge 1/d_0$, then each nonzero word of this code has weight more than $\gamma n$. Which statement of the chapter is the case $d_0 = 2$?
:::

::: exercise exr:expc-greedy {level=2}
A program for bit flipping has no queue. After each flip it looks through all positions for the next ready one. Bound its operations for fixed $c$ and $d$. Then describe a program that always flips a position with the largest count of unsatisfied checks, and still takes $O(n)$ operations.
:::

::: exercise exr:expc-lean {level=2 lean=true}
In Lean 4 with Mathlib, let `G` be a $d$-regular graph on a finite nonempty type of vertices. State and prove that $d$ is an eigenvalue of the adjacency matrix over $\mathbb{R}$. Use `SimpleGraph.IsRegularOfDegree.mem_spectrum_adjMatrix`. Then prove directly that the all-ones vector is an eigenvector.
:::

::: exercise exr:expc-compute {level=2 compute=true}
Build a random $(5, 10)$-regular graph with 1000 positions, seed 1, by @alg:expc-random-graph. For each number of errors up to 60, run @alg:expc-flip on 1000 words with random error positions. Plot the fraction of corrected words. Check in each run that the number of flips is at most the number of unsatisfied checks at the start. Then compare the regular graphs with $c = 3, 4, 6, 7$ and $d = 2c$.
:::

::: exercise exr:expc-cycles {level=3}
1. Let all positions of a graph $G$ have degree $c \ge 2$, and let $G$ have a cycle through $s$ positions. Prove that these positions have at most $(c - 1)s$ neighbours.
2. Let $G$ be $(c, d)$-regular with $c \ge 3$, $d \ge 2$ and $n$ positions, and let $b = (c - 1)(d - 1)$. Prove that $G$ has a cycle through at most $2(1 + \log_b n)$ positions.
3. Deduce that for fixed $c \ge 3$, $d \ge 2$, $\gamma > 0$ and $\alpha \ge 1 - 1/c$ no $(c, d)$-regular graph with large $n$ is a $(c, \gamma, \alpha)$ bipartite expander.
:::

::: exercise exr:expc-larger-radius {level=3}
Let $G$ be a $(c, \gamma, \alpha)$ bipartite expander with $\alpha \ge 3/4$, and let $k = \lfloor \gamma n \rfloor$. Prove that the bit flipping algorithm corrects every pattern of at most $(2\alpha - 1)k$ errors. Compare this with half of the distance bound of @thm:expc-distance for $\alpha$ near 1.
:::

::: exercise exr:expc-independent {level=3}
Let $G$ be a $d$-regular graph on $N \ge 2$ vertices with $d \ge 1$, and let $\lambda$ be as in @eq:expc-lambda.

1. Deduce from @lem:expc-mixing that an [[independent-set|independent set]] has at most $\lambda N/d$ vertices.
2. Keep the first coordinate in the proof of the lemma, and improve the bound to $\lambda N/(d + \lambda)$.
3. Show that the bound of part 2 is attained by $K_N$, and by the cycle $C_4$.
:::

::: exercise exr:expc-bipartite-edges {level=3}
Let $G$ be a $d$-regular bipartite graph with $N$ vertices on each side, and let $\lambda \ge 0$ be its second largest eigenvalue. Put letters on its $n = Nd$ edges, with an inner code of relative distance $\delta_0$ at each vertex.

1. Let $S$ be a set of left vertices and $T$ a set of right vertices. Prove that $e(S, T) \le d|S||T|/N + \lambda\sqrt{|S||T|}$.
2. Prove that each nonzero codeword has weight at least $n\delta_0(\delta_0 - \lambda/d)$.
:::

::: exercise exr:expc-peel {level=3}
Let all positions of a graph have degree $c$, and let $S$ be a set of $r \ge 2$ positions with loss $\ell = c|S| - |N(S)|$.

1. Prove that some $i \in S$ has the property that $S \setminus \{i\}$ has loss at least $\ell - \lfloor 2\ell/r \rfloor$.
2. Prove that @alg:expc-expansion finds all sets of size $s$ with loss at least $\ell_s$.
3. In a graph with $c = 5$ we want all sets of 4 positions with at most 13 neighbours. Which losses $\ell_3, \ell_2, \ell_1$ does the algorithm use?
:::

::: exercise exr:expc-paper {level=4 source=sipserspielman1996}
Sipser and Spielman also give a parallel decoder. One round flips all ready positions at the same time. Let $G$ be a $(c, \gamma, 3/4 + \varepsilon)$ bipartite expander with $0 < \varepsilon < 1/4$, and let $k = \lfloor \gamma n \rfloor$. Let $V$ be the set of the $v \ge 1$ wrong positions before a round.

1. Let $A \subseteq V$ be the wrong positions that are not flipped, with $a = |A|$. Prove that $|N(V)| \le cv - ca/4$.
2. Let $B$ be the right positions that are flipped, with $b = |B|$. Prove that $|N(V \cup B)| \le |N(V)| + cb/2$.
3. Let $v \le (1/2 + 2\varepsilon)k$. Prove that $v + b \le k$, and then that fewer than $(1 - 4\varepsilon)v$ positions are wrong after the round.
4. How many rounds are enough? Find the parallel algorithm in the paper, and compare its hypotheses and its fraction of errors with yours.
:::
