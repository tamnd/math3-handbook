---
title: Exercises
---

::: exercise exr:prd-chain {level=1}
Let $L$ be a chain with $n \ge 1$ elements. Show that $X(L)$ is a chain with $n - 1$ points.
:::

::: exercise exr:prd-square {level=1}
Show that $X(\mathbf{2} \times \mathbf{2})$ has two points that are not comparable. Check @thm:prd-recover (1) for this lattice.
:::

::: exercise exr:prd-two-by-three {level=1}
Let $\mathbf{3}$ be the chain $0 < a < 1$. Find the dual space $X(\mathbf{2} \times \mathbf{3})$ with its order, and check that it has six clopen up-sets.
:::

::: exercise exr:prd-closed-order {level=1}
Let $X$ be a Priestley space. Show that the set of the pairs $(x, y)$ with $x \le y$ is closed in $X \times X$.
:::

::: exercise exr:prd-ideals {level=2}
Let $L$ be a bounded distributive lattice. Show that $I \mapsto \bigcup_{a \in I} \widehat{a}$ is a bijection of the set of the ideals of $L$ onto the set of the open up-sets of $X(L)$. Show also that it keeps inclusion.
:::

::: exercise exr:prd-onto {level=2}
Let $h \colon L \to M$ be a bounded homomorphism such that $h^*$ is an order embedding. Show that $h$ is onto.
:::

::: exercise exr:prd-finite-subsets {level=2}
Let $L$ be the set of the finite subsets of $\mathbb{N}$, together with $\mathbb{N}$, ordered by inclusion. Show that $L$ is a bounded distributive lattice. Find $X(L)$ with its order and topology.
:::

::: exercise exr:prd-compute {level=2 compute=true}
For each of the distributive lattices with $8$ elements, compute the poset $J(L)$ and the lattice of the up-sets of $J(L)$ with the reversed order. Check that this lattice is isomorphic to $L$, and that there are $15$ such lattices up to isomorphism. Use the package `examples/A14/priestley`.
:::

::: exercise exr:prd-open-heyting {level=2}
Let $X$ be a topological space. Show that its open sets form a Heyting algebra, with $U \to V$ the interior of $(X \setminus U) \cup V$.
:::

::: exercise exr:prd-heyting-distributive {level=2}
Show that each Heyting algebra is a distributive lattice.
:::

::: exercise exr:prd-spec-z {level=3}
Let $\operatorname{Spec} \mathbb{Z}$ be the set of the prime ideals of $\mathbb{Z}$. Its closed sets are the sets $V(I)$ of the prime ideals that contain $I$, for the ideals $I$ of $\mathbb{Z}$; this is the Zariski topology.

1. Show that the open sets are $\varnothing$ and the sets that contain $(0)$ and miss finitely many ideals $(p)$.
2. Show that each open set is compact, and that $\operatorname{Spec} \mathbb{Z}$ is a spectral space.
3. Find the Priestley space of @thm:prd-spectral (2) for $\operatorname{Spec} \mathbb{Z}$: its topology and its order.
:::

::: exercise exr:prd-generators {level=3}
Let $S$ be a set. For a finite set $T \subseteq S$ put $e(T) = \bigcap_{s \in T} e(s)$, with $e(\varnothing) = 2^S$. Show that each clopen up-set of $2^S$ is a finite union of sets $e(T)$. Deduce that each element of the free bounded distributive lattice on $S$ is a finite join of finite meets of generators.
:::

::: exercise exr:prd-products {level=3}
Let $L$ be a bounded distributive lattice. Show that $L$ is isomorphic to a product $L_1 \times L_2$ of two lattices with at least two elements each exactly when the following holds. The space $X(L)$ is the union of two disjoint nonempty clopen sets, and no point of one is comparable with a point of the other.
:::

::: exercise exr:prd-local-ring {level=4}
Fix a prime number $p$. Let $S$ be the ring of the rational numbers $m/n$ with $p \nmid n$, as in @ex:prd-two-point-spectrum. Let $R$ be the ring of the pairs $(a, b) \in S \times S$ with $a - b \in pS$, with the operations by coordinates.

1. Show that $R$ is local: its non-units form an ideal $M$, which is then its only maximal ideal.
2. Show that $R$ has exactly three prime ideals.
3. Show that the set of the prime ideals of $R$ with the Zariski topology is homeomorphic to the spectral space of @fig:prd-spectral.
:::

::: exercise exr:prd-lean {level=2 lean=true}
In Lean, show that a partial order with the discrete topology has the separation property of @def:prd-priestley-space. Compare your proof with `exists_isClopen_upper_of_not_le`.

```lean
example {α : Type*} [PartialOrder α] [TopologicalSpace α] [DiscreteTopology α] {x y : α}
    (h : ¬x ≤ y) : ∃ U : Set α, IsClopen U ∧ IsUpperSet U ∧ x ∈ U ∧ y ∉ U := by
  sorry
```
:::

## Talk about it

- The proof that $a \mapsto \widehat{a}$ is injective uses the prime ideal theorem, which Chapter 2 proves with Zorn's lemma. Chapter 2 notes that its case for Boolean algebras is weaker than the axiom of choice (@sec:mdi-next). For which lattices of this chapter can you list all prime filters without it?
- A Priestley space carries a topology and an order, and a spectral space carries one topology. Discuss what each form makes easy.
- *Teach it.* Explain at a blackboard why $\mathbf{3}$ and $\mathbf{2} \times \mathbf{2}$ need an order on their spaces. Then explain how a clopen up-set of $X(L)$ becomes an element of $L$.
- Project: Extend the package to list the bounded homomorphisms between two finite distributive lattices. Check that their number is the number of maps between the dual posets that keep the order.
