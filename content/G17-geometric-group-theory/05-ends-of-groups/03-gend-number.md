---
title: "How many ends?"
---

A finite group has no end, $\mathbb{Z}^2$ has one, $\mathbb{Z}$ has two and $F_2$ infinitely many. This list is complete. The reason is that a group can move a finite set to any place of its Cayley graph.

::: lemma lem:gend-translates (Translates far away)
Let $X$ be the Cayley graph of an infinite group $G$ for a finite generating set. Let $A \subseteq G$ be a set such that only finitely many edges join $A$ to its complement. Let $K$ be a finite connected set of vertices with $1 \in K$. Then $gK \subseteq A$ for all but finitely many $g \in A$.
:::

::: proof
Let $g \in A$ with $gK \not\subseteq A$. The set $gK$ is connected, and it contains $g \in A$ and a point outside $A$. So it contains an end point $x$ of one of the finitely many edges that leave $A$. Then $g = xk^{-1}$ with $k \in K$. There are only finitely many such products.
:::

::: theorem thm:gend-number (The number of ends)
A finitely generated group has $0$, $1$, $2$ or infinitely many ends. If it has infinitely many, then its space of ends is homeomorphic to the Cantor set.
:::

::: proof
Let $G$ have at least three ends, and let $X$ be a Cayley graph of $G$. We show first that no end is isolated. That is, each set $U(K_0, C_0)$ that contains an end $\varepsilon$ contains a second one.

*Two ends near $\varepsilon$.* The number of infinite components of $X \setminus B(n)$ does not decrease with $n$, and it is at least $3$ for large $n$. So we can choose $n$ such that $K = B(n)$ contains $K_0$ and $X \setminus K$ has at least three infinite components. Let $C = \varepsilon(K)$. Then $C \subseteq C_0$. By @lem:gend-translates there is $g \in C$ with $gK \subseteq C$ (@fig:gend-three). The set $K$ is connected and disjoint from $gK$, so it lies in one component of $X \setminus gK$. Let $D_1$ and $D_2$ be two other infinite components of $X \setminus gK$. They exist since $X \setminus gK$ is the image of $X \setminus K$ under $g$. The set $D_i \cup gK$ is connected, because $D_i$ contains a neighbour of $gK$. It is disjoint from $K$ and contains $gK \subseteq C$. So $D_i \subseteq C$. By @prop:gend-topology there is an end $\eta_i$ with $\eta_i(gK) = D_i$. The component $\eta_i(K \cup gK)$ lies in $D_i \subseteq C$ and in $\eta_i(K)$, so $\eta_i(K) = C$. So $\eta_1$ and $\eta_2$ are two ends in $U(K, C) \subseteq U(K_0, C_0)$.

A finite metric space has only isolated points. So $\operatorname{Ends}(G)$ is infinite.

*The Cantor set.* The sets $U(B(n), C)$ with $C$ an infinite component of $X \setminus B(n)$ are countably many. We write them as a list $U_1, U_2, \dots$. Each of them is open and closed, and for two different ends one of them contains exactly one of the two. For each finite word $w$ in the letters $0$ and $1$ we construct a set $E_w \neq \emptyset$ of ends that is open and closed. Let $E_\emptyset = \operatorname{Ends}(G)$. Suppose that $E_w$ is given for a word $w$ of length $n - 1$. If $E_w \cap U_n$ and $E_w \setminus U_n$ are not empty, let these be $E_{w0}$ and $E_{w1}$. If one of them is empty, use another $U_j$ in the same way. There is one, since the open set $E_w$ contains two different ends.

Let $\sigma = \sigma_1\sigma_2\dots$ be an infinite sequence of the digits $0$ and $1$. The sets $E_{\sigma_1 \dots \sigma_n}$ decrease and are closed and not empty. By compactness they have a common end. There is only one, because for each $n$ the set $E_{\sigma_1 \dots \sigma_n}$ lies in $U_n$ or is disjoint from it. For each $n$ the sets $E_w$ with $w$ of length $n$ are a partition of $\operatorname{Ends}(G)$. So we get a bijection from $\operatorname{Ends}(G)$ to the sequences. Two ends that lie in the same $E_w$ have sequences that agree up to the length of $w$. So by @eq:cpt-cantor-map we get a continuous bijection from the compact space $\operatorname{Ends}(G)$ to the Cantor set, and it is a homeomorphism (@thm:tcpt-homeomorphism).
:::

The graph with three rays from one point has three ends. By the theorem it is not quasi-isometric to a group. The comb of @exr:gend-comb has infinitely many ends, but most of them are isolated. So it is not quasi-isometric to a group either.

In a product the path around a ball goes along one factor at a time.

::: proposition prop:gend-product (Products)
Let $G$ and $H$ be infinite finitely generated groups. Then $G \times H$ has one end.
:::

::: proof
Let $S$ and $T$ be finite generating sets of $G$ and $H$. Then $S \times \{ 1 \}$ and $\{ 1 \} \times T$ together generate $G \times H$. A finite set $K$ lies in $Q = B_G(n) \times B_H(n)$ for some $n$. Choose $g_1 \in G$ and $h_1 \in H$ of length more than $n$. We join each point $(g, h)$ outside $Q$ to $(g_1, h_1)$ by a path that avoids $Q$.

If $|g| > n$, then we change the second coordinate from $h$ to $h_1$ by generators of $H$. The first coordinate remains $g$, so the path avoids $Q$. Then the second coordinate is $h_1$ with $|h_1| > n$, and we change the first from $g$ to $g_1$. If $|h| > n$, then we begin with the first coordinate. So the outside of $Q$ is connected. Each infinite component of the graph without $K$ contains points outside $Q$. So there is only one.
:::

In the lamplighter group a lamp far away plays the role of the large coordinate.

::: example ex:gend-lamplighter (The lamplighter group has one end)
An element of $L_2$ is a pair $(A, p)$ of the finite set $A$ of the lit lamps and the place $p$ of the man (@def:wmet-lamplighter). The generator $a$ changes the lamp at $p$, and $t^{\pm1}$ is a step to $p \pm 1$. Let $K_n$ be the set of the pairs with $A \subseteq [-n, n]$ and $|p| \leq n$. It is finite, and each finite set lies in some $K_n$. Let $q = n + 1$. We join each $(A, p)$ outside $K_n$ to $(\{ q \}, q)$ and stay outside $K_n$.

Suppose first that a lamp $m \in A$ with $|m| > n$ is lit. As long as it is lit, each state is outside $K_n$. So the man walks to $q$ and lights the lamp there if it is dark. Now the lamp $q$ is lit, and it protects the path. The man switches off all other lamps and returns to $q$. If $A \subseteq [-n, n]$, then $|p| > n$. So the lamp at $p$ is dark, and the man begins by lighting it. So $L_2$ has one end.
:::

The Heisenberg group $H(\mathbb{Z})$ also has one end. It has the infinite cyclic normal subgroup $\langle z \rangle$ of infinite index, and @exr:gend-normal applies. For $BS(1, 2)$ see @exr:gend-bs. A free product of two finitely generated groups has infinitely many ends, if the factors are not trivial and not both of order $2$ (@exr:gend-free-product).

::: check chk:gend-number
1. How many ends has $F_2 \times \mathbb{Z}$? How many has $F_2 \times \mathbb{Z}/2$?
2. Where does the proof of @thm:gend-number use that there are at least three infinite components, and not two?
3. Walk in $L_2$ from $(\emptyset, 5)$ to $(\{ 3 \}, 3)$ and stay outside $K_2$. How many steps do you need?
4. Which spaces of ends have the graphs $T_3$ and $T_4$? Are they homeomorphic?
:::
