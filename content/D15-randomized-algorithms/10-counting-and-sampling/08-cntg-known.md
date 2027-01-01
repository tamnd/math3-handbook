---
title: What is known
---

The equivalence of this chapter moves the question of counting to the question of sampling. It does not say which problems have a fast sampler. This section puts the methods of the chapter next to some other facts. These are problems where exact counting is easy, problems where even approximate counting is hard, the volume of a convex body, and two recent claims. The statements here have no proofs in this book. Each one names its source.

## Exact counting can be easy

For some problems an exact count takes polynomial time, with no randomness at all. The most famous case is the perfect matchings of a planar graph. Kasteleyn found that, for an orientation of the edges with a parity condition on the cycles, the number of perfect matchings is the square root of a determinant [@kasteleyn1961; @jerrum2003, Theorem 1.11]. An orientation in which each face other than the outer face has an odd number of edges oriented clockwise meets this condition [@jerrum2003, Lemma 1.13]. Every connected plane graph has such an orientation, and it can be built face by face [@jerrum2003, Theorem 1.14]. For the grid graph of an $m \times n$ board this gives the product formula of D3 (@thm:gmx-kasteleyn). The $4 \times 4$ board has $36$ perfect matchings, and its grid graph has $10012$ matchings of all sizes. The second number has no formula of this kind, and the program of @exr:cntg-grid estimates it by a product of ratios.

## Approximate counting can be hard

An approximation scheme also answers the question of decision, since for $\varepsilon < 1$ an estimate within the factor $1 \pm \varepsilon$ of $f(x)$ is $0$ exactly when $f(x) = 0$. So suppose that the question "is $f(x) > 0$?" is NP-complete. Then a fully polynomial randomized approximation scheme for $f$ puts NP into BPP, the class of problems that a randomized algorithm decides in polynomial time with a small error on both sides. A known fact of complexity theory then gives RP $=$ NP [@jerrum2003, Fact 7.3]. Jerrum gives this argument for the Hamilton cycles of a graph, and he states it for all such problems as Fact 7.5. He also notes that for the Hamilton cycles the converse holds, with a deeper argument: if RP $=$ NP, their number has an approximation scheme [@jerrum2003, Remark 7.4]. For the formulas in conjunctive normal form the same argument applies, and @exr:cntg-cnf works out its first step. This is why the scheme of Karp and Luby needs the disjunctive normal form.

The question of decision is not the only obstacle. Every graph has an independent set, the empty one, so the decision is trivial. Yet the number of independent sets of a graph has no fully polynomial randomized approximation scheme unless RP $=$ NP [@jerrum2003, Proposition 7.7]. For graphs of the largest degree $4$, Luby and Vigoda gave a scheme [@jerrum2003, Theorem 7.9]. For the largest degree $1188$ there is none unless RP $=$ NP [@jerrum2003, Proposition 7.11]. So the degree of the graph can move a problem from easy to hard.

From the other side, Stockmeyer studied how hard approximate counting is for the problems in #P, and classified it by the levels of the polynomial hierarchy [@stockmeyer1983]. Results of this kind use an oracle for a hard problem, so they do not give practical algorithms.

## The volume of a convex body

Let $K \subseteq \mathbb{R}^n$ be a convex body, given by a test that says whether a point lies in $K$. Plain Monte Carlo fails here for the reason of @pit:cntg-additive. For the unit ball inside the cube $[-1, 1]^n$, the share of the cube that the ball fills is $\pi^{n/2}/(2^n \, \Gamma(n/2 + 1))$ [@jerrum2003, Chapter 6]. For $n = 20$ this is about $2.46 \cdot 10^{-8}$, so on average about $4 \cdot 10^7$ uniform points of the cube are needed for one point of the ball.

Dyer, Frieze and Kannan gave the first fully polynomial randomized approximation scheme for the volume [@dyerfriezekannan1991; @jerrum2003, Chapter 6]. It uses two ideas of this chapter. A random walk on small cubes inside $K$ mixes in time polynomial in $n$, and so gives almost uniform points of $K$. And the volume is a product of ratios. Take balls $B_0 \subseteq B_1 \subseteq \dots \subseteq B_k$ about one center with $B_0 \subseteq K \subseteq B_k$ and $\mathrm{vol}\, B_{i+1} \le 2 \, \mathrm{vol}\, B_i$. Each ratio $\mathrm{vol}(B_i \cap K)/\mathrm{vol}(B_{i+1} \cap K)$ is then estimated by the share of almost uniform points of $B_{i+1} \cap K$ that lie in $B_i$ [@jerrum2003, Section 6.7]. Jerrum uses the ball walk of Lovász and Simonovits in place of the walk on cubes. @exr:cntg-volume does the case $n = 2$.

## Two claims of 2026

Two preprints of OpenAI, both dated 24 September 2026, are about contingency tables: the matrices of nonnegative integers with given row sums and column sums. The numbers are written in binary, so a table can have entries that are exponentially large in the length of the input. The first preprint claims an exact uniform sampler for these tables with any margins. It stops with probability $1$, and its expected running time is polynomial in the numbers $m$ and $n$ of rows and columns and in $\log_2(N + 1)$, where $N$ is the sum of all entries [@openai2026contsample, Theorem 1.1]. The second preprint claims a fully polynomial randomized approximation scheme for the number of such tables when each entry has its own upper bound [@openai2026contfpras, Theorem 1.1]. Its time is polynomial in the length of the input, $1/\varepsilon$ and $\ln(1/\delta)$. As of 2026-12-31, neither preprint is refereed, and we did not check the proofs. The notes of this chapter say more.

## What comes next

The equivalence leaves one question for each problem: is there a fast sampler? For matchings Chapter 11 gives the answer. It defines a Markov chain on the matchings of any graph and bounds its mixing time by canonical paths. This method sends a unit of flow between each pair of states along chosen paths and counts the load on each move. With @thm:cntg-jvv-counting and the chain of edges of @prop:cntg-matching-ratios, this gives a fully polynomial randomized approximation scheme for the number of matchings. Chapter 12 then turns to the permanent of a matrix with nonnegative entries, the perfect matchings of a bipartite graph, where the chain needs weights.

::: check chk:cntg-known

1. Why does an approximation scheme for the number of Hamilton cycles decide whether a graph has one?
2. The volume of the unit ball in the plane is $\pi$, and the square $[-1, 1]^2$ has the area $4$. What share of uniform points of the square lie in the ball? Compare it with the share for $n = 20$.
:::
