---
title: "UIP and axiom K"
---

Section 11.1 asked whether two proofs of one equation are equal. For the identity type of Martin-Löf the question has two standard forms.

::: definition def:idty-uip (UIP and axiom K)
**Uniqueness of identity proofs** for a type $A$ is the statement
$$ \Pi x\,y{:}A.\,\Pi p\,q{:}\mathrm{Id}_A(x, y).\,\mathrm{Id}_{\mathrm{Id}_A(x, y)}(p, q). $$
**Axiom K** for $A$ is the statement that for each $x : A$ and each family $C : \mathrm{Id}_A(x, x) \to \mathrm{Type}$,
$$ C\,\mathrm{refl}_x \to \Pi p{:}\mathrm{Id}_A(x, x).\,C\,p. $$
:::

::: lean def:idty-uip
:::

Axiom K, due to Streicher, is an induction principle for loops: to prove a property of each loop at $x$, it is enough to prove it for $\mathrm{refl}_x$. It is the rule that @fig:idty-j said J does not give, since the motive of K fixes both end points. UIP says that the identity type of $A$ has at most one element up to a path.

::: theorem thm:idty-k-uip (K and UIP are equivalent)
For each type $A$, axiom K for $A$ holds if and only if UIP for $A$ holds.
:::

::: proof
Let K hold. Fix $x$, and prove $\Pi p{:}\mathrm{Id}_A(x, y).\,\mathrm{Id}(p, q)$ for each $y$ and $q : \mathrm{Id}_A(x, y)$, by based path induction on $q$ with the base point $x$. The base case is $\Pi p{:}\mathrm{Id}_A(x, x).\,\mathrm{Id}(p, \mathrm{refl}_x)$. This is K for the family $C\,p = \mathrm{Id}(p, \mathrm{refl}_x)$, whose case $C\,\mathrm{refl}_x$ has the term $\mathrm{refl}_{\mathrm{refl}_x}$.

Let UIP hold, and let $C$, $c : C\,\mathrm{refl}_x$ and $p : \mathrm{Id}_A(x, x)$ be given. UIP gives a path $u : \mathrm{Id}(\mathrm{refl}_x, p)$, and $\mathrm{transport}^C(u, c)$ is a term of $C\,p$. ∎
:::

::: lean thm:idty-k-uip
:::

The proof of the first half uses path induction on $q$ and keeps the loop $p$ fixed, and K does the work that J cannot do. Hedberg proved that a type whose equality is decidable satisfies UIP, by the rules of the identity type with no axiom added [@hedberg1998]. So `Nat` and `Bool` satisfy UIP without any axiom. The question is about the other types, and in particular about a universe of types.

The kernel shows the obstruction. Try to prove UIP for loops by based path induction, with the motive $\lambda z\,q.\,\mathrm{Id}(q, \mathrm{refl}_x)$. In this motive $q : \mathrm{Id}_A(x, z)$ and $\mathrm{refl}_x : \mathrm{Id}_A(x, x)$ have different types when $z$ is a variable, so the motive is not well typed. The command `idty -laws` ends with the reply of the kernel:

```text
UIP by based path induction refused: in Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x z) q (Id.refl α x)): in Id (Id α x z) q (Id.refl α x): Id α x x ≢ Id α x z
```

A failed proof is not a proof of failure. Hofmann and Streicher gave one by a model [@hofmann1998]. A model of a type theory interprets each type as a mathematical object and each term as an element of it, so that each rule holds. A statement that fails in a model has no proof by the rules. Their **groupoid model** interprets a type as a groupoid, a term as an object of it, and $\mathrm{Id}_A(a, b)$ as the set of arrows from $a$ to $b$.

::: theorem thm:idty-hofmann-streicher (The groupoid model, after Hofmann and Streicher) {lean="none: the groupoid model of type theory is not defined in Lean"}
Intensional Martin-Löf type theory, with Π-types, Σ-types, identity types and a universe, has a model in which each closed type is a groupoid and each closed term $a : A$ is an object of it. The elements of $\mathrm{Id}_A(a, b)$ are the arrows from $a$ to $b$, with $\mathrm{refl}_a$ the identity arrow and J defined by the groupoid structure. In this model the universe can be taken to be the groupoid of the sets and the bijections, so that $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ has two different elements. So UIP and axiom K are not provable from the rules [@hofmann1998].
:::

The interpretation of J is where the groupoid matters. A type that depends on a context $\Gamma$ is a functor from the groupoid of $\Gamma$ to the groupoids, so each arrow of the context moves the fibers. The identity type $\mathrm{Id}_A(x, y)$ is the family of the sets of arrows from $x$ to $y$ over the pairs $(x, y)$. This family is contravariant in $x$, and the inverses of the groupoid turn it into a functor. For an arrow $p : a \to b$, the pair of $1_a$ and $p$ is an arrow from $(a, a, 1_a)$ to $(a, b, p)$ in the groupoid of the triples, and $\mathrm{J}_C(c, a, b, p)$ is the image of $c\,a$ under this arrow. @fig:idty-groupoid-model draws the universe of the model with the type `Bool` and its two loops.

::: figure fig:idty-groupoid-model {fig=f7-idty-groupoid-model width=1.0}
The universe in the groupoid model, near the object $\mathrm{Bool}$. The groupoid has the sets as objects and the bijections as arrows. At $\mathrm{Bool}$ there are two loops, the identity and the swap of the two elements, so $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ has two elements. The swap composed with itself is the identity, as the table of the group shows.
:::

The model also refutes the extensional rule of Martin-Löf, which turns each proof of $\mathrm{Id}_A(a, b)$ into a judgement $a \equiv b$. That rule implies UIP and makes type checking undecidable. Intensional type theory leaves UIP open, and the two possible answers give two theories. One adds UIP or K, as Agda does by default in its pattern matching, unless the option `--without-K` is given. The other takes the paths seriously and lets them carry information, as the last sections of this chapter do.

Lean takes the first road by its rule of proof irrelevance.

::: proposition prop:idty-lean-uip (UIP in Lean)
In Lean, any two proofs `p q : a = b` are equal, by `proof_irrel p q` and even by `rfl`. Axiom K holds by definition: for `C : a = a → Sort v`, `c : C rfl` and `p : a = a`, the term `c` itself has the type `C p`.
:::

::: proof
`Eq` lives in `Prop`, and `proof_irrel : ∀ {a : Prop} (h₁ h₂ : a), h₁ = h₂` is a theorem of Lean that follows from the rule of definitional proof irrelevance: two terms of one proposition are definitionally equal. So `p ≡ q`, and `rfl : p = p` has the type `p = q`. For K, `p ≡ rfl`, so `C p ≡ C rfl`, and `c : C rfl` has the type `C p` by conversion. ∎
:::

::: lean prop:idty-lean-uip
:::

Lean 4.36.0 accepts both terms. It also accepts `@Eq.rec α a (fun x _ => P x) c a h = c` by `rfl` for each `c : P a` and `h : a = a`, a reduction of the kernel that treats each such `h` as `Eq.refl a`. @fig:idty-lean in Section 11.7 shows where this places `Eq`.

::: check chk:idty-uip
1. Write the motive of the based path induction in the proof that K implies UIP.
2. In the groupoid model, how many elements does $\mathrm{Id}(\mathrm{Fin}\,3, \mathrm{Fin}\,3)$ have, with the universe of sets and bijections?
:::
