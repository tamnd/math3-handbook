---
title: Reachability in Lean
---

## Directed graphs in Mathlib {#sec:gra-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Mathlib has a structure `Digraph V` for a directed graph on a type `V` of vertices. Its one field `Adj : V → V → Prop` says which pairs are arcs. Reachability is the reflexive transitive closure of this relation, `Relation.ReflTransGen G.Adj`, and walks of length at least 1 give `Relation.TransGen G.Adj`. The listing defines a graph on four vertices with the arcs $01, 12, 20, 23$.

```lean
def G : Digraph (Fin 4) where
  Adj u v := (u, v) ∈ [((0 : Fin 4), (1 : Fin 4)), (1, 2), (2, 0), (2, 3)]

instance : DecidableRel G.Adj := fun u v => by unfold G; infer_instance

example : Relation.ReflTransGen G.Adj 0 3 := by
  apply Relation.ReflTransGen.head (b := 1) (by decide)
  apply Relation.ReflTransGen.head (b := 2) (by decide)
  exact Relation.ReflTransGen.single (by decide)

example : Relation.TransGen G.Adj 0 0 :=
  .tail (.tail (.single (show G.Adj 0 1 by decide)) (show G.Adj 1 2 by decide))
    (show G.Adj 2 0 by decide)

example : ¬ G.Adj 3 0 := by decide

#check @Quiver.Path
-- @Quiver.Path : {V : Type u_2} → [Quiver V] → V → V → Type (max u_2 u_1)
```

The first `example` builds the walk $0, 1, 2, 3$ one arc at a time: `head` puts an arc in front of a walk, and `single` is a walk of one arc. Each arc is checked by `decide`, since membership in a finite list is decidable. The second `example` is the cycle $0, 1, 2, 0$, built from the back with `tail`. Mathlib also has `Quiver.Path`, a type whose elements are the walks themselves, not only the fact that a walk exists. A program that returns a path, as the parent links of @alg:gra-bellman-ford do, matches this type better.

## Mutual reachability

The proof that $\leftrightarrow$ is an equivalence relation in @sec:gra-strong has three lines, and so has the Lean proof.

```lean
def Mutual {V : Type*} (G : Digraph V) (u v : V) : Prop :=
  Relation.ReflTransGen G.Adj u v ∧ Relation.ReflTransGen G.Adj v u

theorem mutual_equivalence {V : Type*} (G : Digraph V) : Equivalence (Mutual G) where
  refl _ := ⟨.refl, .refl⟩
  symm h := ⟨h.2, h.1⟩
  trans h k := ⟨h.1.trans k.1, k.2.trans h.2⟩
```

The field `refl` uses the walk of length 0 in both directions. The field `symm` swaps the two walks. The field `trans` joins the walks with `ReflTransGen.trans`, from $u$ to $v$ to $w$ and from $w$ to $v$ to $u$. The classes of `Mutual G` are the strong components of @def:gra-strong-component. The definition `Mutual` and the theorem are new.

## Graphs without directions

For a graph without directions, Mathlib states the facts of D1 for `SimpleGraph`.

```lean
example {V : Type*} (H : SimpleGraph V) : Equivalence H.Reachable :=
  H.reachable_is_equivalence

example {V : Type*} (H : SimpleGraph V) (hc : H.Connected) (u v w : V) :
    H.dist u w ≤ H.dist u v + H.dist v w :=
  hc.dist_triangle

#check @SimpleGraph.dist
-- @SimpleGraph.dist : {V : Type u_1} → SimpleGraph V → V → V → ℕ
```

`SimpleGraph.Reachable` is reachability, an equivalence relation whose classes are the connected components. `SimpleGraph.dist` counts the edges of a shortest walk, the distance that breadth-first search finds (@thm:bfs-distance), and it satisfies the triangle inequality in a connected graph. Mathlib has no weighted distance $\delta$ on a `Digraph`, so @thm:gra-bellman-ford and @thm:gra-floyd-warshall are not stated in Lean.

## Kahn's algorithm and linear extensions

A program in Lean can compute too. The function `kahn` repeats the step of @alg:gra-kahn: it picks the first remaining vertex that no remaining vertex has an arc into. The argument `fuel` bounds the number of steps, so that Lean accepts the recursion.

```lean
def kahn (n : ℕ) (arcs : List (ℕ × ℕ)) : List ℕ :=
  go n (List.range n) []
where
  go : ℕ → List ℕ → List ℕ → List ℕ
    | 0, _, out => out
    | fuel + 1, rest, out =>
      match rest.find? (fun v => arcs.all fun (u, w) => w != v || !rest.contains u) with
      | none => out
      | some v => go fuel (rest.erase v) (out ++ [v])

#eval kahn 6 [(0, 1), (0, 3), (1, 2), (3, 2), (3, 4), (2, 5), (4, 5)]
-- [0, 1, 3, 2, 4, 5]
#eval kahn 3 [(0, 1), (1, 2), (2, 1)]
-- [0]

example {α : Type*} (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s :=
  extend_partialOrder r
```

On the graph of @fig:gra-kahn, with $a, \dots, f$ as $0, \dots, 5$, the function gives the order $a, b, d, c, e, f$ of the figure. On the second graph the cycle $1, 2, 1$ blocks the output after 0, as @prop:gra-kahn says. The function is new and its correctness is not proved here. This is a computation on two inputs.

Reachability in an acyclic graph is a [[partial-order|partial order]], and a topological order is a total order that extends it. The theorem `extend_partialOrder` of Mathlib says that every partial order $r$ extends to a linear order $s$, with $r \le s$ as relations. For a finite acyclic graph this is the existence half of @thm:gra-topological-sort. The Mathlib proof uses Zorn's lemma, and it works for infinite sets too, but it does not compute an order. Mathlib also has `LinearExtension α`, a type that carries such a linear order. The bounds $O(n + m)$ of this chapter are not stated in Lean.
