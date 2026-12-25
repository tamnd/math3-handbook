---
title: Exercises
---

::: exercise exr:idty-j-type {level=1}
Write the type of the constant J of @def:idty-j for $A = \mathbb{N}$ and the motive $C\,x\,y\,p = \mathrm{Id}_{\mathbb{N}}(y, x)$. What must the base case $c$ be a term of?
:::

::: exercise exr:idty-sym {level=1}
Prove symmetry by path induction once more, with the based form of J and the base point $x$. Give the motive and the base case, and check that $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$ holds for this definition too.
:::

::: exercise exr:idty-transport-refl {level=1}
Show that $\mathrm{transport}^P(\mathrm{refl}_a, u) \equiv u$ for each family $P$ and each $u : P\,a$. Which rule of Section 11.2 does the step use?
:::

::: exercise exr:idty-ap-refl {level=1}
Show that $\mathrm{ap}_{\mathrm{id}}(p) = p$ for each path $p : \mathrm{Id}_A(x, y)$, by path induction. Does the equation hold by $\equiv$ when $p$ is a variable?
:::

::: exercise exr:idty-assoc {level=2}
Define $\mathrm{trans}$ by induction on its first path, so that $\mathrm{trans}(\mathrm{refl}_x, q) \equiv q$, and prove associativity for this definition.
:::

::: exercise exr:idty-ap-trans {level=2}
Prove $\mathrm{ap}_f(\mathrm{trans}(p, q)) = \mathrm{trans}(\mathrm{ap}_f(p), \mathrm{ap}_f(q))$ by induction on $p$ in place of $q$, with $\mathrm{trans}$ as in @prop:idty-trans. What goes wrong in the base case, and how do you repair it?
:::

::: exercise exr:idty-k-uip {level=2}
Show that axiom K for $A$ implies that $\mathrm{Id}(p, \mathrm{refl}_x)$ holds for each loop $p : \mathrm{Id}_A(x, x)$. Then derive UIP for $A$ from this fact, without K.
:::

::: exercise exr:idty-contr-prop {level=2}
Show that a contractible type is a proposition: from $\mathrm{isContr}(A)$, build a term of $\mathrm{isProp}(A)$.
:::

::: exercise exr:idty-groupoid-left {level=3}
Let $\mathrm{trans}'$ be the transitivity of @exr:idty-assoc, by induction on the first path. Prove all the laws of @thm:idty-groupoid for $\mathrm{trans}'$. Which law now holds by $\equiv$? Then prove $\mathrm{trans}(p, q) = \mathrm{trans}'(p, q)$ for all $p$ and $q$.
:::

::: exercise exr:idty-loops {level=3}
Prove @thm:idty-k-uip in its form at one point: for $x : A$, axiom K holds at $x$ for all families if and only if each loop at $x$ equals $\mathrm{refl}_x$. Show also that UIP for $A$ follows if this holds at every point.
:::

::: exercise exr:idty-bool-equivs-tt {level=3}
Prove @prop:idty-bool-equivs in type theory, with $\mathrm{Bool} \simeq \mathrm{Bool}$ as in @def:idty-equivalence and with function extensionality. Say where you use that $\mathrm{biinv}(f)$ is a proposition.
:::

::: exercise exr:idty-not-lean-general {level=3 lean=true}
Generalise @thm:idty-not-lean: let `α : Type` have an equivalence `e : α ≃ α` with `e ≠ Equiv.refl α`, and let `ua` satisfy `Equiv.cast (ua e) = e` for every `e`. Prove `False`, on paper and in Lean.
:::

::: lean exr:idty-not-lean-general
:::

::: exercise exr:idty-groupoid-interpretation {level=4}
Read [@hofmann1998]. For a closed type interpreted as a groupoid $G$, write the interpretation of $\mathrm{Id}$, of $\mathrm{refl}$ and of J, and check the computation rule of J. Then show that UIP fails for the universe.
:::

::: exercise exr:idty-hott-paths {level=4}
Let $p : \mathrm{Id}_A(a, b)$ and $c : A$, and let $q$ be a path of $\mathrm{Id}_A(c, a)$, of $\mathrm{Id}_A(a, c)$ and of $\mathrm{Id}_A(a, a)$ in the three cases. Prove the three paths $\mathrm{transport}^{\lambda x.\,\mathrm{Id}(c, x)}(p, q) = \mathrm{trans}(q, p)$, $\mathrm{transport}^{\lambda x.\,\mathrm{Id}(x, c)}(p, q) = \mathrm{trans}(\mathrm{sym}(p), q)$ and $\mathrm{transport}^{\lambda x.\,\mathrm{Id}(x, x)}(p, q) = \mathrm{trans}(\mathrm{sym}(p), \mathrm{trans}(q, p))$. Compare with Section 2.11 of [@hottbook2013].
:::

::: exercise exr:idty-compute-laws {level=2 compute=true}
Run `idty -laws`, and explain why the trace of `trans_refl` starts with `δ trans` and the others with two β-steps. Then check the computation rule of `sym` as a theorem: check the term `λ(α : Type). λ(x : α). Id.refl (Id α x x) (Id.refl α x)` against the type `Π(α : Type). Π(x : α). Id (Id α x x) (sym α x x (Id.refl α x)) (Id.refl α x)` with `idty -check` and `-type`, and read the trace.
:::

::: exercise exr:idty-compute-whnf {level=2 compute=true}
With `idty -whnf`, compute `transport Nat (λ(n : Nat). Id Nat n n) 2 2 (Id.refl Nat 2) (Id.refl Nat 2)`, `trans Nat 1 1 1 (Id.refl Nat 1) (Id.refl Nat 1)` and `ap Nat Bool (λ(n : Nat). Bool.true) 3 3 (Id.refl Nat 3)`. Count the steps of each, and say why the last result still holds a β-redex.
:::

::: exercise exr:idty-lean-transport {level=2 lean=true}
In Lean, define `transport P h u` by `Eq.rec` with the motive `fun x _ => P x`. Prove `transport P rfl u = u` by `rfl`, prove the second law of @prop:idty-transport, and show that `transport P h u = h ▸ u` holds by `rfl`.
:::

::: lean exr:idty-lean-transport
:::

::: exercise exr:idty-lean-bool {level=2 lean=true}
In Lean, use `Equiv.ext` and the theorem `bool_equivs` of Section 11.7 to prove `e.trans e = Equiv.refl Bool` for each `e : Bool ≃ Bool`. What does this say about the two loops of @fig:idty-bool?
:::

::: lean exr:idty-lean-bool
:::
