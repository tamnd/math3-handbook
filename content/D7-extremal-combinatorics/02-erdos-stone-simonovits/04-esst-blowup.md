---
title: Blow-ups are free
---

In a blow-up each vertex is replaced by $t$ copies of itself. D3 used the blow-ups of the pentagon (@prop:tur-blowup). Here is the definition for every hypergraph.

::: definition def:esst-blowup (Blow-up)
Let $\mathcal{H}$ be a $k$-uniform hypergraph with the vertices $1, \dots, h$, and let $t \ge 1$. The [blow-up]{.idx} $\mathcal{H}(t)$ has the vertex set $V_1 \cup \dots \cup V_h$, where the $V_i$ are disjoint sets of size $t$. For each edge $\{i_1, \dots, i_k\}$ of $\mathcal{H}$ it has all $t^k$ edges $\{x_1, \dots, x_k\}$ with $x_j \in V_{i_j}$ for each $j$, and it has no other edges.
:::

So $\mathcal{H}(t)$ has $ht$ vertices and $t^k e(\mathcal{H})$ edges, and it contains $\mathcal{H} = \mathcal{H}(1)$. The blow-up of $K_{r+1}$ is the graph $K_{r+1}(t)$ from before. The hypergraph with $k$ vertices and one edge has the blow-up $K^{(k)}(t)$. No edge of $\mathcal{H}(t)$ has two vertices in the same class.

@cor:esst-partite-zero says that the blow-ups of one edge have Turán density 0, as the edge itself. The next theorem says the same for every hypergraph.

::: theorem thm:esst-blowup (A blow-up has the same Turán density)
Let $k \ge 2$, let $\mathcal{H}$ be a $k$-uniform hypergraph with at least one edge, and let $t \ge 1$. Then $\pi(\mathcal{H}(t)) = \pi(\mathcal{H})$.
:::

The plan of the proof: above the Turán density of $\mathcal{H}$ there are many copies of $\mathcal{H}$. Their vertex sets form a dense hypergraph whose edges have $h$ vertices. This hypergraph contains $K^{(h)}(t)$. A copy of $\mathcal{H}$ sits on each edge of $K^{(h)}(t)$, but the copies may use the classes in different orders. A random coloring of the vertices makes all orders equal before we start.

::: proof
Every $\mathcal{H}$-free hypergraph is $\mathcal{H}(t)$-free, since $\mathcal{H}(t)$ contains $\mathcal{H}$. So $\pi(\mathcal{H}) \le \pi(\mathcal{H}(t))$.

For the other inequality let $\varepsilon > 0$, and let $\mathcal{G}$ be a $k$-uniform hypergraph on a set $V$ of $n$ vertices with at least $(\pi(\mathcal{H}) + \varepsilon) \binom{n}{k}$ edges. We show that $\mathcal{G}$ contains $\mathcal{H}(t)$ when $n$ is large in terms of $\mathcal{H}$, $t$ and $\varepsilon$. Let $h = v(\mathcal{H}) \ge k \ge 2$, with the vertices $1, \dots, h$. By @thm:esst-supersaturation there is a $\delta > 0$, which depends on $\mathcal{H}$ and $\varepsilon$, such that $\mathcal{G}$ has at least $\delta n^h$ copies of $\mathcal{H}$ for large $n$. For each copy fix one isomorphism from $\mathcal{H}$ to it. It is an injective map $f \colon \{1, \dots, h\} \to V$ that sends edges to edges.

*A coloring.* Color each vertex of $V$ with a random color in $\{1, \dots, h\}$, uniformly and independently. Call a copy *good* if its vertex $f(i)$ has the color $i$ for each $i$. A copy is good with probability $h^{-h}$. By linearity of expectation some coloring has at least $\delta h^{-h} n^h$ good copies. Fix it. A good copy is known from its vertex set $X$: the vertex $f(i)$ is the only vertex of color $i$ in $X$. So different good copies have different vertex sets.

*A dense hypergraph.* Let $\mathcal{X}$ be the $h$-uniform hypergraph on $V$ whose edges are the vertex sets of the good copies. It has at least $\delta h^{-h} n^h$ edges. By @cor:esst-partite-zero with $h$ in place of $k$, it contains $K^{(h)}(t)$ for large $n$. Let $W_1, \dots, W_h$ be the classes.

*Each class has one color.* Let $x, y \in W_1$, and choose $w_i \in W_i$ for $i \ge 2$. Both $\{x, w_2, \dots, w_h\}$ and $\{y, w_2, \dots, w_h\}$ are edges of $\mathcal{X}$, so each has all $h$ colors. So $x$ and $y$ both have the one color that $w_2, \dots, w_h$ do not have. The same argument works for each class. An edge has one vertex in each class, so different classes have different colors. Number the classes such that $W_i$ has the color $i$.

*The blow-up.* Let $\{i_1, \dots, i_k\}$ be an edge of $\mathcal{H}$, and let $x_j \in W_{i_j}$ for each $j$. Choose one vertex in each of the other classes. The $h$ vertices form an edge of $\mathcal{X}$, so they are the vertex set of a good copy with $f(i_j) = x_j$. So $\{x_1, \dots, x_k\}$ is an edge of $\mathcal{G}$. This holds for all choices, so $\mathcal{G}$ contains $\mathcal{H}(t)$.

So $\operatorname{ex}(n, \mathcal{H}(t)) < (\pi(\mathcal{H}) + \varepsilon) \binom{n}{k}$ for all large $n$, and $\pi(\mathcal{H}(t)) \le \pi(\mathcal{H}) + \varepsilon$. Since $\varepsilon > 0$ was any number, $\pi(\mathcal{H}(t)) \le \pi(\mathcal{H})$.
:::

@fig:esst-blowup shows the last step for the triangle. A dense set of triangles contains $K^{(3)}(2)$, and its 8 triples cover all edges of $K_3(2)$.

::: figure fig:esst-blowup {fig=d7-esst-blowup width=1}
A copy of $K_3(2)$ from the hypergraph of triangles. (a) Three classes with the colors 1, 2, 3 and one good triangle. (b) If all 8 triples with one vertex in each class are triangles of the graph, then all 12 pairs from different classes are edges. The 8 triangles together are the octahedron.
:::

::: pitfall pit:esst-blowup-exact (Free means free in the first order)
The two densities are equal, but the extremal numbers are not. We have $\operatorname{ex}(6, K_3) = 9$ and $\operatorname{ex}(6, K_3(2)) = 13$. The theorem says that the difference is $o(n^2)$. @sec:esst-second-term shows that for the octahedron the difference is at least a constant times $n^{3/2}$.
:::

## The theorem of Erdős and Stone

D3 stated the next theorem without proof (@thm:tur-erdos-stone). Now it follows from Turán's theorem.

::: theorem thm:esst-erdos-stone (Erdős and Stone)
Let $r \ge 1$, $t \ge 1$ and $\varepsilon > 0$. There is an $n_0$, which depends on $r$, $t$ and $\varepsilon$, such that every graph on $n \ge n_0$ vertices with at least $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ edges contains $K_{r+1}(t)$. In other words, $\pi(K_{r+1}(t)) = 1 - \frac{1}{r}$.
:::

::: proof
By @thm:tur-turan and @prop:tur-edge-count, $\operatorname{ex}(n, K_{r+1}) = t_r(n) \le (1 - \frac{1}{r}) \frac{n^2}{2}$, with equality when $r$ divides $n$. We divide by $\binom{n}{2}$ and let $n$ run through the multiples of $r$. This gives $\pi(K_{r+1}) = 1 - \frac{1}{r}$. The graph $K_{r+1}(t)$ is the blow-up of $K_{r+1}$, so $\pi(K_{r+1}(t)) = 1 - \frac{1}{r}$ by @thm:esst-blowup. So for large $n$
$$ \operatorname{ex}(n, K_{r+1}(t)) \le \left( 1 - \frac{1}{r} + \frac{\varepsilon}{2} \right) \binom{n}{2} < \left( 1 - \frac{1}{r} + \varepsilon \right) \frac{n^2}{2} . $$
A graph with at least as many edges as the right side contains $K_{r+1}(t)$.
:::

This is the **Erdős-Stone theorem**. The proof uses no regularity lemma: it counts copies and applies the bound for $K^{(r+1)}(t)$. Chapter 5 gives a second proof with regularity.

The theorem settles the first term for every graph. Let $H$ have at least one edge and $\chi(H) = r + 1$. The Turán graph $T_r(n)$ has chromatic number at most $r$, so it does not contain $H$. On the other side, $H$ is contained in $K_{r+1}(v(H))$, with its color classes inside the parts. So
$$ \pi(H) = 1 - \frac{1}{\chi(H) - 1} . $$ {#eq:esst-chromatic}
This is @thm:tur-erdos-simonovits, which D3 derived from the theorem of Erdős and Stone in the same way. Now its proof is complete. It is often called the Erdős-Stone-Simonovits theorem.

::: example ex:esst-densities (Three graphs)
1. The 5-cycle has chromatic number 3, so $\pi(C_5) = \frac{1}{2}$. The pentagon with a new vertex joined to all five has chromatic number 4 and Turán density $\frac{2}{3}$.
2. The octahedron has Turán density $\frac{1}{2}$. So has $K_3(100)$, a graph with 300 vertices and 30 000 edges.
3. The icosahedron has 12 vertices and 30 edges. It has a vertex whose neighbors form a 5-cycle, so 3 colors are not enough. Four colors are enough. Give the top vertex color 4, the upper 5-cycle the colors 1, 2, 1, 2, 3, the lower 5-cycle the colors 3, 4, 3, 4, 2, and the bottom vertex color 1. Here the lower vertex number $i$ is adjacent to the upper vertices $i$ and $i + 1$, counted modulo 5. So the chromatic number is 4, and the Turán density is $\frac{2}{3}$.
:::

For hypergraphs with $k \ge 3$ there is no formula like @eq:esst-chromatic. The blow-up theorem still compares Turán densities: if a blow-up of $\mathcal{H}'$ contains $\mathcal{H}$, then $\pi(\mathcal{H}) \le \pi(\mathcal{H}')$. But no analog of Turán's theorem is known that gives the densities to start from. @sec:esst-tetrahedron shows how much is open.

::: check chk:esst-blowup
1. How many vertices and edges does $\mathcal{H}(3)$ have if $\mathcal{H}$ is the 3-uniform hypergraph with the edges $123$ and $124$ on 4 vertices?
2. Where does the proof of @thm:esst-blowup use that all $h$ classes have different colors?
3. Find $\pi(H)$ for the graph $H$ of the edges of a cube with one more edge, a diagonal of a face.
:::
