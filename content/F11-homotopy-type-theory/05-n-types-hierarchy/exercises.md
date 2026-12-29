---
title: Exercises
---

::: exercise exr:ntyp-small-props {level=1}
Prove that $\mathbf{0}$ and $\mathbf{1}$ are propositions and that $\mathbf{2}$ is not. Which of the three is contractible?
:::

::: exercise exr:ntyp-product-prop {level=1}
Let $A$ and $B$ be propositions. Prove that $A \times B$ is a proposition. Does the proof use function extensionality?
:::

::: exercise exr:ntyp-sum-prop {level=1}
Let $A$ and $B$ be propositions. Prove that $A + B$ is a proposition exactly when $A \times B \to \mathbf{0}$ has an element. Use @thm:pths-coproduct.
:::

::: exercise exr:ntyp-negation-prop {level=1}
Let $A : \mathcal{U}_i$. Prove that $\neg A$ is a proposition. Say where you use @thm:uafe-funext, and for which universe.
:::

::: exercise exr:ntyp-retract-set {level=1}
Let $A$ be a retract of a set $B$. Prove that $A$ is a set, without the use of @thm:ntyp-closure. Follow the proof of part 1 of that theorem at one level only.
:::

::: exercise exr:ntyp-product-factor {level=2}
Let $A \times B$ be an $n$-type, and let $b : B$. Prove that $A$ is an $n$-type. Then show by the example $\mathbf{2} \times \mathbf{0}$ that the element $b$ is needed, for $n = -1$.
:::

::: exercise exr:ntyp-stable-set {level=2}
Let $A$ be a type with an element of $\prod_{x, y : A} \neg\neg(x = y) \to (x = y)$. Prove that $A$ is a set. Which step uses function extensionality?
:::

::: exercise exr:ntyp-embedding-injective {level=2}
Let $f : A \to B$ be a map between sets. Prove that $\mathrm{isEmb}(f)$ has an element exactly when $\mathrm{inj}(f)$ has one.
:::

::: exercise exr:ntyp-point-two {level=2}
Let $f : \mathbf{1} \to \mathcal{U}_0$ have the value $\mathbf{2}$, as in @sec:ntyp-subtypes.

1. Prove that $\mathrm{inj}(f)$ has an element.
2. For $q : \mathbf{2} = \mathbf{2}$, prove that the fiber of $\mathrm{ap}_f : (\star = \star) \to (\mathbf{2} = \mathbf{2})$ over $q$ is equivalent to $\mathrm{refl}_{\mathbf{2}} = q$.
3. Find the fibers over $\mathrm{refl}_{\mathbf{2}}$ and over $\mathrm{ua}(\mathrm{exch})$. Conclude that $f$ is not an embedding.
:::

::: exercise exr:ntyp-prop-type-set {level=2}
Prove without @thm:ntyp-type-of-types that $\mathrm{hProp}_{\mathcal{U}_i}$ is a set, with @prop:ntyp-prop-extensionality. Then prove that $\mathrm{pr}_1 : \mathrm{hProp}_{\mathcal{U}_i} \to \mathcal{U}_i$ is an embedding.
:::

::: exercise exr:ntyp-nat-order {level=2}
Define $\mathrm{le} : \mathbb{N} \to \mathbb{N} \to \mathcal{U}_0$ by recursion: $\mathrm{le}(0, n) := \mathbf{1}$, $\mathrm{le}(\mathrm{succ}(m), 0) := \mathbf{0}$ and $\mathrm{le}(\mathrm{succ}(m), \mathrm{succ}(n)) := \mathrm{le}(m, n)$. Let $R(m, n) := \mathrm{le}(m, n) \times \mathrm{le}(n, m)$.

1. Prove that $\mathbb{N}$ is a set by @thm:ntyp-relation-set with this relation. Do not use @prop:pths-nat-codes, @ex:ntyp-nat-codes or @thm:ntyp-hedberg.
2. The order $m \le n$ of @sec:ntyp-subtypes is $\sum_{k : \mathbb{N}} (m + k = n)$. Explain why the relation $(m \le n) \times (n \le m)$ is harder to use in part 1.
:::

::: exercise exr:ntyp-truncated-compose {level=2}
Let $f : A \to B$ and $g : B \to C$ be $n$-truncated maps. Prove that $g \circ f$ is $n$-truncated. Start with an equivalence
$$ \mathrm{fib}_{g \circ f}(z) \simeq \sum_{w : \mathrm{fib}_g(z)} \mathrm{fib}_f(\mathrm{pr}_1(w)). $$
:::

::: exercise exr:ntyp-set-loop-spaces {level=2}
Prove that $A$ is a set exactly when the type $a = a$ is contractible for every $a : A$. Use @lem:ntyp-set-loops, and no axiom. Then compare your proof with @prop:ntyp-loop-criterion at $n = 0$, which uses the axiom for the universe of $A$.
:::

::: exercise exr:ntyp-lem-two {level=2}
1. Let $\mathrm{LEM}_i$ have an element. Prove that $\mathrm{hProp}_{\mathcal{U}_i} \simeq \mathbf{2}$.
2. Let $\mathrm{LEM}_{i+1}$ have an element. Prove that $\mathrm{PR}_i$ has an element.
3. Say which universe axioms your proofs use.
:::

::: exercise exr:ntyp-sets-groupoid {level=2}
Let $\mathrm{Set}_{\mathcal{U}_0} :\equiv \mathcal{U}_0^{\le 0}$ be the type of sets in $\mathcal{U}_0$. Prove that it is a $1$-type and that it is not a set.
:::

::: exercise exr:ntyp-local-hedberg {level=3}
Let $a : A$, and let $d : \prod_{x : A} (a = x) + \neg(a = x)$. Prove that $a = x$ is a proposition for every $x : A$. Then give an example of a type that is not a set, with a point $a$ for which such a $d$ exists.
:::

::: exercise exr:ntyp-groupoid-levels {level=2 compute=true}
Write a program that finds the level of a finite groupoid, given as a list of components, each with a Cayley table of its loop group. The level is $-2$ for one component with a trivial loop group and $-1$ for no object. It is $0$ if all loop groups are trivial and there are two or more components, and $1$ otherwise. Check the rule of @ex:ntyp-groupoid-product on $1000$ random pairs. The program in `examples/F11/levels` does this; compare your program with it.
:::

::: exercise exr:ntyp-lean-subsingleton {level=2 lean=true}
In Lean, prove that any two proofs of an equation are equal. Then say which level of @def:ntyp-n-type this gives every type of Lean, and why the levels above $0$ have no content in Lean.

```lean
universe u

example {α : Sort u} (a b : α) : Subsingleton (a = b) := by
  sorry
```
:::

## Talk about it

- In set theory, "$x$ is a set" is true of every object. In this chapter it is a property that a type may fail. Explain to a friend why $\mathcal{U}_0$ fails it, and why $\mathbb{N}$ does not.
- Hedberg's theorem has a proof with function extensionality and a proof without it. Discuss why one would care which proof one uses, in a type theory without the univalence axiom.
- The proof of @thm:ntyp-no-naive-negation uses the exchange of $\mathbf{2}$. Discuss why the same idea fails for a proposition, and why this makes $\mathrm{LEM}_i$ safe.
- *Teach it.* Explain at a blackboard how the levels $-2$, $-1$, $0$ and $1$ of the four groupoids of @fig:ntyp-groupoids arise from the definition. Draw each groupoid and its path types.
- Project: Extend the program in `examples/F11/levels` so that it lists the components of a product with the order of each loop group. Check on random pairs that the components of $G \times H$ are the pairs of components, and that each loop group of $G \times H$ is a product of two loop groups. Then explain the rule of @ex:ntyp-groupoid-product from this list.
