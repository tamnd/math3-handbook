---
title: What is known
---

## Coins that can be removed, and coins that stay

D4 Chapter 11 removes the coins from another algorithm on cuts. A uniformly random cut of a graph with $m$ edges has $m/2$ edges in expectation, and the method of conditional expectations (@def:drnd-conditional-method) turns this into a deterministic algorithm. It places the vertices one by one, each on the side that keeps the conditional expectation at least $m/2$, and it finds a cut with at least $m/2$ edges in $O(n + m)$ steps (@thm:drnd-max-cut). The method works there because the conditional expectation is easy to compute: given the sides of the first vertices, each edge with an end not yet placed is cut with probability $1/2$.

The same method fails on @alg:mcut-contract for a plain reason. After some rounds, the state of the algorithm is the partition of the vertices into groups. To choose the next edge well, we would need the probability that the rest of the run returns a minimum cut, from each state that the next round can reach. The exact computation of @ex:mcut-bridge does this with a table over the reachable partitions, and the number of partitions of $n$ vertices is the Bell number $B_n$. It is 4140 for $n = 8$ and 115975 for $n = 10$, and it grows faster than $c^n$ for each constant $c$. So this direct form of the method gives no fast algorithm. Deterministic algorithms of other kinds also find a minimum cut: the $n - 1$ flows of Section 1.2 and the methods named in the notes.

## Checking an answer

A Monte Carlo algorithm for the minimum cut returns a cut, but no proof that it is minimum. For a cut of size $k$, one proof is a list of $n - 1$ flows of value at least $k$, from a fixed vertex $s$ to each other vertex. By the easy half of @thm:flw-max-flow-min-cut, the value of a flow from $s$ to $t$ is at most the size of each cut that separates $s$ from $t$. So each such cut has at least $k$ edges, and each cut separates $s$ from some $t$. Such a list is easy to check, but to find it we must compute the $n - 1$ flows of Section 1.2. So @prop:mcut-check-restart, which needs a fast check that uses only the input and the answer, gives no fast Las Vegas algorithm here.

## A minimum cut in near-linear time

Karger later found a minimum cut in a different way, with trees in place of contractions [@karger2000]. The theorem below is stated without proof. In it, $G$ is an undirected graph with weights on the edges, with $n$ vertices and $m$ edges, and a cut is minimum if the sum of the weights of its edges is the least.

::: theorem thm:mcut-karger-near-linear (Karger, 2000) {lean="none: a cited result, stated without proof in the book"}
There is a Monte Carlo algorithm that finds a minimum cut of $G$ with constant probability in $O(m \log^2 n + n \log^3 n)$ steps, and with high probability, in the words of the paper, in $O(m \log^3 n)$ steps.
:::

The algorithm samples the edges, as in @exr:mcut-sampling, and packs spanning trees in the sample. A minimum cut has few edges in some of these trees, at most two in a random tree of the packing with constant probability. For a given tree, a second algorithm finds the smallest cut that has at most two edges in that tree. The same paper gives a simpler algorithm that finds all minimum cuts with high probability in $O(n^2 \log n)$ steps [@karger2000, Theorem 6.2]. It also sharpens @prop:mcut-near-minimum: for each constant $\alpha$, the number of $\alpha$-minimum cuts is $O(n^{\lfloor 2\alpha \rfloor})$ [@karger2000, Lemma 3.2]. Like the contraction algorithm, these algorithms are Monte Carlo algorithms. Their answer comes with no certificate that it is minimum, and the paper says so.

## Weights

Many networks have weights on the edges: a capacity, or the count of parallel lines. Let each edge $e$ have a weight $w(e) > 0$, and let the size of a cut be the sum of the weights of its edges. Contraction works as before if line 3 of @alg:mcut-contract picks each edge with probability $w(e)/W$, where $W$ is the sum of the weights of the edges left. If the weights are whole numbers, this is the same as $w(e)$ parallel edges, and @thm:mcut-karger holds as it is. @exr:mcut-weighted proves it for all positive weights.

For example, let a triangle on $a$, $b$, $c$ have the weights $w(ab) = 10$ and $w(bc) = w(ca) = 1$. The cuts of $\{a\}$ and $\{b\}$ weigh 11, and the cut of $\{c\}$ weighs 2, so it is the minimum cut. One weighted contraction returns it exactly when it picks $ab$, with probability $10/12 = 5/6$. A uniform pick that ignores the weights gives only $1/3$, the bound $2/(3 \cdot 2)$ of @thm:mcut-karger.

## What comes next

The contraction algorithm makes one kind of random choice again and again: a uniform edge, one at a time. The next chapter studies random choices that spread a load. Balls are thrown into bins, and the questions are how full the fullest bin gets and how much two choices for each ball help. Its tool is the Chernoff bound for sums of independent coins, which also gives the steps of @exr:mcut-sampling.
