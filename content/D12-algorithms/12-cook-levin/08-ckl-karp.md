---
title: Karp's list and hard problems in practice
---

## The tree of reductions

R. M. Karp's paper of 1972 listed 21 problems and proved each NP-complete by a chain of reductions from satisfiability [@karp1972]. The list holds most problems of this chapter: satisfiability with at most three literals in each clause, clique, vertex cover, the chromatic number, the directed and undirected Hamiltonian cycle, a form of knapsack, and partition. It also holds set cover, exact cover, Steiner trees, feedback sets and 0-1 integer programs. @fig:ckl-opening at the start of the chapter shows the part of the tree proved here. In 1979 M. R. Garey and D. S. Johnson collected several hundred NP-complete problems, with their reductions and their known special cases [@garey1979]. Most new problems are now proved NP-complete by a reduction from a problem of that list. The usual choices are 3-SAT, a graph problem of this chapter, or subset sum and partition for problems with numbers.

Each proof in this chapter followed the method of Chapter 11. The reduction always went from the known problem to the new one. Both directions of the equivalence had to be proved. The second direction, from a solution of the new instance back to a satisfying assignment, needed the gadgets to force a clean structure. That was the point of the triangles of @sec:ckl-independent-set, the palette of @sec:ckl-colouring, the buffers of @sec:ckl-hamiltonian and the absence of carries in @sec:ckl-subset-sum.

## What to do with an NP-hard problem

A proof of NP-hardness does not end the work on a problem. It says that no algorithm will be exact, fast in the worst case and general, unless $\mathrm{P} = \mathrm{NP}$. Each way out gives up one of the three.

1. Exact and exponential. The Bellman-Held-Karp table solves the travelling salesman problem in $O(2^n n^2)$ steps instead of $(n-1)!$. Many NP-hard problems have such algorithms with a smaller base of the exponential, and G. J. Woeginger surveyed them in 2003 [@woeginger2003]. U. Schöning's random walk decides 3-SAT with $n$ variables in expected time $O((4/3)^n)$ up to a polynomial factor [@schoning1999].
2. Special cases. The input may have more structure than the general problem. 2-SAT and colouring with two colours are in P. Independent sets in trees take linear time by the table of Chapter 8. Subset sum with small numbers takes polynomial time.
3. Approximation. An algorithm may find a solution within a known factor of the best. A maximal matching gives a vertex cover at most twice the least one. C7 Combinatorial Optimization treats such algorithms, and D25 Probabilistically Checkable Proofs shows that for some problems, such as clique, no good factor is possible unless $\mathrm{P} = \mathrm{NP}$.
4. Heuristics. Solvers based on DPLL, with clause learning, decide many formulas from industry with millions of clauses, although no bound on their time is proved.

## Random formulas

Random formulas show where the hard instances are. Take $n$ variables and $m = rn$ clauses, each with three different variables and random signs. For a small ratio $r$ almost every formula is satisfiable, and for a large one almost none. The Go function `SatisfiableFraction` measures the fraction with `DPLL`.

```go file=examples/D12/sat/random.go region=random-3sat
m := int(ratio*float64(n) + 0.5)
yes := 0
for range trials {
    if _, ok := DPLL(Random3CNF(r, n, m)); ok {
        yes++
    }
}
return float64(yes) / float64(trials)
```

For $n = 20$ and 400 formulas at each ratio, the fraction of satisfiable formulas is 1.000 for $r \le 2.5$, 0.998 at $r = 3$, 0.973 at $3.5$ and 0.863 at $4$. It is 0.532 at $4.5$, 0.263 at $5$, 0.120 at $5.5$, 0.045 at $6$, and 0 at $r = 7.5$ and $8$. The drop becomes sharper as $n$ grows, and its centre moves towards $r \approx 4.27$. S. Kirkpatrick and B. Selman measured this threshold in 1994 and related it to phase transitions in physics [@kirkpatrick1994]. The formulas near the threshold are the hardest for DPLL, since a solver must search long both to find an assignment and to rule all of them out. @exr:ckl-threshold asks you to measure the drop.

::: check chk:ckl-karp
1. Name three problems from Karp's list that this chapter did not treat.
2. Which of the four ways above does the Bellman-Held-Karp algorithm take?
3. Why does DPLL rule out random formulas with ratio $r = 10$ faster than formulas near the threshold?
:::
