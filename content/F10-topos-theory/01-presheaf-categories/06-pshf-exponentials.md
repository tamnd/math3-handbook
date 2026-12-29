---
title: Functions and sets of subsets
---

In set theory, the functions from $P$ to $Q$ form a set $Q^P$, and the subsets of $X$ form a set $PX$. Varying sets have both. The values at a stage are forced by the Yoneda lemma, as for $\Omega$, and they hold more than one might guess.

## Exponentials

F6 proves that $\mathsf{PSh}(\mathcal{C})$ is cartesian closed (@thm:mcc-presheaf-ccc). The exponential has the value
$$ Q^P(c) = \operatorname{Nat}(\mathsf{y}(c) \times P, Q) $$
at the stage $c$. For $f \colon d \to c$, restriction is $\theta \cdot f = \theta \, (\mathsf{y}(f) \times 1_P)$, and evaluation is $\operatorname{ev}_c(\theta, x) = \theta_c(1_c, x)$. There is no other choice. If $Q^P$ exists, then the Yoneda lemma and the adjunction give
$$ Q^P(c) \cong \operatorname{Hom}(\mathsf{y}(c), Q^P) \cong \operatorname{Hom}(\mathsf{y}(c) \times P, Q) . $$

So an element $\theta$ of $Q^P$ at the stage $c$ is not only a function $P(c) \to Q(c)$. For each arrow $f \colon d \to c$, it gives a function $x \mapsto \theta_d(f, x)$ from $P(d)$ to $Q(d)$. These functions commute with restriction: $\theta_d(f, x) \cdot g = \theta_e(fg, x \cdot g)$. An element at the stage $c$ is a function at $c$ together with its future at all the stages after $c$.

::: example ex:pshf-exp-chain (Functions on the chain with two elements)
Let $\mathcal{C} = [2]$, with $f \colon 0 \to 1$. The stage $1$ is the first day. Here $\mathsf{y}(1)$ is the terminal presheaf, so $Q^P(1) = \operatorname{Nat}(P, Q)$: a function at the first day is a whole map of presheaves. The presheaf $\mathsf{y}(0)$ has one element at the stage $0$ and none at $1$. So $Q^P(0)$ is the set of all functions $P(0) \to Q(0)$. For example, let $P(1) = \{p, p'\}$ and $P(0) = \{p_0\}$, with $Q = P$. An element of $Q^P(1)$ must send $p_0$ to $p_0$, and it can send $p$ and $p'$ anywhere. So $P^P$ has four elements at the first day and one at the second.
:::

The global elements of $Q^P$ are the maps $1 \to Q^P$, which correspond to the maps $1 \times P \to Q$. So they are the maps of presheaves $P \to Q$. The other elements of $Q^P$ are partial: they are functions from some stage on.

::: example ex:pshf-exp-graph (The exponential of an edge by itself)
Let $A = \mathsf{y}(E)$ be the graph with one edge $e$ from the vertex $0 = s$ to the vertex $1 = t$. A vertex of $A^A$ is a map $\mathsf{y}(V) \times A \to A$. The graph $\mathsf{y}(V) \times A$ has the two vertices of $A$ and no edge. So the vertices of $A^A$ are the four functions $\{0, 1\} \to \{0, 1\}$: the constants $c_0$ and $c_1$, the identity $\mathrm{id}$, and the swap $w$.

An edge of $A^A$ is a map $\theta \colon \mathsf{y}(E) \times A \to A$. The graph $\mathsf{y}(E) \times A = A \times A$ has the four vertices $(i, j)$ and the one edge $(e, e)$ from $(0, 0)$ to $(1, 1)$. So $\theta(0, 0) = 0$ and $\theta(1, 1) = 1$, and the values $\theta(0, 1)$ and $\theta(1, 0)$ are free. This gives four edges. The source of $\theta$ is $\theta \cdot s$, the function $j \mapsto \theta(0, j)$, and its target is $j \mapsto \theta(1, j)$. The four edges are
$$ c_0 \to \mathrm{id} , \qquad c_0 \to c_1 , \qquad \mathrm{id} \to \mathrm{id} , \qquad \mathrm{id} \to c_1 . $$
The graph $A^A$ is drawn in @fig:pshf-exponential.
:::

::: figure fig:pshf-exponential {fig=f10-pshf-exponential width=0.7}
The exponential $A^A$ for the graph $A$ with one edge. Its four vertices are the functions on the two vertices of $A$. Its four edges are the ways to extend such functions along the edge. The swap $w$ has no edge: it cannot be continued along the edge of $A$. The program computes $A^A$ from the definition and checks that it has exactly one loop.
:::

The one loop $\mathrm{id} \to \mathrm{id}$ is the one global element of $A^A$. It is the one map of graphs $A \to A$, the identity. The vertex $w$ is a function on the vertices of $A$ that no map of graphs extends. So $A^A$ holds candidates for maps, and its edges record which candidates go together.

## Power objects

Take $Q = \Omega$. A map $\mathsf{y}(c) \times X \to \Omega$ is a subpresheaf of $\mathsf{y}(c) \times X$, by @thm:pshf-classifier. So the presheaf $PX = \Omega^X$ has the value
$$ PX(c) \cong \operatorname{Sub}(\mathsf{y}(c) \times X) , $$
and restriction along $f$ is the pullback along $\mathsf{y}(f) \times 1_X$. An element of $PX$ at the stage $c$ is a subset of $X$ that varies over the stages after $c$. The *membership relation* $\in_X \subseteq PX \times X$ is the subpresheaf classified by $\operatorname{ev} \colon \Omega^X \times X \to \Omega$. At the stage $c$ it holds the pairs $(R, x)$ with $(1_c, x) \in R(c)$.

::: proposition prop:pshf-power (Power objects of presheaves) {lean="none: the power object is built from the exponential and the classifier, and this chapter has no Lean ties"}
Let $X$ and $P$ be presheaves on $\mathcal{C}$. For each subpresheaf $R \subseteq P \times X$ there is exactly one map $\rho \colon P \to PX$ with
$$ R = (\rho \times 1_X)^{-1}(\in_X) . $$
So $(PX, \in_X)$ is a **power object** of $X$: it classifies the relations between each presheaf and $X$.
:::

::: proof
By @thm:pshf-classifier, the map $\chi \mapsto \chi^{-1}(\top)$ is a bijection from $\operatorname{Hom}(P \times X, \Omega)$ to $\operatorname{Sub}(P \times X)$. By @def:mcc-cartesian-closed, the map $\rho \mapsto \operatorname{ev} (\rho \times 1_X)$ is a bijection from $\operatorname{Hom}(P, \Omega^X)$ to $\operatorname{Hom}(P \times X, \Omega)$. The composite of the two bijections sends $\rho$ to
$$ \bigl(\operatorname{ev} (\rho \times 1_X)\bigr)^{-1}(\top) = (\rho \times 1_X)^{-1}\bigl(\operatorname{ev}^{-1}(\top)\bigr) = (\rho \times 1_X)^{-1}(\in_X) . $$
The first step holds at each stage for preimages of sets. So each $R$ is this preimage for exactly one $\rho$.
:::

For sets, $PX$ is the set of the subsets of $X$, and $\in_X$ is membership. For presheaves, the global elements of $PX$ are the maps $1 \to PX$, so by the proposition they are the subpresheaves of $1 \times X \cong X$. The other elements are subsets that exist only from some stage on.

::: check chk:pshf-exponentials
1. In @ex:pshf-exp-chain, find $P^P$ when $P(1) = P(0) = \{p\}$, and when $P(1) = \{p\}$ and $P(0) = \{p_0, p_0'\}$.
2. For a group $G$, show that $Q^P$ is the set of all functions $P \to Q$, with $(\theta \cdot g)(x) = \theta(x \cdot g^{-1}) \cdot g$.
3. Why does the vertex $c_1$ of @ex:pshf-exp-graph have no edge that leaves it?
:::
