---
title: "The algorithmic local lemma: entropy compression, resampling and exact sampling"
---

A formula has eight clauses in a ring, and each clause shares a variable with its two neighbours. Draw the values with coins, and while some clause is false, draw new values for its variables. The local lemma of D4 says that a good assignment exists, and the algorithm of Moser and Tardos finds one fast. This chapter gives a second proof of a weaker form, which counts bits: a long run would compress random bits, and random bits cannot be compressed.

::: figure fig:alll-clauses {fig=d15-alll-clauses width=0.8}
The ring formula of @ex:alll-ring as a dependency graph. The clause $C_i$ is a vertex, and it shares the variable $x_{2i+1}$ with $C_{i+1}$, with $x_{17} = x_1$. The label of each edge is the shared variable.
:::

Then we ask for more than one good assignment: we want a uniform random one. If two events that share a variable can never happen together, a small change of the algorithm gives exact samples. It draws again the variables of all events that happen, in rounds. This gives uniform sink-free orientations of a graph, and it gives Wilson's algorithm for spanning trees again.

## Goals

After this chapter you can:

- run the resampling algorithm and the procedure Fix by hand, and write the log of a run;
- prove that random bits cannot be compressed, and use this to bound the time of an algorithm;
- prove that Fix stops after fewer than $m + 1$ calls in the mean when each clause meets at most $2^{k-3} - 1$ others;
- compute the sums $q_I$ of Shearer for small dependency graphs;
- prove that partial rejection sampling gives exact samples on extremal instances;
- draw uniform sink-free orientations, and see Wilson's algorithm as partial rejection sampling.

## Prerequisites

From D4 Chapter 5 you need the [[lovasz-local-lemma|local lemma]] (@thm:lll-general, @cor:lll-symmetric), [[event-dependency-graph|dependency graphs of events]] (@def:lll-dependency-graph, @lem:lll-variables) and the [[moser-tardos-algorithm|algorithm of Moser and Tardos]] (@thm:lll-moser-tardos). D12 Chapter 12 gives formulas in [[cnf-sat|conjunctive normal form]]. From P1 you need [[conditional-probability|conditional probability]] (Chapter 2), [[independent-random-variables|independent random variables]] (Chapter 7) and the [[rejection-sampler|rejection sampler]] (Chapter 13). N6 Chapter 7 gives the [[product-measure|product measure]]. From D1 you need [[spanning-tree|spanning trees]] (Chapter 11) and [[independent-set|independent sets]] of a graph (Chapter 13), and D3 Chapter 7 gives [[graph-orientation|orientations]] of a graph. From Chapter 5 you need [[wilson-algorithm|Wilson's algorithm]] with its stacks of arrows (@lem:rwg-popping, @thm:rwg-wilson), and from Chapter 1 the idea of a [[las-vegas-algorithm|Las Vegas algorithm]].
