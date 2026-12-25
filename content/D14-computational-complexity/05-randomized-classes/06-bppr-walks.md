---
title: A random walk in little memory
---

Is there a way from $s$ to $t$ in a graph? For directed graphs this problem is $\mathrm{NL}$-complete (@thm:spcx-path-nl-complete), and no machine is known that solves it with $O(\log n)$ cells. In an undirected graph each step can be taken back, and no walk gets stuck. Then a walk that chooses its steps with coins comes to every vertex that it can reach. The question is how long it takes.

## The walk and its matrix

In this chapter from here on a *graph* is finite and undirected, and it may have loops and parallel edges. Its *adjacency matrix* $A$ has the entry $A(u, v)$ equal to the number of edges between $u$ and $v$. A loop at $v$ counts once in $A(v, v)$, and it counts once in the degree of $v$. The graph is $d$-regular if each row of $A$ has the sum $d$.

In a $d$-regular graph the *walk* goes at each step along one of the $d$ edges at its vertex, chosen uniformly. A loop means that it stays. If $p$ is the vector of the probabilities now, then $\frac1d A p$ is the vector after the next step.

The matrix $A$ is real and symmetric. By @thm:spectral-real it has an orthonormal basis of eigenvectors. One of them is the constant vector, with the eigenvalue $d$. We call this the *first* eigenvalue. No eigenvalue is larger in absolute value: at an entry $f_v$ of an eigenvector with the largest absolute value, $|\mu f_v| = \bigl| \sum_u A(v, u) f_u \bigr| \leq d \, |f_v|$. We write $\lambda(G)$ for the largest absolute value of an eigenvalue *other than the first*. If the eigenvalue $d$ occurs twice, then $\lambda(G) = d$. For a graph with one vertex we put $\lambda(G) = 0$.

::: lemma lem:bppr-converge (The walk forgets its start) {lean="none: the spectral bound for a walk is not in Mathlib"}
Let $G$ be a $d$-regular graph with $n$ vertices. For a walk from $u$, the probability $p_t(v)$ that it is at $v$ after $t$ steps satisfies
$$ \Bigl| p_t(v) - \frac1n \Bigr| \leq \Bigl( \frac{\lambda(G)}{d} \Bigr)^t . $$
:::

::: proof
Let $e_v$ be the vector with $1$ at $v$ and $0$ elsewhere, and let $\mathbf{1}$ be the vector with all entries $1$. Put $f = e_u - \frac1n \mathbf{1}$. This is orthogonal to $\mathbf{1}$, and $\|f\|^2 = 1 - \frac1n \leq 1$. Let $W = \frac1d A$. Then $W^t e_u = \frac1n \mathbf{1} + W^t f$. In the basis of eigenvectors, $f$ has only parts whose eigenvalue for $W$ is at most $\lambda(G)/d$ in absolute value. So $\| W^t f \| \leq (\lambda(G)/d)^t$. Each entry of $W^t f$ is at most as large as its length.
:::

A walk on a graph with two sides, such as an edge without loops, goes from side to side for ever. There $-d$ is an eigenvalue and $\lambda(G) = d$. One loop is enough to stop this.

::: lemma lem:bppr-walk-gap (A gap for every connected graph) {lean="none: Mathlib does not have this bound"}
Let $G$ be a connected $d$-regular graph with $n$ vertices and at least one loop. Then
$$ \frac{\lambda(G)}{d} \leq 1 - \frac{1}{d n^2} . $$
:::

The idea: write $d - \mu$ and $d + \mu$ as sums of squares over the edges. An eigenvector has a large entry somewhere, and it must change along a path from there.

::: proof
For $n = 1$ there is nothing to prove. Let $n \geq 2$, and let $f$ be an eigenvector of $A$ with $\|f\| = 1$, orthogonal to $\mathbf{1}$, with the eigenvalue $\mu$. Let $a$ be a vertex where $|f_a|$ is largest. Then $f_a^2 \geq \frac1n$. We may assume $f_a > 0$.

*The upper end.* Let $E'$ be the set of the edges that are not loops. For each edge $uv$ of $E'$ we have $(f_u - f_v)^2 = f_u^2 + f_v^2 - 2 f_u f_v$, and a loop at $v$ gives $f_v^2 - f_v^2 = 0$ to both sides below. So
$$ d - \mu = \langle (d I - A) f, f \rangle = \sum_{uv \in E'} (f_u - f_v)^2 . $$ {#eq:bppr-dirichlet}
The entries of $f$ have the sum $0$, so $f_b \leq 0$ for some $b$. Take a path $a = v_0, v_1, \dots, v_l = b$ with $l \leq n - 1$ edges. By the inequality of Cauchy and Schwarz (@thm:orth-cauchy-schwarz),
$$ \frac1n \leq (f_a - f_b)^2 = \Bigl( \sum_{i < l} (f_{v_i} - f_{v_{i+1}}) \Bigr)^2 \leq l \sum_{i < l} (f_{v_i} - f_{v_{i + 1}})^2 \leq (n - 1)(d - \mu) . $$
Hence $d - \mu \geq \frac{1}{n(n-1)} > \frac{1}{n^2}$.

*The lower end.* Let $\ell_v$ be the number of loops at $v$. In the same way
$$ d + \mu = \langle (d I + A) f, f \rangle = \sum_{uv \in E'} (f_u + f_v)^2 + 2 \sum_v \ell_v f_v^2 . $$
Take a path $a = v_0, \dots, v_l$ with $l \leq n - 1$ edges to a vertex $v_l$ with a loop. Then
$$ f_a = \sum_{i < l} (-1)^i (f_{v_i} + f_{v_{i+1}}) + (-1)^l f_{v_l} . $$
There are $l + 1 \leq n$ terms, and the sum of their squares is at most $d + \mu$. So $\frac1n \leq f_a^2 \leq n (d + \mu)$, and $d + \mu \geq \frac{1}{n^2}$.

Together, $|\mu| \leq d - \frac{1}{n^2}$ for each eigenvalue other than the first.
:::

::: example ex:bppr-cycles (Cycles)
For the cycle with $n$ vertices the walk has $d = 2$, and the second largest eigenvalue is $\lambda_2 = 2 \cos \frac{2 \pi}{n}$. The numbers $2 - \lambda_2$ for $n = 16$, $64$ and $1024$ are $0.1522$, $0.00963$ and $0.0000376$. When $n$ grows by the factor $16$, the gap falls by the factor $256$. So the exponent $2$ of $n$ in the lemma is right, and a walk on a long cycle needs a time of the order $n^2$.
:::

## The undirected path problem

::: definition def:bppr-rl (The class RL and undirected paths) {lean="none: Mathlib has no such classes"}
A set $A$ is in $\mathrm{RL}$ if a probabilistic machine $M$ decides it with the error of $\mathrm{RP}$, and there are a constant $c$ and a polynomial $p$ with the following property. On each input of length $n \geq 2$ and for *every* sequence of coins, $M$ halts within $p(n)$ steps and visits at most $c \log n$ cells of its work tapes.

The [[undirected-connectivity-problem|**undirected path problem**]] $\mathrm{UPATH}$ is the set of the words $\langle G, s, t \rangle$ such that the graph $G$ has a path between its vertices $s$ and $t$. Here $G$ has no loops and no parallel edges, and it is given by its adjacency matrix.
:::

The condition on the time matters. Without it, a machine could toss coins until it has seen $n$ heads in a row. It needs only a counter for this, but the expected time is more than $2^n$. As for $\mathrm{RP}$ and $\mathrm{NP}$, we have $\mathrm{L} \subseteq \mathrm{RL} \subseteq \mathrm{NL}$.

::: theorem thm:bppr-walk (Aleliunas, Karp, Lipton, Lovász, Rackoff) {lean="none: Mathlib has no machines with bounded space"}
$\mathrm{UPATH} \in \mathrm{RL}$.
:::

The idea: loops make the graph regular, and then the lemmas apply to the part of the graph that the walk can reach. The authors of [@aleliunas1979] bound the time of the walk in another way; our proof uses the gap.

::: proof
*The walk.* Let $G$ have the vertices $0, \dots, n - 1$, with $n \geq 2$. Let $D = 2^\tau$ be the power of two with $2n \leq D < 4n$. One step of the walk at $v$ is: choose $j \in \{ 0, \dots, D - 1 \}$ with $\tau$ coins. If $j < n$ and $j$ is a neighbour of $v$, go to $j$. In all other cases stay at $v$.

*The machine.* It first checks that the matrix is symmetric and has zeros on the diagonal. It starts at $v = s$ and does $2n \cdot k$ steps of the walk, where $k = D n^2 \tau$. If it is at $t$ after some step or at the start, it accepts. If this never happens, it rejects.

*Tapes.* One work tape has $v$, one has $j$, one has the number of steps so far, and one has numbers for the position in the matrix. All these numbers are below a fixed power of $n$. So the machine visits $O(\log n)$ cells. Each coin goes into $j$ when it falls, and no old $j$ is needed. To see if $j$ is a neighbour of $v$, the machine moves the input head to the entry $(v, j)$. It does at most $2nk < 8 n^4 \log(4n)$ steps of the walk, each in polynomial time, for all coins.

*The error.* The walk uses only edges of $G$, so it never comes to $t$ if there is no path. Suppose there is one. Let $C$ be the set of the $m$ vertices that can be reached from $s$. The walk on $C$ is the walk on a $D$-regular graph: each $v \in C$ has its edges in $G$, and at least $D - (n - 1) \geq 1$ loops. This graph is connected. By @lem:bppr-walk-gap its value $\lambda / D$ is at most $1 - \frac{1}{D m^2} \leq 1 - \frac{1}{D n^2}$. By @lem:bppr-converge, from *each* vertex of $C$ the walk is at $t$ after $k$ steps with probability at least
$$ \frac1m - \Bigl( 1 - \frac{1}{D n^2} \Bigr)^k \geq \frac1n - e^{-\tau} \geq \frac1n - 2^{-\tau} \geq \frac1n - \frac{1}{2n} = \frac{1}{2n} . $$
Cut the $2nk$ steps into $2n$ blocks of $k$ steps. In each block, from whatever vertex it starts, the walk misses $t$ at the end with probability at most $1 - \frac{1}{2n}$. It misses $t$ at the end of all blocks with probability at most $\bigl( 1 - \frac{1}{2n} \bigr)^{2n} \leq \frac1e < \frac12$.
:::

For the row of $30$ rooms of the chapter opening the walk needs about $1000$ steps to spread out, and the machine keeps only two numbers below $30$ and a counter.

Can the coins be removed? For this problem they can.

::: theorem thm:bppr-reingold (Reingold) {lean="none: stated only; the proof is long"}
$\mathrm{UPATH} \in \mathrm{L}$.
:::

We do not prove this. O. Reingold's algorithm [@reingold2008] changes the graph in $O(\log n)$ rounds. Each round makes the gap larger and keeps the degree constant. At the end each component is a graph as in @sec:bppr-expanders. In such a graph all vertices are within a distance of $O(\log n)$, and a machine can try all short paths. The hard part is that all rounds together fit into $O(\log n)$ cells.

For general machines, let $\mathrm{BPL}$ be the class like $\mathrm{RL}$ with the error of $\mathrm{BPP}$. In a manuscript of 23 September 2026, OpenAI claims that $\mathrm{L} = \mathrm{RL} = \mathrm{BPL}$ [@openai2026am]; on 25 December 2026 this claim had not been refereed. In this book we do not use it.

::: check chk:bppr-walks
1. Let $G$ be the graph with two vertices, one edge between them and one loop at each. What is $\lambda(G)$?
2. Where does the proof of @thm:bppr-walk use that $G$ is undirected?
3. Why must the bound of the last display hold from each vertex of $C$, not only from $s$?
:::
