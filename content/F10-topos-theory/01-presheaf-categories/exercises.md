---
title: Exercises
---

::: exercise exr:pshf-chain-four {level=1}
List the sieves on each stage of the chain $[4]$. Read the stage $3$ as the first day, and give the meaning of each truth value at this stage. Restrict each of them to the stage $1$.
:::

::: exercise exr:pshf-triangle-regular {level=1}
The triangle of @ex:pshf-classify has 18 subgraphs. Show that exactly 8 of them satisfy $\neg\neg A = A$. Use the description of $\neg\neg A$ after @fig:pshf-negation.
:::

::: exercise exr:pshf-endomap {level=1}
Let $\mathbb{N}$ be the monoid of the natural numbers under addition. Show that a presheaf on $\mathbb{N}$ is a set $X$ with one map $\sigma \colon X \to X$. Describe $\mathsf{y}(\ast)$ in these terms and draw it.
:::

::: exercise exr:pshf-omega-global {level=1}
Find the global elements of $\Omega$ for graphs. Check that they correspond to the subgraphs of $1$.
:::

::: exercise exr:pshf-omega-endomap {level=2}
For the monoid $\mathbb{N}$ of @exr:pshf-endomap, show that $\Omega(\ast)$ is in bijection with $\{0, 1, 2, \dots\} \cup \{\infty\}$. Find the action of $1 \in \mathbb{N}$ on it. For a subset $A$ of $X$ with $\sigma(A) \subseteq A$, what does $\chi_A(x)$ measure?
:::

::: exercise exr:pshf-opens {level=2}
Let $U$ and $V$ be two open sets of a space, neither of them inside the other. Count the sieves on each object of the poset $\{U \cap V, U, V, U \cup V\}$.
:::

::: exercise exr:pshf-no-complement {level=2}
1. Show that the subgraph of $\mathsf{y}(E)$ with the one vertex $s$ has no complement in $\operatorname{Sub}(\mathsf{y}(E))$.
2. Show that in any Heyting algebra a complement of $a$, if it exists, is $\neg a$.
:::

::: exercise exr:pshf-peirce {level=2}
Let $P = \mathsf{y}(1)$ on the chain $[2]$. Find subpresheaves $A$ and $B$ with $((A \Rightarrow B) \Rightarrow A) \Rightarrow A \ne P$. So the law of Peirce fails.
:::

::: exercise exr:pshf-power-vertex {level=2}
For graphs, compute the power object $P\mathsf{y}(V)$. Show that it is the graph $K(\{0, 1\})$ of Section 1.9.
:::

::: exercise exr:pshf-groupoid-sum {level=2}
Let $\mathcal{C}$ be a groupoid and $P$ a presheaf on $\mathcal{C}$. Show that $P$ is a coproduct of subpresheaves, each of them the image of a map $\mathsf{y}(c) \to P$.
:::

::: exercise exr:pshf-triple-negation {level=2}
Show that $\neg\neg\neg a = \neg a$ in each Heyting algebra.
:::

::: exercise exr:pshf-exp-gsets {level=2 compute=true}
Let $G = \mathbb{Z}/3$, let $\mathsf{y} = \mathsf{y}(\ast)$, and let $2$ be a set with two elements and the trivial action. Use `Exponential` and `Nat` of `examples/F10/sieves` to find the sizes of $2^{\mathsf{y}}$, $\mathsf{y}^2$, $\mathsf{y}^1$ and $\mathsf{y}^{\mathsf{y}}$, and the number of their global elements. Explain each number by hand.
:::

::: exercise exr:pshf-lean-sieves {level=2 lean=true}
Mathlib has sieves as `CategoryTheory.Sieve`, and a preorder is a category. For a sieve $S$ on $x$, let $D(S)$ be the set of the $y \le x$ whose arrow to $x$ is in $S$. Prove in Lean that $D(S)$ is a down-set inside $\{y : y \le x\}$ and that $D(S)$ determines $S$. Then prove that each such down-set is $D(S)$ for a sieve $S$.
:::

::: exercise exr:pshf-finite-distributive {level=3}
Let $L$ be a finite distributive lattice. Let $J$ be the set of its *join-irreducible* elements: the $j \ne 0$ such that $j = a \vee b$ gives $j = a$ or $j = b$.

1. Show that $L$ is a Heyting algebra.
2. Show that $a \mapsto \{ j \in J : j \le a \}$ is an isomorphism from $L$ to the lattice of the down-sets of $J$.
3. Conclude that $L$ is isomorphic to $\operatorname{Sub}(1)$ for presheaves on $J$.
:::

::: exercise exr:pshf-de-morgan {level=3}
Consider this condition on $\mathcal{C}$: each two arrows $f \colon d \to c$ and $f' \colon d' \to c$ have arrows $g$ and $g'$ with $fg = f'g'$. Show that it holds if and only if $\neg A \vee \neg\neg A = P$ for all presheaves $P$ on $\mathcal{C}$ and all $A \subseteq P$. Which of the running examples satisfy this?
:::

::: exercise exr:pshf-slice-exponential {level=3}
Let $P$ be a presheaf on $\mathcal{C}$, and let $\pi \colon \operatorname{el}(P) \to \mathcal{C}$ send $(c, x)$ to $c$. Show that $\pi^*(Y^X) \cong (\pi^* Y)^{\pi^* X}$ for all presheaves $X$ and $Y$ on $\mathcal{C}$. Under @thm:pshf-slice, $\pi^*$ sends $X$ to the projection $X \times P \to P$.
:::

::: exercise exr:pshf-monoid-truth {level=3}
Let $M$ be a monoid. Show that the terminal presheaf on $M$ has exactly two subpresheaves. Then show that for each $n \ge 2$ there is a monoid with exactly $n$ truth values at its one stage. Try $\{0, 1, \dots, k\}$ with the product $\max(a, b)$.
:::

::: exercise exr:pshf-cauchy {level=4 source=moerdijkvanoosten2007}
A presheaf $X$ is *projective* when for each epimorphism $p \colon Y \to Z$ each map $X \to Z$ is $p u$ for some $u \colon X \to Y$. It is *indecomposable* when it is not initial and each isomorphism $X \cong U + V$ has $U$ or $V$ initial. An idempotent $e = ee$ *splits* when $e = ip$ with $pi = 1$. This exercise shows that $\mathsf{PSh}(\mathcal{C})$ determines $\mathcal{C}$ when all idempotents of $\mathcal{C}$ split.

1. Show that each $\mathsf{y}(c)$ is projective and indecomposable.
2. Show that a retract of a projective indecomposable presheaf is projective and indecomposable.
3. Let $X$ be projective and indecomposable. Use the epimorphism from the coproduct of $\mathsf{y}(c)$ over all elements $x \in X(c)$ to show that $X$ is a retract of some $\mathsf{y}(c)$.
4. Let $X$ be a retract of $\mathsf{y}(c)$, and let each idempotent of $\mathcal{C}$ split. Show that $X \cong \mathsf{y}(d)$ for some $d$.
5. Conclude: if all idempotents split in $\mathcal{C}$ and in $\mathcal{D}$, and $\mathsf{PSh}(\mathcal{C}) \simeq \mathsf{PSh}(\mathcal{D})$, then $\mathcal{C} \simeq \mathcal{D}$.
:::

## Talk about it

- For graphs, "the edge is in $A$" and "both ends of the edge are in $A$" are different truth values. Explain to a friend why, with @fig:pshf-omega-graph.
- The law of excluded middle fails for growing sets but holds for $G$-sets. What is it about time that breaks the law, and what about symmetry keeps it?
- *Teach it.* Take a friend through the book of names of Section 1.1. Let the friend find $\Omega$ for three days before you show @ex:pshf-sieves.
- Project: List all graphs with at most two vertices and two edges. For each, count its subgraphs and the subgraphs with $\neg\neg A = A$ with the package of Section 1.4. Find a rule for the second number.
