---
title: What is known
---

To find one good assignment is easy under the condition $e\,p\,(d + 1) \le 1$ of @cor:lll-symmetric. To count the good assignments, or to draw one uniformly, is harder, and partial rejection sampling is exact only on extremal instances.

Guo, Jerrum and Liu extend partial rejection sampling to all instances. In each round their general algorithm draws again a larger set of variables, chosen so that the law of the output stays exact [@guojerrumliu2019]. For independent sets of a graph with a weight on each vertex, this gives an exact sampler for small weights; @exr:alll-hard-core runs it on a path.

Moitra gave a deterministic algorithm that approximately counts the satisfying assignments of some CNF formulas [@moitra2019]. In these formulas each clause has between $k$ and $2k$ variables, each variable is in at most $d$ clauses, and $k$ is at least about $60$ times the logarithm of $d$. Here $k$ and $d$ are constants. The same method gives a randomized sampler that is close to uniform. The existence of a good assignment needs only that $k$ is a little more than $\log_2 d$, so a gap of a constant factor remained.

Two preprints of 2026 claim much weaker conditions. Liu, Wang, Yin, Zhang and Zhou claim algorithms that approximately count and exactly sample the solutions of general constraint satisfaction problems under
$$
4\,e\,p\,(D + 1)^2 \le 1,
$$
where $p$ is the largest probability that a constraint is violated and $D$ is the largest degree of the dependency graph [@liuetal2026]. They also claim that this condition is tight up to constant factors unless NP = RP. Achlioptas claims an approximately uniform sampler under the same condition, with the counting algorithm of Liu, Wang, Yin, Zhang and Zhou as a subroutine [@achlioptas2026]. As of 2026-12-29 neither preprint is refereed, so we give both results as claims.

The next chapter, on Markov chains, gives a second way to sample: start anywhere, make many small random changes, and stop when the law is close to the target.

::: check chk:alll-known

1. Compare the condition $4\,e\,p\,(D + 1)^2 \le 1$ with @eq:lll-symmetric. For a $k$-CNF formula with $p = 2^{-k}$, how many more variables in each clause does it ask for, when $D$ is large?
:::
