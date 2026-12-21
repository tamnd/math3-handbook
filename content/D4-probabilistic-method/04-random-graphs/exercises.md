---
title: Exercises
---

::: exercise exr:gnp-isolated-mean {level=1}
Let $p = \ln n / n$. Show that the mean number of isolated vertices of $G(n, p)$ tends to 1. Compute it for $n = 100$ and $n = 1000$.
:::

::: exercise exr:gnp-pendant-triangle {level=1}
Let $H$ be a triangle with one more edge from a vertex of the triangle to a new vertex. Compute $d(H)$ and $m(H)$. Is $H$ balanced? Is it strictly balanced? What is the threshold of the appearance of $H$?
:::

::: exercise exr:gnp-beta-two {level=1}
Find $\beta(2)$ to three digits from $1 - \beta = e^{-2\beta}$, by @alg:gnp-giant-fraction or by bisection. About how many vertices of $G(10^5, 2/10^5)$ lie in the giant component?
:::

::: exercise exr:gnp-edges-chebyshev {level=1}
Let $X$ be the number of edges of $G(n, p)$ and $N = \binom{n}{2}$. Use Chebyshev's inequality to show that $\lvert X - pN \rvert \le 3\sqrt{pN}$ with probability at least $8/9$. Apply it to $G(100, 0.05)$.
:::

::: exercise exr:gnp-union-coupling {level=2}
Let $0 \le p \le p' \le 1$ and let $r$ satisfy $1 - p' = (1 - p)(1 - r)$. Show that the union of $G(n, p)$ and an independent $G(n, r)$ on the same vertices has the law of $G(n, p')$. Deduce part 1 of @prop:gnp-monotone-coupling from this coupling.
:::

::: exercise exr:gnp-bt-decreasing {level=2}
Let $Q$ be a nontrivial decreasing property, and let $Q^c$ be the property of the graphs that are not in $Q$. Show that $Q^c$ is increasing and nontrivial, and deduce from @thm:gnp-bollobas-thomason that $Q$ has a threshold function. How does $\mathbb{P}_p(Q)$ behave on the two sides of it?
:::

::: exercise exr:gnp-edges-poisson {level=2}
Let $p = 2a/n^2$ with a constant $a > 0$. Use @prop:gnp-factorial-moments to show that the number of edges of $G(n, p)$ tends in law to the Poisson law with mean $a$.
:::

::: exercise exr:gnp-degree-one {level=2}
Let $p = (\ln n + \ln \ln n + c)/n$. Show that the mean number of vertices of degree 1 tends to $e^{-c}$, and that the mean number of isolated vertices tends to 0.
:::

::: exercise exr:gnp-gilbert-small {level=2}
Let $C_n$ be the probability that $G(n, p)$ is connected, and $q = 1 - p$. Use the recursion of @rem:gnp-gilbert-recursion to write $C_4$ as a polynomial in $p$ and $q$, and compute $C_4$ at $p = 1/2$. Check the value by counting the connected graphs on 4 labeled vertices: 16 trees, and the graphs with 4, 5 and 6 edges.
:::

::: exercise exr:gnp-cycles-mean {level=2}
Let $0 < c < 1$ and $p = c/n$. Show that the mean number of cycles of $G(n, p)$, of all lengths, is at most $\frac{1}{2} \ln \frac{1}{1 - c}$. Compute this bound for $c = 1/2$, and explain why it does not tend to infinity with $n$.
:::

::: exercise exr:gnp-star-threshold {level=3}
Let $X$ be the number of vertices of degree at least 3 in $G(n, p)$. Without @thm:gnp-subgraph-threshold, show by the first and second moments of $X$ that $n^{-4/3}$ is a threshold function for the property $X \ge 1$. Compare with $m(K_{1,3})$.
:::

::: exercise exr:gnp-components-count {level=2}
Let $p = (\ln n + c)/n$, and let $K$ be the number of components of $G(n, p)$. Show that $K - 1$ tends in law to the Poisson law with mean $e^{-c}$.
:::

::: exercise exr:gnp-unicyclic {level=3}
Let $0 < c < 1$ and $p = c/n$. Show that the mean number of vertices of $G(n, p)$ that lie in components with exactly one cycle and at most $\ln^2 n$ vertices stays bounded as $n \to \infty$. Hint: a connected graph on $k$ vertices with $k$ edges is a spanning tree plus one edge, and $c e^{1 - c} < 1$.
:::

::: exercise exr:gnp-rado-universal {level=3}
Let $R$ be a Rado graph.

1. Show that every finite graph is an induced subgraph of $R$.
2. Show that $R$ minus a finite set of vertices is again a Rado graph.
3. Show that the complement of $R$ is a Rado graph, and so is isomorphic to $R$.
:::

::: exercise exr:gnp-sprinkling {level=3}
Let $c > 1$, $p_2 = 1/(n \ln n)$ and $p_1$ with $1 - c/n = (1 - p_1)(1 - p_2)$, so that $G(n, c/n)$ is the union of $G(n, p_1)$ and an independent $G(n, p_2)$. Suppose that whp every component of $G(n, p_1)$ has at most $K \ln n$ or at least $n^{2/3}$ vertices. Show that whp the edges of $G(n, p_2)$ join all components with at least $n^{2/3}$ vertices into one. Hint: split the large components into two groups, each with at least $n^{2/3}$ vertices, and count the splits.
:::

::: exercise exr:gnp-evolution {level=4 source=erdosrenyi1960}
Read the part of the paper on the giant component. Erdős and Rényi work with $G(n, m)$ and $m \sim cn$, so their critical value is $c = 1/2$. Translate their statement on the largest component for $c > 1$ to $G(n, p)$ with @prop:gnp-models, and compare their method with the exploration of @sec:gnp-giant.
:::

::: exercise exr:gnp-bt-paper {level=4 source=bollobasthomason1987}
Read the proof that every monotone property has a threshold. State the result for the subsets of a finite set that the paper proves, and show that @thm:gnp-bollobas-thomason is the case of the pairs of $n$ vertices.
:::

::: exercise exr:gnp-connected-compute {level=2 compute=true}
Use @alg:gnp-sample and @alg:gnp-components to estimate the probability that $G(n, (\ln n + c)/n)$ is connected, for $n = 1000$, $c = -1, 0, 1$ and 1000 samples each. State the generator and the seed. Compare the estimates with $e^{-e^{-c}}$.
:::

::: exercise exr:gnp-lean-apply {level=2 lean=true}
In Mathlib, `G(V, p)` is the law of the binomial random graph on a finite type `V`. Use `SimpleGraph.binomialRandom_apply` to state the probability of a set `S` of graphs as the law of the edge indicators.
:::
