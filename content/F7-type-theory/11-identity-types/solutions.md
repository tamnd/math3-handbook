---
title: Solutions
---

## Check yourself

::: answer chk:idty-why
1. The equation $n + 0 = n$. The addition recurses on its second argument, so $n + 0$ reduces to $n$ by an ι-step, and the two sides are convertible. The term $0 + n$ is stuck when $n$ is a variable.
2. The motive `fun x _ => P x`, which ignores the proof and gives the type of the fiber at `x`.
:::

::: answer chk:idty-rules
1. $C\,x\,y\,p = \mathrm{Id}_A(y, x)$, with the base case $\lambda x.\,\mathrm{refl}_x$, as in @prop:idty-symm.
2. In `Prop` the two proofs of an equation would be equal by proof irrelevance in Lean, and the elimination into `Type` would need the rule of Chapter 10. In `Type`, two terms of `Id α x y` can differ, as the paths of this chapter need, and `Id.rec.{1}` eliminates into `Type` with no special rule.
:::

::: answer chk:idty-groupoid
1. $\mathrm{trans}(p, \mathrm{refl})$ reduces to $p$ by the computation rule. The term $\mathrm{trans}(\mathrm{refl}, p)$ is stuck, since the eliminator waits for $p$.
2. It is $u$. By path induction on $p$, $\mathrm{transport}^{\lambda x.\,B}(p, u) = u$, since at $\mathrm{refl}$ both sides are $u$.
:::

::: answer chk:idty-uip
1. $\lambda w\,q.\,\Pi p{:}\mathrm{Id}_A(x, w).\,\mathrm{Id}(p, q)$, with the base point $x$.
2. Six, one for each bijection of a set with three elements.
:::

::: answer chk:idty-homotopy
1. The center is $\star$, the one constructor of $\mathrm{Unit}$. For each $x : \mathrm{Unit}$, induction on $x$ reduces the path to $\mathrm{Id}(\star, \star)$, which has $\mathrm{refl}_\star$.
2. To `true`. Its first component is $\mathrm{transport}^{\lambda X.\,X}(\mathrm{refl}_{\mathrm{Bool}}, \cdot)$, which is the identity by the computation rule.
:::

::: answer chk:idty-lean
1. The hypothesis at `Equiv.refl Bool` reads `Equiv.cast rfl = Equiv.refl Bool`, which is true by `rfl`. No contradiction follows, since the two sides agree.
2. Yes. Univalence also gives two elements of $\mathrm{Bool} \simeq \mathrm{Bool}$, and makes $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$ have two elements as well. The conflict with Lean comes from `Bool = Bool` in `Prop`, not from the count.
:::

## Solutions

::: solution exr:idty-j-type
The type is
$$ \Pi C{:}(\Pi x\,y{:}\mathbb{N}.\,\mathrm{Id}_{\mathbb{N}}(x, y) \to \mathrm{Type}).\,(\Pi x{:}\mathbb{N}.\,C\,x\,x\,\mathrm{refl}_x) \to \Pi x\,y{:}\mathbb{N}.\,\Pi p{:}\mathrm{Id}_{\mathbb{N}}(x, y).\,C\,x\,y\,p, $$
with $A$ set to $\mathbb{N}$. For the given motive, $c$ must be a term of $\Pi x{:}\mathbb{N}.\,\mathrm{Id}_{\mathbb{N}}(x, x)$, and $\lambda x.\,\mathrm{refl}_x$ is one. The result has the type $\Pi x\,y\,p.\,\mathrm{Id}_{\mathbb{N}}(y, x)$, symmetry on $\mathbb{N}$.
:::

::: solution exr:idty-sym
Fix $x$. The based form needs a motive $C\,w\,q$ for $w : A$ and $q : \mathrm{Id}_A(x, w)$. Take $C\,w\,q = \mathrm{Id}_A(w, x)$. The base case $C\,x\,\mathrm{refl}_x = \mathrm{Id}_A(x, x)$ has the term $\mathrm{refl}_x$. So $\mathrm{sym}(q)$ is the eliminator applied to $\mathrm{refl}_x$ and $q$, and the computation rule of the based form gives $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$. This is the term `sym` of `examples/F7/idty`, whose body is one `Id.rec.{1}`.
:::

::: solution exr:idty-transport-refl
By @def:idty-transport, $\mathrm{transport}^P(p, u)$ is based path induction on $p$ with the motive $\lambda y\,p.\,P\,y$ and the base case $u$. At $p = \mathrm{refl}_a$ the computation rule of the based form (Section 11.2) gives $u$ at once. In the kernel this is the trace `δ transport, β, β, β, β, β, β, ι Id.rec` of Section 11.2: the δ-step and the six β-steps unfold the definition, and the ι-step is the computation rule.
:::

::: solution exr:idty-ap-refl
Use path induction with the motive $C\,x\,y\,p = \mathrm{Id}(\mathrm{ap}_{\mathrm{id}}(p), p)$. At $\mathrm{refl}_x$ the computation rule gives $\mathrm{ap}_{\mathrm{id}}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$, so the base case is $\mathrm{refl}_{\mathrm{refl}_x}$. For a variable $p$ the term $\mathrm{ap}_{\mathrm{id}}(p)$ is stuck, since J waits for its major premise, so the equation does not hold by $\equiv$. It needs the path.
:::

::: solution exr:idty-assoc
Use induction on $p$ with the motive $C\,x\,y\,p = \Pi z{:}A.\,\mathrm{Id}_A(y, z) \to \mathrm{Id}_A(x, z)$ and the base case $\lambda z\,q.\,q$. So $\mathrm{trans}'(\mathrm{refl}_y, q) \equiv q$. For associativity, use induction on $p$ again, with $q : \mathrm{Id}_A(y, w)$ and $r : \mathrm{Id}_A(w, z)$ bound in the motive, which states $\mathrm{trans}'(\mathrm{trans}'(p, q), r) = \mathrm{trans}'(p, \mathrm{trans}'(q, r))$ for all $w$, $z$, $q$ and $r$. At $p = \mathrm{refl}_y$ both sides reduce to $\mathrm{trans}'(q, r)$, so $\lambda w\,z\,q\,r.\,\mathrm{refl}_{\mathrm{trans}'(q, r)}$ proves it. The proof is the mirror of law 4 in @thm:idty-groupoid.
:::

::: solution exr:idty-ap-trans
In the base case $p = \mathrm{refl}_x$, the goal is $\mathrm{ap}_f(\mathrm{trans}(\mathrm{refl}_x, q)) = \mathrm{trans}(\mathrm{refl}_{f\,x}, \mathrm{ap}_f(q))$. Neither side reduces, since $\mathrm{trans}$ computes only on its second path, so $\mathrm{refl}$ is not a proof. To repair it, let $\lambda_q : \mathrm{trans}(\mathrm{refl}, q) = q$ be the left unit law of @thm:idty-groupoid. Then $\mathrm{ap}$ of the function $\mathrm{ap}_f$ on $\lambda_q$ gives a path from the left side to $\mathrm{ap}_f(q)$, and $\mathrm{sym}(\lambda_{\mathrm{ap}_f(q)})$ goes on to the right side. Their composite proves the base case. Induction on $q$, as in @prop:idty-ap, avoids this work.
:::

::: solution exr:idty-k-uip
Take the family $C\,p = \mathrm{Id}(p, \mathrm{refl}_x)$ on the loops at $x$. Its case $C\,\mathrm{refl}_x$ has $\mathrm{refl}_{\mathrm{refl}_x}$, so K gives $\Pi p.\,\mathrm{Id}(p, \mathrm{refl}_x)$. For UIP, let $p, q : \mathrm{Id}_A(x, y)$. By based induction on $q$ with the base point $x$ and the motive $\lambda w\,q.\,\Pi p{:}\mathrm{Id}_A(x, w).\,\mathrm{Id}(p, q)$, it is enough to prove $\Pi p{:}\mathrm{Id}_A(x, x).\,\mathrm{Id}(p, \mathrm{refl}_x)$, which is the fact proved first. K is used only for that fact.
:::

::: solution exr:idty-contr-prop
Let $(c, h)$ be a term of $\mathrm{isContr}(A)$, so $h\,x : \mathrm{Id}(c, x)$ for each $x$. For $x, y : A$, the path $\mathrm{trans}(\mathrm{sym}(h\,x), h\,y)$ goes from $x$ to $c$ and on to $y$. So $\lambda x\,y.\,\mathrm{trans}(\mathrm{sym}(h\,x), h\,y)$ is a term of $\mathrm{isProp}(A)$.
:::

::: solution exr:idty-groupoid-left
With $\mathrm{trans}'(\mathrm{refl}, q) \equiv q$, the left unit law holds by $\equiv$, and $\mathrm{refl}_q$ proves it. The right unit law $\mathrm{trans}'(p, \mathrm{refl}) = p$ needs induction on $p$: at $\mathrm{refl}$ both sides are $\mathrm{refl}$. The inverse laws and $\mathrm{sym}(\mathrm{sym}(p)) = p$ go by induction on $p$, as in @thm:idty-groupoid, since $\mathrm{sym}$ and $\mathrm{trans}'$ both compute at $\mathrm{refl}$. Associativity is @exr:idty-assoc. For $\mathrm{trans}(p, q) = \mathrm{trans}'(p, q)$, use induction on $q$ and then on $p$: the left side becomes $p$, and the right side becomes $\mathrm{trans}'(p, \mathrm{refl})$, which is $\mathrm{refl}$ once $p$ is $\mathrm{refl}$. So both sides are $\mathrm{refl}$ in the last base case.
:::

::: solution exr:idty-loops
Let K hold at $x$ for all families. For the family $C\,p = \mathrm{Id}(p, \mathrm{refl}_x)$ it gives a path from each loop to $\mathrm{refl}_x$, as in @exr:idty-k-uip. Conversely, let $u_p : \mathrm{Id}(\mathrm{refl}_x, p)$ for each loop $p$, the symmetric form of the hypothesis. For $C$ and $c : C\,\mathrm{refl}_x$, the term $\mathrm{transport}^C(u_p, c)$ has the type $C\,p$, so K holds at $x$. If the hypothesis holds at every point, the second half of @exr:idty-k-uip gives UIP for $A$, since its base point $x$ is arbitrary.
:::

::: solution exr:idty-bool-equivs-tt
An equivalence is a pair $(f, b)$ with $b : \mathrm{biinv}(f)$. First, $f\,\mathrm{true}$ and $f\,\mathrm{false}$ are different. A path $\mathrm{Id}(f\,\mathrm{true}, f\,\mathrm{false})$ gives, by $\mathrm{ap}_g$ for the left inverse $g$ and the paths of $b$, a path $\mathrm{Id}(\mathrm{true}, \mathrm{false})$. Transport in the family that sends `true` to $\mathrm{Unit}$ and `false` to $\mathrm{Empty}$ turns that path into a term of $\mathrm{Empty}$. Next, by cases on $f\,\mathrm{true}$ and $f\,\mathrm{false}$, two cases remain, and in each one $f$ agrees with $\mathrm{id}$ or with $\mathrm{not}$ at both points. By induction on $\mathrm{Bool}$ it agrees at every point, and function extensionality gives a path $\mathrm{Id}(f, \mathrm{id})$ or $\mathrm{Id}(f, \mathrm{not})$. To get a path between the pairs, transport $b$ along this path and compare it with the second component of the identity equivalence or of the negation. Here the fact that $\mathrm{biinv}(\mathrm{id})$ and $\mathrm{biinv}(\mathrm{not})$ are propositions gives the path. Last, the two equivalences differ, since a path between them gives by $\mathrm{ap}$ a path $\mathrm{Id}(\mathrm{true}, \mathrm{false})$, which is refuted as above.
:::

::: solution exr:idty-not-lean-general
By proof irrelevance `ua e` and `rfl` are the same proof of `α = α`, so the hypothesis at `e` says `Equiv.cast rfl = e`, that is `Equiv.refl α = e`, against `e ≠ Equiv.refl α`. Lean 4.36.0 with Mathlib checks:

```lean
theorem not_univalence {α : Type} (e : α ≃ α) (he : e ≠ Equiv.refl α)
    (ua : (α ≃ α) → α = α) (h : ∀ e, Equiv.cast (ua e) = e) : False :=
  he (proof_irrel (ua e) rfl ▸ h e : Equiv.cast rfl = e).symm
```

@thm:idty-not-lean is the case `α = Bool` and `e = notEquiv`, with `refl_ne_not` for `he`.
:::

::: solution exr:idty-groupoid-interpretation
A closed type is a groupoid $G$, a closed term is an object, and $\mathrm{Id}_G(a, b)$ is the discrete groupoid of the arrows from $a$ to $b$, with $\mathrm{refl}_a = 1_a$. A motive $C$ over $x, y : G$ and $p : \mathrm{Id}(x, y)$ is a functor on the groupoid of the triples $(x, y, p)$, and $c$ gives an object $c\,x$ of $C(x, x, 1_x)$ for each $x$. For an arrow $p : a \to b$, the pair $(1_a, p)$ is an arrow from $(a, a, 1_a)$ to $(a, b, p)$, and $\mathrm{J}_C(c, a, b, p)$ is the image of $c\,a$ under $C(1_a, p)$. At $p = 1_a$ this arrow is the identity, and the functor sends it to the identity, so $\mathrm{J}_C(c, a, a, 1_a) = c\,a$: the computation rule holds. For the universe of sets and bijections, the two bijections of a set with two elements are two arrows from $\mathrm{Bool}$ to itself. They are two elements of $\mathrm{Id}(\mathrm{Bool}, \mathrm{Bool})$, and the discrete groupoid has no arrow between them, so UIP fails.
:::

::: solution exr:idty-hott-paths
Each path is proved by induction on $p$, and at $p = \mathrm{refl}_a$ the left side reduces to $q$ by @prop:idty-transport. For the first, the right side $\mathrm{trans}(q, \mathrm{refl}_a)$ reduces to $q$, and $\mathrm{refl}_q$ proves it. For the second, the right side $\mathrm{trans}(\mathrm{sym}(\mathrm{refl}_a), q)$ reduces to $\mathrm{trans}(\mathrm{refl}_a, q)$, since $\mathrm{sym}(\mathrm{refl}_a) \equiv \mathrm{refl}_a$, and this term is stuck, and the left unit law of @thm:idty-groupoid gives the path. For the third, the right side reduces to $\mathrm{trans}(\mathrm{refl}_a, q)$, and the left unit law again finishes. The HoTT book proves the same three paths in Lemma 2.11.2, with the composition written in the order of diagrams.
:::

::: solution exr:idty-compute-laws
The proof of `trans_refl` is `Id.refl` of the path, not an induction, so its check compares $\mathrm{trans}(p, \mathrm{refl})$ with $p$ at once, and the first step unfolds `trans`. The other proofs are `Id.rec.{1}` with a motive, and the base case must match the motive applied to the base point and to `Id.refl α x`, which takes two β-steps. The check of the computation rule of `sym` prints

```text
Π(α : Type). Π(x : α). Id (Id α x x) (Id.refl α x) (Id.refl α x) ≡ Π(α : Type). Π(x : α). Id (Id α x x) (sym α x x (Id.refl α x)) (Id.refl α x) by δ sym, β, β, β, β, ι Id.rec
```

followed by the line `⊢` with the term and its type. The kernel unfolds `sym`, gives it its four arguments, and one ι-step of `Id.rec` reduces it to `Id.refl α x`.
:::

::: solution exr:idty-compute-whnf
The three commands print

```text
Id.refl Nat 2
δ transport, β, β, β, β, β, β, ι Id.rec
Id.refl Nat 1
δ trans, β, β, β, β, β, β, ι Id.rec
Id.refl Bool ((λ(n : Nat). Bool.true) 3)
δ ap, β, β, β, β, β, β, ι Id.rec
```

Each takes one δ-step, six β-steps for the six arguments, and one ι-step, eight steps in all. The last result is in weak head normal form, since its head is the constructor `Id.refl`. The reduction stops at the head and does not reduce the argument `(λ(n : Nat). Bool.true) 3`, which is $\mathrm{Bool.true}$ by one more β-step.
:::

::: solution exr:idty-lean-transport
Lean 4.36.0 with Mathlib checks:

```lean
universe u v

def transport {α : Sort u} (P : α → Sort v) {a b : α} (h : a = b) (u : P a) : P b :=
  Eq.rec (motive := fun x _ => P x) u h

example {α : Sort u} (P : α → Sort v) (a : α) (u : P a) : transport P rfl u = u := rfl

theorem transport_trans {α : Sort u} (P : α → Sort v) {a b c : α} (h : a = b) (k : b = c)
    (u : P a) : transport P (h.trans k) u = transport P k (transport P h u) := by
  cases h; cases k; rfl

example {α : Sort u} (P : α → Sort v) {a b : α} (h : a = b) (u : P a) :
    transport P h u = h ▸ u := rfl
```

The first `rfl` is the ι-rule of `Eq.rec`. For the second law, `cases` does path induction on `h` and then on `k`, and after both steps the two sides are `u`.
:::

::: solution exr:idty-lean-bool
Lean 4.36.0 with Mathlib checks, with `notEquiv` and `bool_equivs` as in Section 11.7:

```lean
theorem trans_self (e : Bool ≃ Bool) : e.trans e = Equiv.refl Bool := by
  rcases bool_equivs e with rfl | rfl <;> exact Equiv.ext fun b => by cases b <;> rfl
```

So each of the two equivalences is its own inverse, and the group of the equivalences of `Bool` is the group with two elements. In homotopy type theory, by univalence, the same holds for the loops: $\mathrm{trans}(\mathrm{ua}(\mathrm{not}), \mathrm{ua}(\mathrm{not})) = \mathrm{refl}$, so the loop $\mathrm{ua}(\mathrm{not})$ of @fig:idty-bool goes round twice to the trivial loop.
:::
