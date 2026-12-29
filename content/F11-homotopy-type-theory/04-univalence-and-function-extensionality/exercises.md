---
title: Exercises
---

::: exercise exr:uafe-ua-id {level=1}
Let $((g, \eta), (h, \varepsilon))$ be the data that the axiom gives for $\mathrm{idtoeqv} : (A = A) \to (A \simeq A)$. Suppose we had defined $\mathrm{ua}$ as the right inverse $h$ and not as $g$. Give a path $h(\mathrm{id}_A) = \mathrm{refl}_A$. Use the homotopy $\gamma : g \sim h$ of @lem:eqvt-biinv-inverse.
:::

::: exercise exr:uafe-ua-inverse {level=1}
For $e = (f, ((g, \eta), (h, \varepsilon))) : A \simeq B$ let $(g, \eta, \varepsilon')$ be the inverse of part 1 of @lem:eqvt-biinv-inverse, and put $e^{-1} := (g, ((f, \varepsilon'), (f, \eta))) : B \simeq A$.

1. Give a path $\mathrm{id}_A^{-1} = \mathrm{id}_A$ in $A \simeq A$.
2. Give a path $\mathrm{idtoeqv}(p^{-1}) = \mathrm{idtoeqv}(p)^{-1}$ for each $p : A = B$.
3. Give a path $\mathrm{ua}(e^{-1}) = \mathrm{ua}(e)^{-1}$.
:::

::: exercise exr:uafe-transport-maps {level=1}
Let $f : \mathbf{2} \to \mathbf{2}$. Prove that $\mathrm{transport}^{X \mapsto (X \to X)}(\mathrm{ua}(\mathrm{exch}), f)$ is equal to $\mathrm{exch} \circ f \circ \mathrm{exch}$. Compute the result for each of the four maps $\mathbf{2} \to \mathbf{2}$.
:::

::: exercise exr:uafe-zero-one {level=1}
1. Let $C$ be a family over $\mathbf{0}$. Prove that $\prod_{x : \mathbf{0}} C(x)$ is contractible.
2. Let $A$ be a type. Prove that $A \to \mathbf{1}$ is contractible.
:::

::: exercise exr:uafe-two-maps {level=1}
Let $A$ be a type. Prove $(\mathbf{2} \to A) \simeq A \times A$. Say which composite needs @thm:uafe-funext.
:::

::: exercise exr:uafe-fin3-loops {level=2}
Prove that each $p : \mathrm{Fin}(3) = \mathrm{Fin}(3)$ in $\mathcal{U}_0$ is equal to $\mathrm{ua}(\sigma)$ for one of the six permutations $\sigma$ of @ex:uafe-fin3. Together with that example, this shows that $\mathrm{Fin}(3) = \mathrm{Fin}(3)$ has exactly six elements up to paths.
:::

::: exercise exr:uafe-weak-from-pointwise {level=2}
Suppose that for all $A$, all families $P$ over $A$ and all $f, g : \prod_{x : A} P(x)$ we have a map $(f \sim g) \to (f = g)$, with no law. Prove weak function extensionality, the statement of @thm:uafe-weak-funext. Then explain with the proof of @thm:uafe-funext why the map gives the full function extensionality.
:::

::: exercise exr:uafe-function-types {level=2}
Let $A \simeq A'$ and $B \simeq B'$, with all four types in $\mathcal{U}$. Prove $(A \to B) \simeq (A' \to B')$ twice: once by equivalence induction, and once with function extensionality and no use of $\mathrm{ua}$.
:::

::: exercise exr:uafe-w-nat {level=2}
Add the W-types of F7 (@def:indt-w-type) to the rules. Let $W$ be the W-type with the labels $\mathbf{2}$ and the branch types $B(0_{\mathbf{2}}) := \mathbf{0}$ and $B(1_{\mathbf{2}}) := \mathbf{1}$. Prove $W \simeq \mathbb{N}$. Say at which step you use function extensionality, and compare with @prop:indt-nat-w.
:::

::: exercise exr:uafe-sigma-to-a {level=2}
Let $A : \mathcal{U}$. Prove that $\sum_{X : \mathcal{U}} (X \simeq A)$ is contractible.
:::

::: exercise exr:uafe-natural-endo {level=2}
Let $g : \prod_{X : \mathcal{U}_0} (X \to X)$. Prove that $g(\mathbf{2})(\mathrm{exch}(b)) = \mathrm{exch}(g(\mathbf{2})(b))$ for each $b : \mathbf{2}$. Conclude that $g(\mathbf{2})$ is equal to $\mathrm{id}_{\mathbf{2}}$ or to $\mathrm{exch}$.
:::

::: exercise exr:uafe-monoids {level=2}
A monoid structure on $X$ is an element of
$$ \mathrm{Mon}(X) := \sum_{m : X \to X \to X} \ \sum_{u : X} \mathrm{Laws}(m, u), $$
where $\mathrm{Laws}(m, u)$ is the product of the three types $\prod_{x} (m(u, x) = x)$, $\prod_{x} (m(x, u) = x)$ and $\prod_{x, y, z} (m(m(x, y), z) = m(x, m(y, z)))$. Let $l$ and $l'$ prove the laws for $(\mathrm{and}, 1_{\mathbf{2}})$ and for $(\mathrm{or}, 0_{\mathbf{2}})$. Prove $(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}}, l) = (\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}}, l')$ in $\sum_{X : \mathcal{U}_0} \mathrm{Mon}(X)$.
:::

::: exercise exr:uafe-count-maps {level=2 compute=true}
Count the maps $f : \mathrm{Fin}(3) \to \mathrm{Fin}(2)$ by the size $k$ of the fiber over $1$. Then call $f$ and $f \circ \sigma$ alike for each permutation $\sigma$ of $\mathrm{Fin}(3)$. How many classes are there? For each class, count the permutations $\sigma$ with $f \circ \sigma = f$, and add up the inverses of these counts. Compare the sum with $2^3 / 3!$.
:::

::: exercise exr:uafe-lean-group {level=2 lean=true}
In Lean, `Equiv.group` carries a group structure along an equivalence. Let `e : α ≃ β` and let `β` be a group. Prove that `e` sends the transported product to the product. Then say which statements about the new group you get for free, and which ones you must transfer by hand. What would the univalence axiom give here?

```lean
example {α β : Type} [Group β] (e : α ≃ β) :
    letI := e.group
    ∀ x y : α, e (x * y) = e x * e y := by
  sorry
```
:::

::: exercise exr:uafe-induction-gives-ua {level=3}
Let $\mathcal{U}$ be a universe, and drop the univalence axiom for it.

1. Suppose that the conclusion of @thm:uafe-equivalence-induction holds for $\mathcal{U}$, for each $A$ and each family $P$. Prove that $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ is an equivalence for all $A, B : \mathcal{U}$.
2. Suppose only that $\sum_{B : \mathcal{U}} (A \simeq B)$ is contractible for each $A : \mathcal{U}$. Prove the same conclusion.
:::

::: exercise exr:uafe-lem-exch {level=3}
Suppose that $P + \neg P$ has an element for each $P : \mathcal{U}_0$ in which any two elements are equal. Construct $g : \prod_{X : \mathcal{U}_0} (X \to X)$ with $g(\mathbf{2}) = \mathrm{exch}$. Hint: use the hypothesis to decide, for each $X$, whether $\sum_{f : X \to X} \prod_{x : X} \neg(f(x) = x)$ is contractible.
:::

## Talk about it

- In set theory, "$\{0, 1\} = \{0, 1\}$" has no content beyond its truth. Explain to a friend what the two elements of $\mathbf{2} = \mathbf{2}$ are, and why the rules of Chapter 1 give no second element.
- @sec:uafe-funext proves function extensionality without using it. Discuss how one checks such a claim: which results does the proof cite, and what could go wrong?
- An equivalence carries data, but "$f$ is an equivalence" does not. Discuss why the type of inverses with two homotopies fails this test, and what the half adjoint law adds.
- *Teach it.* Explain at a blackboard how "and" becomes "or" along the exchange. Write the two tables, the map $T_e$ of @sec:uafe-structure, and the one check at the identity.
- Project: Extend the program in `examples/F11/univalence` to the group structures on $\mathrm{Fin}(4)$. Carry the addition of $\mathbb{Z}/4$ along each of the $24$ permutations, and count the different tables that you get. Compare the count with $24$ divided by the number of automorphisms of $\mathbb{Z}/4$.
