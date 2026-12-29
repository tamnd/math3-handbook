---
title: Exercises
---

::: exercise exr:hits-circle-double {level=1}
Define $d : S^1 \to S^1$ by recursion, with $d(\mathrm{base}) \equiv \mathrm{base}$ and a path $\mathrm{ap}_d(\mathrm{loop}) = \mathrm{loop} \bullet \mathrm{loop}$. Then find a path from $\mathrm{ap}_d(\mathrm{loop}^{-1})$ to a concatenation of copies of $\mathrm{loop}^{-1}$.
:::

::: exercise exr:hits-suspension-small {level=1}
Prove $\Sigma \mathbf{0} \simeq \mathbf{2}$ with two maps and two homotopies. Then prove that $\Sigma \mathbf{1}$ is contractible, with the center $\mathrm{N}$.
:::

::: exercise exr:hits-pushout-empty {level=1}
Let $B, C : \mathcal{U}_i$. Prove that the pushout of $B \leftarrow \mathbf{0} \rightarrow C$ is equivalent to $B + C$.
:::

::: exercise exr:hits-pushout-identity {level=1}
Let $f : A \to B$. Prove that $\mathrm{inl} : B \to B \sqcup^A_{f, \mathrm{id}} A$ is an equivalence. Use maps out and @lem:hits-contract-base.
:::

::: exercise exr:hits-join-small {level=1}
Prove $A * \mathbf{0} \simeq A$, and prove that $A * \mathbf{1}$ is contractible.
:::

::: exercise exr:hits-cofiber-unit {level=2}
Let $!_A : A \to \mathbf{1}$. Prove that the cofiber of $!_A$ is $\Sigma A$, and that the cofiber of $\mathrm{id}_A$ is contractible.
:::

::: exercise exr:hits-wedge-maps {level=2}
Let $(A, a_0)$, $(B, b_0)$ and $(C, c_0)$ be pointed types. Prove $(A \vee B \to_\bullet C) \simeq (A \to_\bullet C) \times (B \to_\bullet C)$.
:::

::: exercise exr:hits-interval-funext {level=2}
Let $I$ be the pushout of $\mathbf{1} \leftarrow \mathbf{1} \rightarrow \mathbf{1}$, with the points $0 := \mathrm{inl}(\star)$ and $1 := \mathrm{inr}(\star)$ and the path $\mathrm{seg} := \mathrm{glue}(\star)$.

1. Prove that $I$ is contractible.
2. Let $f, g : A \to B$ and $H : f \sim g$. Use recursion on $I$ and its rules on points to build a path $f = g$. Use no function extensionality and no univalence.
:::

::: exercise exr:hits-pushout-cobase {level=2}
Let $f : A \to B$ be an equivalence and $g : A \to C$. Prove that $\mathrm{inr} : C \to B \sqcup^A C$ is an equivalence.
:::

::: exercise exr:hits-circle-families {level=2}
Prove $(S^1 \to \mathcal{U}_i) \simeq \sum_{X : \mathcal{U}_i} (X \simeq X)$. Then let $X : \mathcal{U}_i$ and $e : X \simeq X$, and prove that $\prod_{z : S^1} P_{(X, e)}(z)$ is equivalent to $\sum_{x : X} (e(x) = x)$.
:::

::: exercise exr:hits-cycles {level=2 compute=true}
Let $\sigma$ be the permutation of @ex:hits-two-cycles, and $T := \sum_{z : S^1} P_{(\mathrm{Fin}(5), \sigma)}(z)$. Prove that for $x, y : \mathrm{Fin}(5)$ there is a path $(\mathrm{base}, x) = (\mathrm{base}, y)$ in $T$ when $x$ and $y$ lie in the same cycle, and a map $((\mathrm{base}, x) = (\mathrm{base}, y)) \to \mathbf{0}$ when they do not. Then use the program in examples/F11/pushouts to count, for random permutations, the cycles and the components of the graph of the mapping torus.
:::

::: exercise exr:hits-join-graph {level=2 compute=true}
Draw $\mathrm{Fin}(m) * \mathrm{Fin}(n)$ as a graph, as in @ex:hits-join-fin. Count the vertices and edges, and prove that for $m, n \ge 1$ the graph has $(m - 1)(n - 1)$ independent cycles. Check the count with the program for $m, n \le 5$. This count is about the picture, and it proves no theorem of type theory.
:::

::: exercise exr:hits-euler {level=2 compute=true}
Let $A$, $B$ and $C$ be finite cell complexes and let the two maps be cellular. In topology the homotopy pushout of $B \leftarrow A \rightarrow C$ is the double mapping cylinder. Prove $\chi(B \sqcup^A C) = \chi(B) + \chi(C) - \chi(A)$ for the Euler characteristic. Compute $\chi(\Sigma A)$ and $\chi(A * B)$ from it, and check the values for spheres with the program. This is a statement on finite complexes, and it proves no theorem of type theory.
:::

::: exercise exr:hits-join-assoc {level=3}
Prove $A * B \simeq B * A$ with two maps and two homotopies. Then prove $(A * B) * C \simeq A * (B * C)$ with @cor:hits-yoneda-data. Use as data three maps into $Y$, three families of paths between their values, and a family of paths between paths.
:::

::: exercise exr:hits-cofiber-wedge {level=2}
Let $(A, a_0)$ and $(B, b_0)$ be pointed types. Prove that the cofiber of $\mathrm{inl} : A \to A \vee B$ is equivalent to $B$.
:::

::: exercise exr:hits-betti-joins {level=2 compute=true}
Build finite cell complexes for $S^1 * S^1$, $S^1 * \mathbf{2}$ and $S^1 * \mathrm{Fin}(3)$ with the double mapping cylinder, and compute their rational Betti numbers with the program. Compare with @cor:hits-join-circles and @prop:hits-join-two. The numbers belong to finite models, and they prove no theorem of type theory.
:::

::: exercise exr:hits-lean-pushout {level=2 lean=true}
In Lean, form the pushout of $\mathbf{1} \leftarrow \mathbf{2} \rightarrow \mathbf{1}$ as a quotient of `Unit ⊕ Unit`, and prove that any two of its elements are equal. Compare with @ex:hits-two-poles, @thm:hits-circle-suspension and @prop:hits-loop-nontrivial.

```lean
def r : Unit ⊕ Unit → Unit ⊕ Unit → Prop :=
  fun x y => ∃ _b : Bool, x = Sum.inl () ∧ y = Sum.inr ()

example : ∀ p q : Quot r, p = q := by
  sorry
```
:::

## Talk about it

- Tell a friend why a ring glued from two sticks is a circle, while a set glued from two points along two equations is one point.
- The rule on points of a higher inductive type holds by a judgement, and the rule on paths only by a path. Discuss what would change in @sec:hits-flattening if both rules were judgements, as in @sec:hits-known.
- *Teach it.* Explain @cor:hits-flattening-circle with @fig:hits-mapping-torus. Let your listener choose a permutation of five points, and predict the circles of the total space.
- Project: Extend the program in examples/F11/pushouts to the torus, as the homotopy pushout of $S^1 \vee S^1 \leftarrow S^1 \rightarrow \mathbf{1}$, where the left map runs along the loop $a \bullet b \bullet a^{-1} \bullet b^{-1}$. Compute its Betti numbers $1, 2, 1$.
