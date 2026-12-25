---
title: Petersen's theorem revisited
---

D1 proved Petersen's theorem: a cubic graph without bridges has a perfect matching (@thm:match-petersen). The proof counts the edges between a set $S$ and the odd components of $G - S$. The same count works for all regular graphs, and it gives a perfect matching that avoids some given edges.

## Regular graphs with high edge connectivity

As in Chapter 1, for a set $X$ of vertices, $[X, \overline{X}]$ is the set of the edges with exactly one end in $X$.

::: theorem thm:fctr-regular-edge-connected (Plesník) {lean="none: needs Tutte's theorem with a count of the edges from odd components; the proof is long"}
Let $r \ge 2$, and let $G$ be an $r$-regular, $(r - 1)$-edge-connected graph with an even number of vertices. Then for every set $F$ of at most $r - 1$ edges, the graph $G - F$ has a perfect matching.
:::

::: proof
We check the condition of Tutte's theorem (@thm:gmat-tutte) for $G - F$. Let $S$ be a set of vertices, and let $q$ be the number of odd components of $G - F - S$. Let $K$ be the vertex set of one of them. The degrees of the vertices of $K$ in $G$ add up to $r \lvert K \rvert = 2 e(K) + \lvert [K, \overline{K}] \rvert$, where $e(K)$ counts the edges of $G$ inside $K$. Since $\lvert K \rvert$ is odd, $\lvert [K, \overline{K}] \rvert \equiv r \pmod 2$.

Since $n$ is even and $\lvert K \rvert$ is odd, $K \ne V(G)$. So $[K, \overline{K}]$ separates $K$ from the other vertices, and $\lvert [K, \overline{K}] \rvert \ge r - 1$ by the edge connectivity. With the parity, $\lvert [K, \overline{K}] \rvert \ge r$.

An edge of $[K, \overline{K}]$ either ends in $S$ or lies in $F$, since otherwise its other end would lie in $K$. An edge of $F$ lies in at most two of the sets $[K, \overline{K}]$. So at least $rq - 2 \lvert F \rvert$ edges join $S$ to the odd components. The vertices of $S$ are ends of exactly $r \lvert S \rvert$ edges, so
$$ rq - 2(r - 1) \le rq - 2 \lvert F \rvert \le r \lvert S \rvert . $$
This gives $q \le \lvert S \rvert + 2 - 2/r < \lvert S \rvert + 2$. The number of vertices of $G - F$ is even, so $q \equiv \lvert S \rvert \pmod 2$, as in @prop:gmat-deficiency-parity. So $q \le \lvert S \rvert$, and Tutte's theorem gives a perfect matching of $G - F$.
:::

Both conditions are needed. The set $F$ of the $r$ edges at one vertex leaves that vertex isolated. The graph of D1's @fig:tutte-odd is cubic and connected, but it has a bridge, and it has no perfect matching. @exr:fctr-plesnik-sharp extends this example to all odd $r$.

## Cubic graphs

For $r = 3$ the theorem says that a cubic graph without bridges keeps a perfect matching after the removal of any two edges. This is due to Schönberger.

::: theorem thm:fctr-schonberger (Schönberger) {lean="none: a long proof on cubic graphs without bridges"}
Let $G$ be a cubic graph without bridges, and let $e$ and $f$ be two edges of $G$. Then $G$ has a perfect matching that contains neither $e$ nor $f$.
:::

::: proof
A cubic graph has $3n = 2m$, so $n$ is even, and the same holds for each component. A component without bridges is 2-edge-connected. Apply @thm:fctr-regular-edge-connected with $r = 3$ to each component $C$, with $F$ the set of the edges of $C$ among $e$ and $f$. The union of the perfect matchings is a perfect matching of $G$.
:::

Two edges is the most we can ask for: a perfect matching of $K_4$ meets each triangle (@exr:fctr-small). The theorem also puts a perfect matching through any given edge. This answers @exr:gmat-edge-through.

::: theorem thm:fctr-every-edge (Every edge in a perfect matching) {lean="none: rests on thm:fctr-schonberger"}
In a cubic graph without bridges, every edge lies in some perfect matching.
:::

::: proof
Let $xy$ be an edge, and let $e$ and $f$ be the other two edges at $x$. By @thm:fctr-schonberger some perfect matching $M$ avoids $e$ and $f$. It covers $x$, so $xy \in M$.
:::

@fig:fctr-every-edge shows the proof on the Petersen graph.

::: figure fig:fctr-every-edge {fig=d3-fctr-every-edge width=0.38}
The Petersen graph. To put the marked edge $xy$ into a perfect matching, avoid the two dashed edges at $x$. The thick edges form a perfect matching that does this.
:::

If $M$ is a perfect matching of a cubic graph $G$, then $G - M$ is 2-regular, so it is a 2-factor. So a cubic graph without bridges splits into a 1-factor and a 2-factor. When the 2-factor has only even cycles, it splits into two more 1-factors, and $G$ is 1-factorable. This holds for example when $G$ has a Hamiltonian cycle (@exr:fctr-hamiltonian-cubic).

## Bridges

A bridge gives the opposite result: it forces itself into every perfect matching.

::: proposition prop:fctr-bridge-no-matching (Bridges in cubic graphs) {lean="none: needs the parity of the two sides of a bridge in a cubic graph; the proof is long"}
Let $G$ be a cubic graph with a bridge $e$. Then every perfect matching of $G$ contains $e$. So $G$ has no 1-factorization.
:::

::: proof
Let $X$ be the vertex set of the component of $G - e$ that contains one end of $e$. Then $[X, \overline{X}] = \{e\}$, and $3 \lvert X \rvert = 2 e(X) + 1$. So $\lvert X \rvert$ is odd. A perfect matching $M$ pairs the vertices of $X$, so some vertex of $X$ is matched to a vertex outside $X$, and $e \in M$. The three factors of a 1-factorization are disjoint perfect matchings, and they cannot all contain $e$.
:::

@fig:fctr-bridged-cubic shows a cubic graph with one bridge. It has a perfect matching, as @cor:gmat-petersen-again promises, but no 1-factorization. With three bridges at one vertex, as in @fig:tutte-odd, the graph has no perfect matching at all.

::: figure fig:fctr-bridged-cubic {fig=d3-fctr-bridged-cubic width=0.55}
A cubic graph with one bridge $z z'$. Each side has five vertices, an odd number, so every perfect matching uses the bridge. The thick edges form one of them.
:::

::: check chk:fctr-petersen
1. Where does the proof of @thm:fctr-regular-edge-connected use that $\lvert F \rvert \le r - 1$? Where does it use the edge connectivity?
2. In @fig:fctr-bridged-cubic, which vertices can the vertex $z$ be matched to?
3. Find a perfect matching of the Petersen graph of @fig:fctr-every-edge that contains the edge $0\,1$.
:::
