---
title: Count without a list
---

A **matching** of a graph $G$ is a set of edges of which no two have a common end. The empty set is a matching. We write $\mathcal{M}(G)$ for the set of all matchings of $G$, of all sizes, and $|\mathcal{M}(G)|$ for their number. How large is this number, and how do we find it?

::: example ex:cntg-k4 (The matchings of $K_4$)
Let the vertices of $K_4$ be $1, 2, 3, 4$. There is $1$ empty matching, and each of the $6$ edges is a matching with one edge. A matching with two edges covers all four vertices. The vertex $1$ is matched to $2$, $3$ or $4$, and the other two vertices form the second edge. So there are $3$ such matchings, $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$. Three edges would need six vertices. So $|\mathcal{M}(K_4)| = 1 + 6 + 3 = 10$ (@fig:cntg-k4).
:::

For the complete graph $K_n$ the count $a_n = |\mathcal{M}(K_n)|$ satisfies $a_0 = a_1 = 1$ and
$$
a_n = a_{n-1} + (n - 1) \, a_{n-2} \qquad (n \ge 2).
$$
Indeed, in a matching of $K_n$ the vertex $n$ is either single, and then the rest is a matching of $K_{n-1}$, or it is matched to one of the other $n - 1$ vertices, and then the rest is a matching of $K_{n-2}$. This gives $a_2 = 2$, $a_3 = 4$, $a_4 = 10$ and $a_{10} = 9496$. The program `TestNumbersGrid` runs the recursion in exact integers. It finds that $a_{100}$ has $83$ digits, so $a_{100} \approx 2.405 \cdot 10^{82}$. The $10 \times 10$ grid, with $100$ vertices and only $180$ edges, has
$$
2172138783673094193937750015 \approx 2.17 \cdot 10^{27}
$$
matchings, by the same program with a recursion over the rows. No computer can list sets of these sizes.

For $K_n$ and for grids a recursion gives the exact count. For a general graph no fast method is known, and probably none exists. A counting problem is in the class $\#\mathrm{P}$ if it counts the solutions of a problem whose solutions can be checked in polynomial time. Valiant proved that the number of perfect matchings of a bipartite graph, which is the permanent of a matrix with entries $0$ and $1$, is $\#\mathrm{P}$-complete [@valiant1979; @jerrum2003, Theorem 2.2]. The number of all matchings of a graph is also $\#\mathrm{P}$-complete [@jerrum2003, Section 5.1]. So a polynomial-time algorithm for either count would give one for every problem in $\#\mathrm{P}$, and so for every problem in $\mathrm{NP}$. D14 Chapter 7 treats these classes.

So we aim lower. We want a number $Z$ with $(1 - \varepsilon)|\mathcal{M}(G)| \le Z \le (1 + \varepsilon)|\mathcal{M}(G)|$, with a high probability, in time polynomial in the size of $G$ and in $1/\varepsilon$. A relative error is the right goal: it says that $Z$ has about the right number of digits and that the first digits are right.

Here is the idea of the whole chapter. Let $e$ be an edge of $G$, and let $G - e$ be $G$ without $e$. The matchings of $G$ that do not contain $e$ are exactly the matchings of $G - e$. If $M$ contains $e$, then $M \setminus \{e\}$ is a matching of $G - e$, and different $M$ give different $M \setminus \{e\}$. So at most half of the matchings of $G$ contain $e$, and
$$
\frac12 \le \frac{|\mathcal{M}(G - e)|}{|\mathcal{M}(G)|} \le 1 .
$$
A share of at least $\frac12$ is easy to estimate: draw uniform matchings of $G$ and count the share of those that miss $e$. Now remove the edges one by one, down to the graph with no edges, which has exactly one matching. The count of $G$ is the reciprocal of the product of all the shares. For $K_4$ with the edges in the order $12, 13, 14, 23, 24, 34$ the counts of the graphs with the first $i$ edges are $1, 2, 3, 4, 6, 8, 10$, and
$$
\frac{1}{10} = \frac12 \cdot \frac23 \cdot \frac34 \cdot \frac46 \cdot
    \frac68 \cdot \frac{8}{10} .
$$

This plan raises three questions, which the next sections answer. How many samples does each share need, so that the product of the estimates has a small relative error (@sec:cntg-product)? What happens if the samples are only close to uniform, as the samples of a Markov chain are (@sec:cntg-jvv-counting)? And can we go back: does a good counter give good samples (@sec:cntg-jvv-sampling)?

::: check chk:cntg-opening

1. How many matchings does the cycle $C_4$ have?
2. In the chain of $K_4$ above, the fourth share is $\frac46$. Which two matchings of the graph with the edges $12, 13, 14, 23$ contain the edge $23$?
:::
