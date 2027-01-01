---
title: Schemes and samplers
---

A *counting problem* gives for each instance $x$ a finite set $\Omega(x)$, the set of solutions, and asks for $f(x) = |\Omega(x)|$. The instance is a string, such as the code of a graph, and $|x|$ is its length. For matchings, $x$ is a graph $G$ and $\Omega(x) = \mathcal{M}(G)$. A *sampling problem* asks for a random element of $\Omega(x)$ with the uniform law, or with a law close to it.

## Approximation schemes

::: definition def:cntg-fpras (Approximation scheme) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
A *randomized approximation scheme* for $f$ is a randomized algorithm that takes an instance $x$ and a number $\varepsilon \in (0, 1]$ and outputs a number $Z$ with
$$
\mathbb{P}\big((1 - \varepsilon) f(x) \le Z \le (1 + \varepsilon) f(x)\big)
    \ge \tfrac34 .
$$
It is a *fully polynomial randomized approximation scheme* if its running time is bounded by a polynomial in $|x|$ and $1/\varepsilon$.
:::

This is the approximation scheme of D14 Chapter 7, which writes the accuracy as $1/e$ for an integer $e$; the two forms give the same class of functions. If $f(x) = 0$, the scheme must output $0$ with probability at least $\frac34$. The bound $\frac34$ is not important. Run the scheme $2k + 1$ times, with independent random bits, and output the median $M$ of the outputs. If $2k + 1 \ge 8 \ln(1/\delta)$, then
$$
\mathbb{P}\big((1 - \varepsilon) f(x) \le M \le (1 + \varepsilon) f(x)\big)
    \ge 1 - \delta ,
$$
by the median trick (@prop:bins-median-trick) with $\theta = f(x)$ and the error $\varepsilon f(x)$. So the cost of a small probability of failure is a factor $O(\ln(1/\delta))$ in time. We say that an algorithm gives an $(\varepsilon, \delta)$ estimate of $f(x)$ if its output lies in $[(1 - \varepsilon) f(x), (1 + \varepsilon) f(x)]$ with probability at least $1 - \delta$.

::: pitfall pit:cntg-additive (An additive error is not enough)
For a formula in $n$ variables, the plain Monte Carlo estimator (@def:monte-carlo-estimator) draws $N$ uniform assignments and outputs $2^n$ times the share of those that satisfy the formula. Its error is about $2^n/\sqrt{N}$ (@thm:monte-carlo-error). This is a small error compared with $2^n$, but not compared with $f(x)$ when $f(x)$ is small. For the formula $x_1 \wedge \dots \wedge x_n$, with one solution, the estimate is $0$ with probability $(1 - 2^{-n})^N$, which is close to $1$ unless $N$ is of the order $2^n$ (@exr:cntg-plain-monte-carlo).
:::

## Almost uniform samplers

We measure the distance of a law from the uniform law in total variation (@def:total-variation). A sampler may fail, and then it outputs a symbol $\bot$ that is not a solution. So its law $\nu$ is a law on $\Omega(x) \cup \{\bot\}$, and we compare it with the uniform law $u$ on $\Omega(x)$, seen as a law on the same set.

::: definition def:cntg-fpaus (Almost uniform sampler) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the law of the output as a PMF"}
An **almost uniform sampler** for $\Omega$ is a randomized algorithm that takes an instance $x$ and a number $\delta \in (0, 1)$, the tolerance, and outputs an element of $\Omega(x) \cup \{\bot\}$ whose law $\nu$ satisfies $d_{TV}(\nu, u) \le \delta$ when $\Omega(x) \ne \emptyset$. When $\Omega(x) = \emptyset$ it outputs $\bot$. It is a **fully polynomial almost uniform sampler** if its running time is bounded by a polynomial in $|x|$ and $\ln(1/\delta)$.
:::

The two definitions differ in how the time grows with the accuracy: as a polynomial in $1/\varepsilon$ for counting, but in $\ln(1/\delta)$ for sampling. Jerrum stresses that this is deliberate [@jerrum2003, Remarks 3.2]. The relative error of a count can be made smaller only at a high cost: with independent samples, the error of a mean falls like $1/\sqrt{N}$. A law, in contrast, can be brought close to uniform at a low cost: a Markov chain approaches its stationary law at an exponential rate.

::: example ex:cntg-glauber-sampler (Glauber dynamics is an almost uniform sampler)
Let $G$ have $n$ vertices and the largest degree $\Delta \ge 1$, and let $q > 2\Delta$. Find a proper colouring with the greedy method, run Glauber dynamics from it for
$$
T(\delta) = \Big\lceil \frac{q - \Delta}{q - 2\Delta} \, n \big(\ln n
    + \ln \tfrac1\delta\big) \Big\rceil
$$
steps, and output the state. By @thm:mcmc-colourings the law of the output is within $\delta$ of the uniform law on the proper $q$-colourings. Each step costs $O(q)$, and $(q - \Delta)/(q - 2\Delta) \le \Delta + 1$. So this is a fully polynomial almost uniform sampler. It is a Monte Carlo algorithm: it always stops after $T(\delta)$ steps, and its output is close to uniform but not exactly uniform.
:::

## Self-reducible problems

The link between counting and sampling needs one more property: the solutions of an instance must split into the solutions of a few smaller instances of the same problem.

::: definition def:cntg-self-reducible (Self-reducible counting problem) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
A counting problem $\Omega$ is **self-reducible** if there are polynomials $d$ and $k$ and a polynomial-time algorithm that does the following for each instance $x$ and each instance $y$ that it reaches from $x$. Either it says that $y$ is a [[leaf]] and gives the set $\Omega(y)$, which has at most one element. Or it gives instances $y_1, \dots, y_j$ with $1 \le j \le k(|x|)$, the *children* of $y$, of length at most $|x|$, and a bijection, computable in polynomial time, from the disjoint union of the sets $\Omega(y_1), \dots, \Omega(y_j)$ onto $\Omega(y)$. Each path of children from $x$ reaches a leaf after at most $d(|x|)$ steps.
:::

The instances reached from $x$ form the *tree of self-reducibility* of $x$. Its depth is at most $d = d(|x|)$, and each node has at most $k = k(|x|)$ children. Each node $y$ satisfies $f(y) = f(y_1) + \dots + f(y_j)$. So the solutions of $x$ correspond one to one to the leaves with one solution: follow the bijections from such a leaf up to the root. The name is the [[self-reducible-counting-problem|self-reducible counting problem]]. D14 Chapter 7 calls a related property downward self-reducibility.

::: example ex:cntg-self-reducible (Three self-reducible problems)

1. Matchings. A node is a graph $H$. If $H$ has no vertices, it is a leaf with one matching, the empty one. Otherwise let $v$ be the least vertex of $H$. Its children are $H - v$ and the graphs $H - v - u$ for the neighbours $u$ of $v$. A matching of $H - v - u$ goes to itself with the edge $vu$ added, and a matching of $H - v$ goes to itself. The depth is at most $n$, and a node has at most $\Delta + 1$ children.
2. Satisfying assignments. A node is a formula $\varphi$ in the variables $x_1, \dots, x_n$ with the first $i$ variables fixed. Its two children fix $x_{i+1}$ to $0$ and to $1$. A node with all $n$ variables fixed is a leaf, with one solution if $\varphi$ is true there and none if it is false.
3. Colourings. A node is a graph with $q$ colours and some vertices already coloured. Its children colour the least uncoloured vertex with each of the $q$ colours. A node with all vertices coloured is a leaf, with one solution if the colouring is proper.
:::

::: example ex:cntg-c4-tree (The tree of the cycle with four vertices)
Let $C_4$ have the vertices $1, 2, 3, 4$ and the edges $12, 23, 34, 41$. It has $7$ matchings: the empty one, the $4$ single edges, and $\{12, 34\}$ and $\{23, 41\}$. The vertex $1$ has the neighbours $2$ and $4$, so the root has three children: the path $2, 3, 4$ with $3$ matchings, the edge $34$ with $2$ matchings, and the edge $23$ with $2$ matchings. Indeed $3 + 2 + 2 = 7$. The path $2, 3, 4$ has the children $\{3, 4\}$, with the edge $34$, and the single vertex $4$. Each branch ends at the graph with no vertices. The tree has $7$ leaves, one for each matching, and the depth $4$ (@fig:cntg-tree).
:::

::: figure fig:cntg-tree {fig=d15-cntg-tree width=0.95}
The tree of self-reducibility of the matchings of $C_4$ from @ex:cntg-c4-tree. Each node is the graph that is left, with its number of matchings; the removed vertices are hollow. A step to the left removes the least vertex $v$. A step to another child removes $v$ and a neighbour $u$, and adds the edge $vu$ to the matching, written on the step. The $7$ leaves are the graph with no vertices, drawn as dots, and the matching under each leaf is the matching that its path builds.
:::

## The chain of edges

For matchings there is also a chain of nested sets. Let $G$ have the edges $e_1, \dots, e_m$ in a fixed order, and let $G_i$ be the graph with the same vertices and the edges $e_1, \dots, e_i$. So $G_0$ has no edges and $G_m = G$. Each matching of $G_{i-1}$ is a matching of $G_i$, so $\mathcal{M}(G_{i-1}) \subseteq \mathcal{M}(G_i)$. Put
$$
\rho_i = \frac{|\mathcal{M}(G_{i-1})|}{|\mathcal{M}(G_i)|}
    \qquad (1 \le i \le m).
$$
Since $|\mathcal{M}(G_0)| = 1$, the product telescopes:
$$
\rho_1 \rho_2 \cdots \rho_m = \frac{|\mathcal{M}(G_0)|}{|\mathcal{M}(G_m)|}
    = \frac{1}{|\mathcal{M}(G)|} .
$$ {#eq:cntg-telescope}

::: proposition prop:cntg-matching-ratios (The ratios for matchings) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
For $1 \le i \le m$ we have $\frac12 \le \rho_i \le 1$. In the tree of @ex:cntg-self-reducible, the child $H - v$ of a node $H$ has at least half of the matchings of $H$.
:::

::: proof
The matchings of $G_i$ that do not contain $e_i$ are the matchings of $G_{i-1}$. Let $B$ be the set of the matchings of $G_i$ that contain $e_i$. The map $M \mapsto M \setminus \{e_i\}$ sends $B$ into $\mathcal{M}(G_{i-1})$, since a subset of a matching is a matching and it misses $e_i$. It is injective, since $M = (M \setminus \{e_i\}) \cup \{e_i\}$. So $|B| \le |\mathcal{M}(G_{i-1})|$ and
$$
|\mathcal{M}(G_i)| = |\mathcal{M}(G_{i-1})| + |B|
    \le 2 \, |\mathcal{M}(G_{i-1})| .
$$
This gives $\rho_i \ge \frac12$, and $\rho_i \le 1$ holds since $\mathcal{M}(G_{i-1}) \subseteq \mathcal{M}(G_i)$. For the tree, the matchings of $H$ that leave $v$ single are the matchings of $H - v$. A matching that covers $v$ contains one edge $vu$, and the map that removes this edge is injective into $\mathcal{M}(H - v)$, by the same argument.
:::

::: example ex:cntg-c4-chain (The chain of the cycle with four vertices)
Take $C_4$ with the edges in the order $12, 23, 34, 41$. Then $G_1$ is one edge with $2$ matchings, $G_2$ is the path $1, 2, 3$ with $3$, $G_3$ is the path $1, 2, 3, 4$ with $5$, and $G_4 = C_4$ has $7$. The ratios are $\frac12, \frac23, \frac35, \frac57$, all in $[\frac12, 1]$, and their product is $\frac17$. @fig:cntg-telescope shows the chain of $K_4$ in the same way.
:::

::: figure fig:cntg-telescope {fig=d15-cntg-telescope width=0.95}
The chain $G_0, G_1, \dots, G_6$ for $K_4$, with the edges added in the order $12, 13, 14, 23, 24, 34$. Below each graph is its number of matchings, and on each arrow the ratio $\rho_i$. The product of the ratios is $\frac{1}{10}$.
:::

The chain of edges has $m$ steps and the tree has the depth $n$, and both have shares of at least $\frac12$. The chain is simpler, since a uniform sample of $\mathcal{M}(G_i)$ is all that we need to estimate $\rho_i$: we count the share of the samples that miss $e_i$.

::: check chk:cntg-schemes

1. A scheme outputs $Z = 9$ for a count $f(x) = 10$. For which $\varepsilon$ is this output inside the interval of @def:cntg-fpras?
2. The root of the tree in @ex:cntg-c4-tree has three children. Which share of the $7$ matchings does the child $C_4 - 1$ have?
:::
