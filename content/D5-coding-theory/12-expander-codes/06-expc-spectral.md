---
title: Expansion from eigenvalues
---

To test @eq:expc-expansion directly we must look at all small sets. Eigenvalues of a graph are easy to compute, and they also say how evenly its edges are spread. In this section the positions of the code are the edges of a graph, as in the work of R. M. Tanner [@tanner1981].

## A lemma on edge counts

Let $G$ be a $d$-regular graph on $N \ge 2$ vertices, without loops and double edges. Its [[adjacency-matrix|adjacency matrix]] $A$ is symmetric, so it has $N$ real [[eigenvalue|eigenvalues]] $\lambda_1 \ge \dots \ge \lambda_N$ (@thm:spectral-real). Each row of $A$ has the sum $d$, so the all-ones vector $\mathbf{1}$ is an eigenvector for $d$. No eigenvalue is larger in size: if $Ax = \mu x$ and $|x_i|$ is the largest entry in size, then $|\mu x_i| \le d|x_i|$. So $\lambda_1 = d$. Let
$$ \lambda = \max(|\lambda_2|, |\lambda_N|) . $$ {#eq:expc-lambda}
For sets $S$ and $T$ of vertices let $e(S, T)$ be the number of pairs $(s, t)$ with $s \in S$, $t \in T$ such that $st$ is an edge. So $e(S, S)$ is twice the number of edges inside $S$.

::: lemma lem:expc-mixing (Edges between two sets) {lean="none: needs an orthonormal basis of eigenvectors of the adjacency matrix and the second largest absolute eigenvalue; the proof is long"}
Let $G$ be a $d$-regular graph on $N \ge 2$ vertices, and let $\lambda$ be as in @eq:expc-lambda. For all sets $S$ and $T$ of vertices
$$ \Bigl| \, e(S, T) - \frac{d|S||T|}{N} \, \Bigr| \le \lambda \sqrt{|S||T|} . $$ {#eq:expc-mixing}
:::

::: proof
Choose orthonormal eigenvectors $\mathbf{q}_1, \dots, \mathbf{q}_N$ for $\lambda_1, \dots, \lambda_N$ with $\mathbf{q}_1 = \mathbf{1}/\sqrt{N}$. Let $\mathbf{x}$ and $\mathbf{y}$ be the 0-1 vectors of $S$ and $T$, and put $a_k = \mathbf{q}_k \cdot \mathbf{x}$ and $b_k = \mathbf{q}_k \cdot \mathbf{y}$. By @eq:spectral-sum
$$ e(S, T) = \mathbf{x}^{\mathsf T} A \mathbf{y} = \sum_{k=1}^{N} \lambda_k a_k b_k . $$
Here $a_1 = |S|/\sqrt{N}$ and $b_1 = |T|/\sqrt{N}$, so the first term is $d|S||T|/N$. By the Cauchy-Schwarz inequality (@thm:cauchy-schwarz) the other terms have together at most the size
$$ \lambda \sum_{k \ge 2} |a_k b_k| \le \lambda \Bigl( \sum_k a_k^2 \Bigr)^{1/2} \Bigl( \sum_k b_k^2 \Bigr)^{1/2} = \lambda \sqrt{|S|} \sqrt{|T|} . $$
The last step uses $\sum_k a_k^2 = |\mathbf{x}|^2 = |S|$, and the same for $T$.
:::

In a random graph about $d|S||T|/N$ pairs would be joined. So the lemma says that a graph with small $\lambda$ looks random for all pairs of sets (@fig:expc-mixing). A bipartite $d$-regular graph has the eigenvalue $-d$, with the vector that is $1$ on one side and $-1$ on the other. Then $\lambda = d$, and the lemma says nothing useful.

::: figure fig:expc-mixing {fig=d5-expc-mixing width=0.85}
The graph on $\mathbb{F}_{101}$ in which $x$ and $y$ are joined when $x - y$ is a nonzero square. It has $d = 50$ and $\lambda = (1 + \sqrt{101})/2 \approx 5.52$. A dot belongs to a random pair $(S, T)$. For a circle $S$ is random, and $T$ has the vertices with the most or with the fewest neighbours in $S$. All points lie between the two lines of @eq:expc-mixing.
:::

## Codes on the edges

Let $G$ be a $d$-regular graph on $N$ vertices, and number its $n = Nd/2$ edges. Let $C_0$ be an $[d, k_0, d_0]_q$ code, the inner code. At each vertex choose an order of its $d$ edges. The Tanner code of $G$ and $C_0$ consists of all words $x \in \mathbb{F}_q^n$ such that at each vertex the $d$ letters on its edges form a word of $C_0$. For the inner code of all words of even weight, a vertex is one parity check.

::: algorithm alg:expc-tanner (The check matrix of a code on edges)
1. input: the list of the $n$ edges of $G$ and a parity check matrix $H_0$ of $C_0$
2. for each vertex $v$ and for each row $(h_1, \dots, h_d)$ of $H_0$:
3. | write a row of length $n$ with the entry $h_k$ in the place of the $k$-th edge at $v$, and 0 elsewhere
4. output: the matrix of the $N(d - k_0)$ rows
:::

::: lean alg:expc-tanner
:::

```go file=examples/D5/expander/expander.go region=tanner
var at []int // the edges at v
for e, uv := range edges {
    if uv[0] == v || uv[1] == v {
        at = append(at, e)
    }
}
for _, check := range inner {
    row := make([]int, len(edges))
    for k, e := range at {
        row[e] = check[k]
    }
    h = append(h, row)
}
```

::: theorem thm:expc-tanner-distance (Rate and distance of a code on edges) {lean="none: rests on lem:expc-mixing"}
Let $G$ be a $d$-regular graph on $N \ge 2$ vertices with $d \ge 1$ and $\lambda$ as in @eq:expc-lambda. Let the inner code have rate $r_0 = k_0/d$ and relative distance $\delta_0 = d_0/d$, and let $n = Nd/2$. Then the Tanner code has rate at least $2r_0 - 1$, and each nonzero codeword has weight at least
$$ n \, \delta_0 \Bigl( \delta_0 - \frac{\lambda}{d} \Bigr) . $$ {#eq:expc-tanner-distance}
:::

::: proof
The check matrix has $N(d - k_0) = Nd(1 - r_0) = 2n(1 - r_0)$ rows. By @prop:expc-ldpc-rate the rate is at least $1 - 2(1 - r_0) = 2r_0 - 1$.

Let $F$ be the set of the edges with a nonzero letter in a nonzero codeword, and let $S$ be the set of the ends of these edges. At a vertex of $S$ the letters form a nonzero word of $C_0$, so at least $d_0$ edges of $F$ meet there. Each edge of $F$ has both ends in $S$. By @lem:expc-mixing
$$ d_0 |S| \le 2|F| \le e(S, S) \le \frac{d|S|^2}{N} + \lambda|S| . $$
Divide by $d|S|$: we get $|S| \ge N(\delta_0 - \lambda/d)$. So $|F| \ge d_0|S|/2 \ge \frac{Nd}{2} \, \delta_0 (\delta_0 - \lambda/d)$.
:::

The bound says something only for $\delta_0 > \lambda/d$. It holds for every order of the edges at the vertices.

::: example ex:expc-k8 (The Hamming code on the edges of $K_8$)
Each vertex of the [[complete-graph|complete graph]] $K_8$ has 7 edges, so the inner code can be the $[7, 4, 3]$ code (@fig:expc-zemor). Here $n = 28$. The adjacency matrix is $J - I$ with the all-ones matrix $J$, so its eigenvalues are $7$ and $-1$, and $\lambda = 1$. The rate is at least $1/7$, so the dimension is at least 4. The weight of a nonzero codeword is at least $28 \cdot \frac{3}{7} \cdot \frac{2}{7} \approx 3.4$, so the minimum distance is at least 4. We order the edges at $v$ by their other end and take the matrix of @ex:expc-seven. The program finds dimension 6 and minimum distance 6.
:::

::: figure fig:expc-zemor {fig=d5-expc-zemor width=0.62}
A codeword of weight 6 in @ex:expc-k8. The dark edges carry the letter 1. At each of the four vertices of $S$ three dark edges meet, and they form a word of weight 3 of the inner code.
:::

## Good families and a decoder

A $d$-regular graph is called a Ramanujan graph if every eigenvalue other than $d$ and $-d$ has size at most $2\sqrt{d - 1}$. A. Lubotzky, R. Phillips and P. Sarnak built infinite families of such graphs for $d = p + 1$, for every prime $p$ with $p - 1$ divisible by 4 [@lubotzky1988]. There are families without the eigenvalue $-d$ among them, and there $\lambda/d < 2/\sqrt{d}$. Take a fixed $\delta_0$ with $0 < \delta_0 < 1/2$ and $h_2(\delta_0) < 1/2$, and binary inner codes of rate above $1/2$ with relative distance at least $\delta_0$. They exist for all large $d$ by @prop:cbd-random-good. If $d$ is large enough, then $\delta_0 > 2/\sqrt{d}$, and the Tanner codes of one family of graphs are asymptotically good. D22 (Spectral Graph Theory and Expanders) will treat such graphs.

G. Zémor improved the decoder for these codes. He took a bipartite graph, so that the edges at the left vertices are disjoint, and also those at the right vertices. One round decodes the inner code at all left vertices, the next round at all right vertices, and so on.

::: proposition prop:expc-zemor (Zémor's decoder, stated) {lean="none: the decoder of Zemor is not in Mathlib; the book gives no proof"}
Let $G$ be a $d$-regular bipartite graph with $N$ vertices on each side, and let $\lambda$ be its second largest eigenvalue. Let the inner code be binary with minimum distance $d_0 = \delta_0 d > 3\lambda$, and let $0 < \beta < 1$ be fixed. Then the decoder with alternating rounds corrects every pattern of at most
$$ \beta \, \frac{\delta_0}{2} \Bigl( \frac{\delta_0}{2} - \frac{\lambda}{d} \Bigr) n $$
errors, where $n = Nd$, in $O(\log n)$ rounds. For fixed $d$ all rounds together can be done with $O(n)$ operations.
:::

The theorem is from [@zemor2001]. We took its statement from [@barg2005, Lemma 2]. @exr:expc-bipartite-edges proves the bound on the distance of these codes.

::: check chk:expc-spectral
1. The graph $K_8$ has $d = 7$ and $\lambda = 1$. What does @lem:expc-mixing say about $e(S, T)$ for two disjoint sets of 4 vertices? What is the true value?
2. Which inner code makes $C(G)$ a code whose words are sets of edges with even degree at each vertex? What does @thm:expc-tanner-distance, for $d = 10$ and $\lambda = 4$, say about its distance?
3. The inner code has rate $1/2$. What does the rate bound of @thm:expc-tanner-distance say?
:::
