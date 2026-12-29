---
title: The algorithm of Wilson
---

Wilson found a second way to draw a uniform spanning tree with walks [@wilson1996]. It grows the tree from a root. Each new branch is a walk from a new vertex to the tree, with its loops erased.

::: definition def:rwg-loop-erased (Loop-erased walk) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $\gamma = (x_0, x_1, \dots, x_k)$ be a finite walk. Its loop-erasure $\operatorname{LE}(\gamma)$ is the path $(y_0, y_1, \dots, y_j)$ made as follows. Let $y_0 = x_0$. If $y_s$ is found, let $i_s$ be the last index $i$ with $x_i = y_s$. If $i_s = k$, stop with $j = s$. Otherwise let $y_{s+1} = x_{i_s + 1}$. If $\gamma$ is the random walk from $x_0$ until a set $A$ is hit, then $\operatorname{LE}(\gamma)$ is the **loop-erased random walk** from $x_0$ to $A$.
:::

The indices $i_0 < i_1 < \dots$ grow, so the path stops, and its vertices are distinct. We can also erase the loops in the order of time, as in @fig:rwg-loop-erase: follow $\gamma$, and when the walk comes back to a vertex of the path kept so far, erase the new loop.

The two rules give the same path. By induction on $k$, add the step $x_k$ to the path $(y_0, \dots, y_j)$ of both rules for $(x_0, \dots, x_{k-1})$. If $x_k = y_s$, both rules cut the path after $y_s$, since the last index of $y_s$ becomes $k$. Otherwise both rules add $x_k$, since $i_j = k - 1$ and no other last index changes.

::: figure fig:rwg-loop-erase {fig=d15-rwg-loop-erase width=0.7}
A walk of $14$ steps on the $4 \times 4$ grid from the corner $(0, 0)$ to the corner $(3, 3)$, in grey, and its loop-erasure, in black. The walk closes two loops, one at $(1, 1)$ and one at $(2, 1)$. The loop-erasure is the path of $6$ steps through $(1, 0)$, $(1, 1)$, $(2, 1)$, $(2, 2)$ and $(2, 3)$.
:::

**Wilson's algorithm** builds the tree as a set of pointers. Each vertex $x$ of the tree, except the root, points to its parent.

::: algorithm alg:rwg-wilson (Wilson's algorithm) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Input: a finite connected graph $G$ and a vertex $r$, the root. Output: a spanning tree, as a pointer from each vertex $x \ne r$ to a neighbour.

1. Start with the tree that has only the root $r$.
2. For each vertex $x$ in a fixed order: if $x$ is not in the tree, run the walk from $x$ until it hits the tree. Add the loop-erasure of this walk to the tree, with each of its vertices pointing to the next one.
3. Return the pointers.
:::

A program can keep, for each vertex, only the last exit of the walk from it. When the walk hits the tree, these pointers trace the loop-erasure, by the definition of $\operatorname{LE}$ by last exits.

::: example ex:rwg-wilson-grid (Wilson on the $3 \times 3$ grid)
Number the vertices of the $3 \times 3$ grid row by row, so that vertex $3i + j$ is in row $i$ and column $j$, and take the centre $4$ as the root. With the generator `rand.NewPCG(2026, 33)` of Go the algorithm makes the three walks of @fig:rwg-wilson:

1. The walk $0, 3, 0, 1, 4$ from $0$. Its loop-erasure is $0, 1, 4$.
2. The walk $2, 5, 8, 7, 4$ from $2$, which has no loops.
3. The walk $3, 6, 7$ from $3$, which stops at $7$, a vertex of the tree.

The vertices $1$, $5$, $6$, $7$ and $8$ are in the tree before their turn comes. The tree has the edges $01$, $14$, $25$, $58$, $78$, $47$, $36$ and $67$. The three walks made $10$ steps in total. The mean number of steps for the root $4$ is $14$, by @thm:rwg-wilson below.
:::

::: figure fig:rwg-wilson {fig=d15-rwg-wilson width=0.95}
Three steps of Wilson's algorithm on the $3 \times 3$ grid with the root $4$ in the centre, as in @ex:rwg-wilson-grid. In each panel the grey arrows are the steps of the new walk and the black edges are the tree. Left: the walk $0, 3, 0, 1, 4$ adds the branch $0, 1, 4$. Middle: the walk $2, 5, 8, 7, 4$ adds the branch $2, 5, 8, 7, 4$. Right: the walk $3, 6, 7$ adds the branch $3, 6, 7$, and the tree is complete.
:::

The proof that the tree is uniform uses a different picture of the same random choices. For each vertex $x \ne r$, put an infinite stack of arrows at $x$: $S_{x,1}, S_{x,2}, \dots$, where the $S_{x,i}$ are independent uniform neighbours of $x$. The arrow $x \to S_{x,i}$ has the colour $i$. The walk uses the stacks: each time it is at $x$, it moves along the top arrow of the stack at $x$ and removes this arrow. The walk has its usual law, since each arrow is new and uniform.

The top arrows form the visible graph, with one arrow out of each $x \ne r$. Follow the arrows from any vertex. Either the path reaches $r$, or it runs into a cycle. So either the visible graph is a spanning tree rooted at $r$, or it has a cycle. A coloured cycle is a cycle of the visible graph, with the colours of its arrows. To pop it is to remove the top arrow at each of its vertices. This shows a new visible graph.

::: lemma lem:rwg-popping (The order of popping does not matter) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Fix the stacks. Suppose that some sequence of pops of visible coloured cycles ends with no visible cycle, after it has popped the set $\mathcal{C}$ of coloured cycles and shows the tree $T$. Then every sequence of pops pops exactly the coloured cycles of $\mathcal{C}$, each once, and then shows $T$.
:::

::: proof
Induction on the number $k$ of cycles in $\mathcal{C}$. If $k = 0$, there is no visible cycle, and every sequence is empty. Let $k \ge 1$, let $C_1, \dots, C_k$ be the sequence that ends, and let $C'$ be the first pop of another sequence. Two visible cycles are equal or share no vertex, because each vertex has one arrow out. While $C'$ is not popped, its top arrows stay, so $C'$ stays visible with its colours. So each $C_i$ that comes before $C'$ shares no vertex with it. Since the sequence ends with no visible cycle, $C' = C_j$ for some $j$, with the same colours. Now pop $C'$ first, then $C_1, \dots, C_{j-1}$, which do not touch the vertices of $C'$, and then $C_{j+1}, \dots, C_k$. This is a valid sequence, and after its first $j$ pops the stacks are the same as after $C_1, \dots, C_j$. So after popping $C'$ the stacks have a sequence of $k - 1$ pops that ends with $T$. By induction every continuation pops $\mathcal{C} \setminus \{C'\}$ and shows $T$.
:::

Wilson's algorithm pops cycles. When the walk from $x$ comes back to a vertex of its path, the loop that it erases is a visible coloured cycle, and the walk pops it. When the walk hits the tree, the arrows of its loop-erasure stay visible for the rest of the run. So the algorithm is one sequence of pops. It ends with probability $1$, since each walk hits the tree with probability $1$, and then it shows its tree. By @lem:rwg-popping the tree depends only on the stacks, not on the order of the vertices.

::: theorem thm:rwg-wilson (Wilson) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $G$ be a finite connected simple graph with $n \ge 2$ vertices and $m$ edges, and let $r$ be a vertex. For every order of the vertices, Wilson's algorithm returns each spanning tree of $G$ with probability $1/\tau(G)$. The mean number of steps of its walks is
$$ \sum_{x \ne r} d(x)R(x, r) = \sum_{x}\pi(x)C(x, r) . $$ {#eq:rwg-wilson-time}
:::

::: proof
Let $\mathcal{C}$ be a finite set of coloured cycles, and let $T$ be a spanning tree, with its arrows toward $r$. Let $c_x$ be the number of cycles in $\mathcal{C}$ through $x$. Suppose that the stacks pop $\mathcal{C}$ and show $T$. Then the arrows of the cycles in $\mathcal{C}$ are the entries of the stacks at the levels $i \le c_x$, and the arrow of $T$ at $x$ is $S_{x, c_x + 1}$. If we change the entries $S_{x, c_x + 1}$ to the arrows of another tree $T'$, the same sequence of pops is valid, since it reads only the levels $i \le c_x$. It then shows $T'$, which has no cycle. So, by @lem:rwg-popping, if some stacks pop $\mathcal{C}$, then for every $T$ the stacks pop $\mathcal{C}$ and show $T$ exactly when two things hold. The levels $i \le c_x$ hold the arrows of $\mathcal{C}$, with their colours, and the levels $c_x + 1$ hold the arrows of $T$. The stack entries are independent, so the probability of this event is
$$ \Bigl(\prod_{(x \to y) \in \mathcal{C}}\frac{1}{d(x)}\Bigr)\cdot\prod_{x \ne r}\frac{1}{d(x)} , $$
and this does not depend on $T$. Sum over $\mathcal{C}$: the probability of $T$ is the same for all $T$, so it is $1/\tau(G)$. Each spanning tree has exactly one orientation toward $r$, so the tree is uniform.

For the time, each step of a walk reads one arrow. At $x \ne r$ the algorithm reads $c_x + 1$ arrows, and $c_x$ does not depend on the order, by @lem:rwg-popping. So take an order that starts with $x$. Then the first walk goes from $x$ to $r$, and no later walk visits $x$, which is then in the tree. The arrows read at $x$ are the visits of this walk to $x$ before $\tau_r$. Their mean is $G_r(x, x) = d(x)R(x, r)$ by @prop:rwg-green. Sum over $x \ne r$. By @thm:rwg-commute-time, $d(x)R(x, r) = 2m\pi(x)R(x, r) = \pi(x)C(x, r)$, and the term $x = r$ is $0$.
:::

Wilson states the time in the second form of @eq:rwg-wilson-time: the mean commute time between the root and a vertex drawn from $\pi$ [@wilson1996]. On the $3 \times 3$ grid with the root $4$, the four corners have $R = \frac{7}{8}$ and the four other vertices have $R = \frac{7}{12}$, so the mean is $4 \cdot 2 \cdot \frac{7}{8} + 4 \cdot 3 \cdot \frac{7}{12} = 14$. With the root at a corner, the mean is $23$.

The algorithm also gives the chance that an edge is in the tree.

::: corollary cor:rwg-edge-resistance (Edges and resistance) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Let $T$ be a uniform spanning tree of a finite connected simple graph $G$, and let $uv$ be an edge. Then $\mathbb{P}(uv \in T) = R(u, v)$.
:::

::: proof
Run Wilson's algorithm with the root $v$, and start with $u$. The path from $u$ to $v$ in $T$ is the loop-erasure of the walk from $u$ to $v$. It is the single edge $uv$ exactly when $uv \in T$, since the path in a tree between two vertices is unique. By the definition of $\operatorname{LE}$, this holds when the walk leaves $u$ for the last time along the edge to $v$. At each visit to $u$, the walk steps to $v$, and stops, with probability $1/d(u)$. Let $N$ be the number of visits to $u$ before $\tau_v$. The walk enters $v$ from $u$ exactly when some visit, necessarily the last, steps to $v$. So
$$ \mathbb{P}(uv \in T) = \sum_{i \ge 1}\mathbb{P}(N \ge i)\cdot\frac{1}{d(u)} = \frac{\mathbb{E}N}{d(u)} = \frac{G_v(u, u)}{d(u)} = R(u, v) , $$
where the step at the $i$-th visit is independent of $\{N \ge i\}$ by the strong Markov property, and the last equality is @prop:rwg-green.
:::

On $K_n$, $R(u, v) = \frac{2}{n}$ by @ex:rwg-complete-resistance. By symmetry and Cayley's formula (@thm:cayley-formula), each edge lies in $(n - 1)n^{n-2}/\binom{n}{2} = 2n^{n-3}$ of the $n^{n-2}$ trees, a share of $\frac{2}{n}$. The corollary also gives Foster's theorem: the sum of $R$ over the edges is the mean number of edges of $T$, which is $n - 1$. @exr:rwg-foster gives a second proof, without trees.

::: check chk:rwg-wilson

1. Find the loop-erasure of the walk $0, 1, 2, 1, 0, 3, 4$.
2. Use @cor:rwg-edge-resistance to find the chance that a given edge of the cycle $C_n$ lies in a uniform spanning tree. Check it by counting trees.
:::
