---
title: Beyond the local lemma
---

This section names three directions that start from the chapter: random permutations, list colorings of edges, and the limits of the method.

## Latin transversals

Let $M$ be an $n \times n$ array of entries. A Latin transversal of $M$ is a set of $n$ cells, one in each row and one in each column, with $n$ distinct entries. Such a set is the set of the cells $(i, \pi(i))$ for a permutation $\pi$ of $[n]$.

::: remark rem:lll-latin (Erdős and Spencer)
If no entry of $M$ appears more than $(n - 1)/(4e)$ times, then $M$ has a Latin transversal [@erdosspencer1991].
:::

The proof takes $\pi$ uniform among the $n!$ permutations. For two cells $(i, j)$ and $(i', j')$ with $i \ne i'$, $j \ne j'$ and the same entry, let $A$ be the event that $\pi(i) = j$ and $\pi(i') = j'$. Then $\mathbb{P}(A) = 1/(n(n - 1))$, and $\pi$ gives a Latin transversal when no such event happens. An event of this kind is not independent of the events far from it, since a permutation ties all rows together. So the proof uses @prop:lll-lopsided. Join $A$ to every event whose two cells meet one of the rows $i, i'$ or the columns $j, j'$. Erdős and Spencer proved the hypothesis of @prop:lll-lopsided for this graph by a counting argument with transpositions.

Let each entry appear at most $k$ times. The four lines of $A$ hold at most $4n$ cells, and each of these cells forms an event with at most $k - 1$ other cells. So each event has at most $d = 4n(k - 1)$ neighbors. The symmetric form of @prop:lll-lopsided, with the weights $x = 1/(d + 1)$ as in the proof of @cor:lll-symmetric, asks that $e \, (d + 1)/(n(n - 1)) \le 1$. This holds when $k \le (n - 1)/(4e)$, since then $d + 1 \le 4nk \le n(n - 1)/e$. For example, if each entry appears at most twice, $n \ge 23$ is enough, since $(23 - 1)/(4e) \approx 2.02$.

## List colorings of edges

D3 defined the list chromatic index $\operatorname{ch}'(G)$ (@def:lcol-list-chromatic-index) and stated the list coloring conjecture $\operatorname{ch}'(G) = \chi'(G)$ (@rem:lcol-list-conjecture). Galvin proved it for bipartite graphs (@thm:lcol-galvin). J. Kahn proved in 1996 an asymptotic form: for a simple graph $G$ with maximum degree $\Delta$,
$$ \operatorname{ch}'(G) \le (1 + o(1)) \, \Delta \quad \text{as } \Delta \to \infty . $$
The proof colors the edges in many rounds. In each round every uncolored edge takes a random color from its list, and the local lemma shows that some outcome keeps all lists long and all degrees balanced. The book of Molloy and Reed gives this method of semi-random coloring in full [@molloy2002].

## Limits of the method

The local lemma proves that a good point exists, and in the setting of variables @thm:lll-moser-tardos finds one. The lemma itself needs no variables, as in the example of permutations above. The bounds of this chapter have the form $e \, p \, (d + 1) \le 1$, and @rem:lll-shearer shows that the constant $e$ cannot go down for general events and large $d$, since $(d - 1)^{d - 1}/d^d$ is close to $1/(ed)$. Better results for one problem come from more structure. For $R(3, k)$ the triangle-free process [@bohman2009] and the semi-random method of Kim [@kim1995] give the right order $k^2/\ln k$, a factor $\ln k$ better than @prop:lll-r3k.

The lemma gives only a lower bound on $\mathbb{P}\big( \bigcap_i A_i^c \big)$, which is often exponentially small. Chapter 9 proves Janson's inequality, which gives an upper bound on this probability for events of a special kind. Chapter 8 proves the correlation inequality of Harris, which gives the lower bound $\prod_i \mathbb{P}(A_i^c)$ for increasing events, with no condition on the dependencies.

::: check chk:lll-beyond
1. In the proof of @rem:lll-latin, why is @thm:lll-general not enough?
2. Each entry of a $100 \times 100$ array appears at most 9 times. Does the array have a Latin transversal by @rem:lll-latin?
3. Why does @thm:lll-moser-tardos not apply to random permutations in the form given here?
:::
