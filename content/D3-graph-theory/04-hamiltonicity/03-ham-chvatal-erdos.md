---
title: The Chvátal-Erdős theorem
---

The conditions so far count degrees. A graph can have small degrees and still be Hamiltonian for a structural reason: it is hard to cut, and it has no large set of vertices that avoid each other. Chvátal and Erdős compared two numbers [@chvatal1972]. The connectivity $\kappa(G)$ of Chapter 1 is the least size of a separating set. The independence number $\alpha(G)$ of D1 is the largest size of an [[independent-set|independent set]].

::: theorem thm:ham-chvatal-erdos (Chvátal and Erdős) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Let $G$ have $n \ge 3$ vertices. If $\kappa(G) \ge \alpha(G)$, then $G$ is Hamiltonian.
:::

::: proof
Write $k = \kappa(G)$. If $\alpha(G) = 1$, then $G = K_n$, which is Hamiltonian. So let $\alpha(G) \ge 2$. Then $k \ge 2$, and $G$ has a cycle. Let $C$ be a longest cycle. By @prop:kcon-dirac-cycle, every $k$ vertices lie on a common cycle, so $C$ has at least $k$ vertices.

Suppose that some vertex $x$ does not lie on $C$. By the fan lemma (@lem:kcon-fan), there are $k$ paths $P_1, \dots, P_k$ from $x$ to $V(C)$ that share only $x$ and meet $C$ only at their ends $u_1, \dots, u_k$. Fix a direction around $C$, and let $u_i^+$ be the vertex after $u_i$. We show three facts. Each of them says that a cycle longer than $C$ would exist.

1. No $u_i^+$ is an end $u_j$. Otherwise, replace the edge $u_i u_j$ of $C$ by the path $P_i$ backward from $u_i$ to $x$ and then $P_j$ forward to $u_j$. The new cycle contains $x$ as well.
2. No $u_i^+$ is adjacent to $x$. Otherwise, replace the edge $u_i u_i^+$ by $P_i$ backward to $x$ and the edge $x u_i^+$.
3. No two vertices $u_i^+$ and $u_j^+$ are adjacent. Otherwise, take this cycle: from $x$ along $P_i$ to $u_i$, then backward along $C$ from $u_i$ to $u_j^+$, the edge $u_j^+ u_i^+$, forward along $C$ from $u_i^+$ to $u_j$, and back along $P_j$ to $x$. It uses every vertex of $C$ and also $x$.

The vertices $u_1^+, \dots, u_k^+$ are distinct, since the ends $u_i$ are distinct, and none of them is $x$. By facts 2 and 3, the set $\{x, u_1^+, \dots, u_k^+\}$ is independent. It has $k + 1 > \alpha(G)$ vertices, a contradiction. So $C$ contains every vertex.
:::

@fig:ham-chvatal-erdos shows the third fact. The dashed edge would let a cycle go out along one fan path, around $C$ in both directions, and back along another fan path.

::: figure fig:ham-chvatal-erdos {fig=d3-ham-chvatal-erdos width=0.6}
The proof of @thm:ham-chvatal-erdos with $k = 3$. The cycle $C$ is the circle, and $x$ lies off it. Three fan paths join $x$ to $u_1, u_2, u_3$, and the hollow vertices come next along $C$ in the clockwise direction. If the dashed edge were present, the cycle $x$, $u_1$, back along $C$ to $u_2^+$, $u_1^+$, along $C$ to $u_2$, $x$ would be longer than $C$.
:::

The theorem is sharp. The graph $K_{k,k+1}$ has $\kappa = k$ and $\alpha = k + 1$, and it is not Hamiltonian. The Petersen graph has $\kappa = 3$ and $\alpha = 4$. For $K_{k,k}$ both numbers are $k$, and the theorem gives a Hamiltonian cycle. The condition does not look at degrees at all.

The join with $K_1$ gives the version for paths.

::: corollary cor:ham-path-chvatal-erdos (Paths) {lean="none: rests on thm:ham-chvatal-erdos"}
If $\kappa(G) \ge \alpha(G) - 1$, then $G$ is traceable.
:::

::: proof
If $G$ has one vertex, it is traceable. Otherwise let $G' = G \vee K_1$, with the new vertex $y$. Every separating set of $G'$ contains $y$, since $y$ is adjacent to all other vertices, and it separates $G$ after $y$ is removed. So $\kappa(G') \ge \kappa(G) + 1$, and this also holds when $G'$ is complete. An independent set of $G'$ with two or more vertices does not contain $y$, so $\alpha(G') = \alpha(G)$. Hence $\kappa(G') \ge \alpha(G')$, and $G'$ has at least three vertices. By @thm:ham-chvatal-erdos, $G'$ is Hamiltonian, and @prop:ham-traceable finishes the proof.
:::

The test of `examples/D3/hamilton` checks @thm:ham-chvatal-erdos on random graphs. It computes $\kappa$ with the flow program of Chapter 1 and $\alpha$ by a search, and it finds over 200 graphs with $\kappa \ge \alpha$, all of them Hamiltonian.

::: check chk:ham-chvatal-erdos
1. Compute $\kappa$ and $\alpha$ for the cycle $C_n$, the wheel $W_n$ (a cycle $C_n$ and one vertex joined to all of it) and the cube $Q_3$. Where does the theorem apply?
2. Why are the vertices $u_i^+$ in the proof different from $x$?
3. The Petersen graph has a Hamiltonian path. Which statement of this section shows it?
:::
