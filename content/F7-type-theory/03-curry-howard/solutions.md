---
title: Solutions
---

## Check yourself

::: answer chk:cuho-correspondence
1. $\lambda x_1{:}p.\lambda x_2{:}q.x_1$, of the type $p \to q \to p$.
2. There is no derivation. In $f(f x)$ the rule ${\to}\mathrm{E}$ gives $f x$ the type $q$, but the outer $f$ needs an argument of the type $p$. The program says `(→E) f needs p, but f x has type q`.
3. Three terms, $\lambda x{:}p.\lambda y{:}p.\lambda z{:}p.x$ and the same with $y$ or $z$ as the body. A closed term with no redex of this type is three $\lambda$s around a variable of the type $p$, since no variable of the type $p$ can be applied. There are also three derivations: three rules ${\to}\mathrm{I}$ above one assumption $p$, which one of the three rules discharges.
:::

::: answer chk:cuho-connectives
1. $\lambda x_1{:}p \wedge q.\operatorname{fst} x_1$.
2. $\lambda h{:}p \vee q \to r.\langle \lambda x{:}p.h(\operatorname{inl}_q x), \lambda y{:}q.h(\operatorname{inr}_p y) \rangle$.
3. `Or.inl` for the left ${\vee}\mathrm{I}$, and `False.elim` for ${\bot}\mathrm{E}$. The term `h.1` is the left ${\wedge}\mathrm{E}$.
:::

::: answer chk:cuho-normalization
1. It is a detour of the kind $\bot$: the elimination $\operatorname{snd}$ has an abort as its major part. Its reduct is $\operatorname{abort}_q f$.
2. Three steps. The step of the kind $\to$ gives $\lambda a{:}p.\lambda b{:}q.\langle \operatorname{snd} \langle a, b \rangle, \operatorname{fst} \langle a, b \rangle \rangle$, and two steps of the kind $\wedge$ give the normal form $\lambda a{:}p.\lambda b{:}q.\langle b, a \rangle$.
3. Both terms are normal. In each, the only elimination is the case, and its major part is the variable $x$, not an introduction, an abort or a case.
:::

::: answer chk:cuho-inhabitation
1. The goal $(p \to q \to r) \to q \to p \to r$ gives three $\lambda$s, with $x_1 : p \to q \to r$, $x_2 : q$ and $x_3 : p$. For the goal $r$, only $x_1$ has a path that ends at $r$, and the path asks for arguments of $p$ and $q$, which are $x_3$ and $x_2$. The term is $\lambda x_1{:}p \to q \to r.\lambda x_2{:}q.\lambda x_3{:}p.x_1 x_3 x_2$.
2. There are four paths. The empty path ends at $p \wedge (q \to r)$, the path $\operatorname{fst}$ ends at $p$, the path $\operatorname{snd}$ ends at $q \to r$, and the path $\operatorname{snd}$ followed by an application ends at $r$. Only the last asks for an argument, of the type $q$.
3. The goal is the variable $q$. The paths of $(p \to q) \to p$ end at $(p \to q) \to p$ and at $p$, and the path of $p$ ends at $p$. No path ends at $q$ or at $\bot$, so step 5 of @alg:cuho-inhabit finds nothing.
:::

::: answer chk:cuho-kripke
1. No world forces $\neg p$, since $w_1$ forces $p$ and is above both worlds. So both worlds force $\neg\neg p$, and both force $p \to \neg\neg p$.
2. Take $w_0 \leq w_1$ with $V(w_0) = \{p\}$ and $V(w_1) = \{p, q\}$. No world forces $\neg q$, since $w_1$ forces $q$, so both worlds force $\neg q \to \neg p$. But $w_0$ forces $p$ and not $q$, so $w_0 \nVdash p \to q$. So $w_0$ does not force the formula.
3. In a model with one world, forcing is truth under the valuation of the world, and a classical tautology is true under every valuation.
:::

::: answer chk:cuho-classical
1. $\neg(\neg(\neg\neg p \to \neg\neg q) \wedge \neg\neg\neg r)$.
2. $\lambda k{:}\neg\neg\bot.k(\lambda x{:}\bot.x)$ and $\lambda k{:}\neg\neg\neg p.\lambda c{:}p.k(\lambda j{:}\neg p.j c)$.
3. No. `#print axioms t` prints that `t` does not depend on any axioms. The term is the term of @sec:cuho-bhk with the names of Lean.
:::

## Exercises

::: solution exr:cuho-term-of-derivation
1. $\lambda x_1{:}p \to q.\lambda x_2{:}p \wedge r.\langle x_1(\operatorname{fst} x_2), \operatorname{snd} x_2 \rangle$, of the type $(p \to q) \to p \wedge r \to q \wedge r$.
2. $\lambda x_1{:}p \vee q.\operatorname{case} x_1 \operatorname{of} \operatorname{inl} x_2 \Rightarrow \operatorname{inr}_q x_2 \mid \operatorname{inr} x_3 \Rightarrow \operatorname{inl}_p x_3$, of the type $p \vee q \to q \vee p$.
3. $\lambda x_1{:}\neg(p \vee \neg p).x_1(\operatorname{inr}_p(\lambda x_2{:}p.x_1(\operatorname{inl}_{\neg p} x_2)))$, of the type $\neg\neg(p \vee \neg p)$.
:::

::: solution exr:cuho-derivation-of-term
`cuho -derive` prints the derivations with the conclusion of each rule after its name, and the premises one step further in:

```text
→I 1  (p → q → r) → q → p → r
  →I 2  q → p → r
    →I 3  p → r
      →E  r
        →E  q → r
          [1]  p → q → r
          [3]  p
        [2]  q
```

```text
→I 1  (p → q) → p → q
  →I 2  p → q
    →E  q
      →E  p → q
        →I 3  (p → q) → p → q
          →I 4  p → q
            →E  q
              [3]  p → q
              [4]  p
        [1]  p → q
      →E  p
        →I 5  p → p
          [5]  p
        [2]  p
```

The second derivation has two detours, one for each redex. The rule ${\to}\mathrm{I}^{3}$ is the major premise of the upper ${\to}\mathrm{E}$ with the conclusion $p \to q$, and ${\to}\mathrm{I}^{5}$ is the major premise of the ${\to}\mathrm{E}$ with the conclusion $p$. `cuho -normalize` removes the first, which makes the new detour $(\lambda b{:}p.f b)((\lambda c{:}p.c) a)$, and it needs three steps of the kind $\to$ in all. The normal form is $\lambda f{:}p \to q.\lambda a{:}p.f a$.
:::

::: solution exr:cuho-three-p
1. $\lambda x{:}p.\lambda y{:}p.x$ and $\lambda x{:}p.\lambda y{:}p.y$. As in @chk:cuho-correspondence, a closed normal term of this type is two $\lambda$s around a variable. So there are two normal derivations: the assumption $p$ is discharged by the lower rule ${\to}\mathrm{I}$ or by the upper one.
2. The terms $\lambda f{:}p \to p.\lambda x{:}p.f^n x$, with $n$ applications of $f$, and $\lambda f{:}p \to p.f$ are closed and normal, and they are all different. By @lem:stlc-closed-normal, with the base type $p$ in place of $o$, these are all the closed normal terms of the type. So $(p \to p) \to p \to p$ has infinitely many normal proofs, one for each Church numeral.
:::

::: solution exr:cuho-de-morgan
1. The three terms are
$$ \lambda k{:}\neg(p \vee q).\langle \lambda x{:}p.k(\operatorname{inl}_q x), \lambda y{:}q.k(\operatorname{inr}_p y) \rangle, $$
$$ \lambda h{:}\neg p \wedge \neg q.\lambda d{:}p \vee q.\operatorname{case} d \operatorname{of} \operatorname{inl} x \Rightarrow \operatorname{fst} h\,x \mid \operatorname{inr} y \Rightarrow \operatorname{snd} h\,y, $$
$$ \lambda d{:}\neg p \vee \neg q.\lambda c{:}p \wedge q.\operatorname{case} d \operatorname{of} \operatorname{inl} x \Rightarrow x(\operatorname{fst} c) \mid \operatorname{inr} y \Rightarrow y(\operatorname{snd} c). $$
2. Take a root $w_0$ with $V(w_0) = \emptyset$ and two worlds $w_1$ and $w_2$ above it, with $V(w_1) = \{p\}$ and $V(w_2) = \{q\}$. No world forces $p \wedge q$, so every world forces $\neg(p \wedge q)$. The world $w_0$ does not force $\neg p$, because of $w_1$, and does not force $\neg q$, because of $w_2$. So $w_0 \nVdash \neg p \vee \neg q$, and $w_0$ does not force the implication. `cuho -kripke` prints this model.
:::

::: solution exr:cuho-remove-detour
1. $M$ has the type $q \vee (p \to p)$. `cuho -derive` prints the derivation:

```text
→E  q ∨ (p → p)
  →I 1  ((p → p) ∨ q → q ∨ (p → p)) → q ∨ (p → p)
    →E  q ∨ (p → p)
      [1]  (p → p) ∨ q → q ∨ (p → p)
      ∨I1  (p → p) ∨ q
        →I 2  p → p
          [2]  p
  →I 3  (p → p) ∨ q → q ∨ (p → p)
    ∨E 4,5  q ∨ (p → p)
      [3]  (p → p) ∨ q
      ∨I2  q ∨ (p → p)
        [4]  p → p
      ∨I1  q ∨ (p → p)
        [5]  q
```

2. The trace has three steps:

```text
0  → detour   (λf:(p → p) ∨ q → q ∨ (p → p).f (inl[q] (λy:p.y))) (λs:(p → p) ∨ q.case s of inl u ⇒ inr[q] u | inr v ⇒ inl[p → p] v)
1  → detour   (λs:(p → p) ∨ q.case s of inl u ⇒ inr[q] u | inr v ⇒ inl[p → p] v) (inl[q] (λy:p.y))
2  ∨ detour   case inl[q] (λy:p.y) of inl u ⇒ inr[q] u | inr v ⇒ inl[p → p] v
3  normal     inr[q] (λy:p.y)
```

The first step puts the derivation of the function, the lower ${\to}\mathrm{I}^{3}$, in place of the assumption $[1]$. The second step puts the derivation ${\vee}\mathrm{I1}$ of $(p \to p) \vee q$ in place of the assumption $[3]$, and the rule ${\vee}\mathrm{E}$ now has an introduction as its major premise. The third step takes the left branch, with the derivation of $p \to p$ in place of $[4]$. The normal derivation is the assumption $[2]$ $p$, below it ${\to}\mathrm{I}^{2}$ with the conclusion $p \to p$, and below that ${\vee}\mathrm{I2}$ with the conclusion $q \vee (p \to p)$.

3. The normal form $\operatorname{inr}_q(\lambda y{:}p.y)$ proves the right side, $p \to p$.
:::

::: solution exr:cuho-search-by-hand
The trees of `cuho -inhabit` are:

```text
⊢ ((p → q) → r) → q → r   λx1
  (p → q) → r ⊢ q → r   λx2
    (p → q) → r, q ⊢ r   try x1: x1 (λx3:p.x2)
      (p → q) → r, q ⊢ p → q   λx3
        (p → q) → r, p, q ⊢ q   try x2: x2
term: λx1:(p → q) → r.λx2:q.x1 (λx3:p.x2)
```

```text
⊢ ¬¬(¬¬p → p)   λx1
  ¬(¬¬p → p) ⊢ ⊥   try x1: x1 (λx2:¬¬p.abort[p] (x2 (λx3:p.x1 (λx4:¬¬p.x3))))
    ¬(¬¬p → p) ⊢ ¬¬p → p   λx2
      ¬(¬¬p → p), ¬¬p ⊢ p   try x2: abort[p] (x2 (λx3:p.x1 (λx4:¬¬p.x3)))
        ¬(¬¬p → p), ¬¬p ⊢ ¬p   λx3
          p, ¬(¬¬p → p), ¬¬p ⊢ ⊥   try x2, then x1: x1 (λx4:¬¬p.x3)
            p, ¬(¬¬p → p), ¬¬p ⊢ ¬p   λx4: fail
              p, ¬(¬¬p → p), ¬¬p ⊢ ⊥   repeats a goal above: fail
            p, ¬(¬¬p → p), ¬¬p ⊢ ¬¬p → p   λx4
              p, ¬(¬¬p → p), ¬¬p ⊢ p   try x4, then x3: x3
                p, ¬(¬¬p → p), ¬¬p ⊢ ¬p   λx5: fail
                  p, ¬(¬¬p → p), ¬¬p ⊢ ⊥   repeats a goal above: fail
term: λx1:¬(¬¬p → p).x1 (λx2:¬¬p.abort[p] (x2 (λx3:p.x1 (λx4:¬¬p.x3))))
```

In the second tree, the goal $p, \neg(\neg\neg p \to p), \neg\neg p \vdash \bot$ is met by $x_1$. The search first tries $x_2 : \neg\neg p$, which asks for $\neg p$. That goal gives a $\lambda$ for $p$, and since $p$ is already in the set, the new goal is the same as the goal above it, so it fails at step 2. The same happens further down, where the search tries $x_4 : \neg\neg p$ for the goal $p$, and it asks for $\neg p$. These are the only failures. The term reads as follows. Let $x_1$ refute $\neg\neg p \to p$. A proof $x_3$ of $p$ gives the proof $\lambda x_4.x_3$ of $\neg\neg p \to p$, which contradicts $x_1$; so $\neg p$ holds. Then from $x_2 : \neg\neg p$ we get $\bot$, and $p$ by abort. This proves $\neg\neg p \to p$, which contradicts $x_1$ again.
:::

::: solution exr:cuho-kripke-refute
In the first three, take the root $w_0$ with $V(w_0) = \emptyset$ and two worlds above it, $w_1$ with $V(w_1) = \{p\}$ and $w_2$ with $V(w_2) = \{q\}$. In each case $w_0$ does not force the formula.

1. $w_0 \nVdash p \to q$, because $w_1$ forces $p$ and not $q$, and $w_0 \nVdash q \to p$, because of $w_2$.
2. No world forces $p \wedge q$, so every world forces $(p \wedge q) \to r$. As in part 1, $w_0 \nVdash p \to r$ because of $w_1$, and $w_0 \nVdash q \to r$ because of $w_2$.
3. Each world has $w_1$ or $w_2$ above it, so no world forces $\neg(p \vee q)$, and $w_0 \Vdash \neg\neg(p \vee q)$. But $w_2 \Vdash \neg p$, so $w_0 \nVdash \neg\neg p$, and $w_1 \Vdash \neg q$, so $w_0 \nVdash \neg\neg q$.
4. Take $w_0$ with two worlds above it, $w_1$ with $V(w_1) = \{p\}$ and $w_2$ with $V(w_2) = \emptyset$. The world $w_2$ forces $\neg p$, so $w_0$ and $w_2$ do not force $\neg\neg p$, and the only world that forces $\neg\neg p$ is $w_1$, which forces $p$. So $w_0 \Vdash \neg\neg p \to p$. But $w_0 \nVdash p$, and $w_0 \nVdash \neg p$ because of $w_1$.

`cuho -kripke` prints these models.
:::

::: solution exr:cuho-disjunction-use
1. If $\vdash_{\mathrm{i}} (p \to q) \vee (q \to p)$, then $\vdash_{\mathrm{i}} p \to q$ or $\vdash_{\mathrm{i}} q \to p$ by @prop:cuho-disjunction. An intuitionistic derivation is a classical derivation, so one of the two would be a tautology. But $p \to q$ is false when $p$ is true and $q$ is false, and $q \to p$ is false in the other case. In the same way, $\neg p$ is false when $p$ is true and $\neg\neg p$ is false when $p$ is false, so $\nvdash_{\mathrm{i}} \neg p \vee \neg\neg p$.
2. No. The formula is not a disjunction, so the disjunction property says nothing about it. Peirce's law and $\neg\neg p \to p$ need the search of @sec:cuho-inhabitation or a Kripke model, such as the model with two worlds of @sec:cuho-kripke.
:::

::: solution exr:cuho-twenty
1. The model for $(\neg q \to \neg p) \to p \to q$ is the model of @chk:cuho-kripke, part 2. The model for $((p \to q) \to q) \to (q \to p) \to p$ has $w_0 \leq w_1$, with $V(w_0) = \emptyset$ and $V(w_1) = \{p\}$. No world forces $q$, so both worlds force $q \to p$. No world forces $p \to q$, since $w_1$ forces $p$ and not $q$, so both worlds force $(p \to q) \to q$. But $w_0 \nVdash p$.
2. In $\lambda x_1{:}\neg\neg\neg p.\lambda x_2{:}p.x_1(\lambda x_3{:}\neg p.x_3 x_2)$, the application $x_3 x_2$ has the type $\bot$, so $\lambda x_3{:}\neg p.x_3 x_2 : \neg\neg p$, and $x_1$ of it has the type $\bot$. The two $\lambda$s give $\neg\neg\neg p \to \neg p$. In the term
$$ \lambda x_1{:}\neg\neg p \to \neg\neg q.\lambda x_2{:}\neg(p \to q).x_2(\lambda x_3{:}p.\operatorname{abort}_q(x_1(\lambda x_4{:}\neg p.x_4 x_3)(\lambda x_4{:}q.x_2(\lambda x_5{:}p.x_4)))), $$
the term $\lambda x_4{:}\neg p.x_4 x_3$ has the type $\neg\neg p$, so $x_1$ of it has the type $\neg\neg q$. The term $\lambda x_5{:}p.x_4$ has the type $p \to q$, so $\lambda x_4{:}q.x_2(\lambda x_5{:}p.x_4)$ has the type $\neg q$. The application of the two is of the type $\bot$, the abort gives $q$, and $\lambda x_3$ gives $p \to q$, to which $x_2$ is applied.
3. `cuho -inhabit` finds
$$ \lambda x_1{:}\neg((\neg p \to p) \to p).x_1(\lambda x_2{:}\neg p \to p.x_2(\lambda x_3{:}p.x_1(\lambda x_4{:}\neg p \to p.x_3))). $$
Under the assumption $x_1$ that $(\neg p \to p) \to p$ is refuted, a proof $x_3$ of $p$ gives the proof $\lambda x_4.x_3$ of the formula and so a contradiction; so $\neg p$ holds, and $x_2$ turns it into $p$.
:::

::: solution exr:cuho-lean-terms
```lean
theorem syl' (p q r : Prop) : (p → q) ∧ (q → r) → p → r := fun h a => h.2 (h.1 a)
theorem orSwap (p q : Prop) : p ∨ q → q ∨ p := fun h => h.elim Or.inr Or.inl
theorem deMorgan1 (p q : Prop) : ¬(p ∨ q) → ¬p ∧ ¬q :=
  fun k => ⟨fun a => k (Or.inl a), fun b => k (Or.inr b)⟩
theorem deMorgan2 (p q : Prop) : ¬p ∨ ¬q → ¬(p ∧ q) :=
  fun d c => d.elim (fun n => n c.1) (fun n => n c.2)
theorem efq (p q : Prop) : p → ¬p → q := fun a n => absurd a n
theorem dne (p : Prop) : ¬¬p → p := fun h => Classical.byContradiction h
#print axioms syl'
#print axioms orSwap
#print axioms deMorgan1
#print axioms deMorgan2
#print axioms efq
#print axioms dne
```

`#print axioms` prints that the first five do not depend on any axioms. For `dne` it prints `[propext, Classical.choice, Quot.sound]`. The proof of `Classical.byContradiction` uses the excluded middle, which Lean proves from `Classical.choice`, as @sec:cuho-classical says. Some axiom is needed: the type $\neg\neg p \to p$ has no closed term in the λ-calculus of this chapter, as the search and the model with two worlds show.
:::

::: solution exr:cuho-negative-compute
1. $(p \wedge \neg q)^{\mathrm{N}} = \neg\neg p \wedge \neg\neg\neg q$, $(\neg\neg p \to p)^{\mathrm{N}} = \neg\neg\neg\neg p \to \neg\neg p$ and $(p \vee \neg p)^{\mathrm{N}} = \neg(\neg\neg\neg p \wedge \neg\neg\neg\neg p)$.
2. $\lambda x_1{:}\neg\neg\neg\neg p.\lambda x_2{:}\neg p.x_1(\lambda x_3{:}\neg\neg p.x_3 x_2)$. Here $x_3 x_2 : \bot$, so the argument of $x_1$ has the type $\neg\neg\neg p$.
3. After the two $\lambda$s the goal is $\bot$, with $x_1 : \neg\neg\neg\neg p$ and $x_2 : \neg p$. The search tries the latest variable first, and $x_2$ has a path to $\bot$ that asks for $p$. For the goal $p$, the paths of $x_2$ and $x_1$ end at $\bot$, so the search tries aborts, $x_2$ first. The path of $x_2$ asks for $p$ again, a goal that repeats, and fails. The path of $x_1$ asks for $\neg\neg\neg p$, and the search succeeds there: it makes $\lambda x_3$, applies $x_3$, which asks for $\neg p$, and makes $\lambda x_4$. At the goal $\bot$ with $x_4 : p$ it tries $x_3 : \neg\neg p$ first, which fails on a repeated goal, and then $x_2$ with the argument $x_4$. The term is $\lambda x_1{:}\neg\neg\neg\neg p.\lambda x_2{:}\neg p.x_2(\operatorname{abort}_p(x_1(\lambda x_3{:}\neg\neg p.x_3(\lambda x_4{:}p.x_2 x_4))))$. The search returns the first term it finds, so it never tries $x_1$ for the goal $\bot$.
:::

::: solution exr:cuho-stable-facts
1. $\lambda k{:}\neg\neg(C \wedge D).\lambda n{:}\neg C.k(\lambda x{:}C \wedge D.n(\operatorname{fst} x))$.
2. $\lambda k{:}\neg\neg(C \to D).\lambda c{:}C.\lambda n{:}\neg D.k(\lambda f{:}C \to D.n(f c))$.
3. $\lambda h{:}\neg\neg C \wedge \neg\neg D.\lambda n{:}\neg(C \wedge D).\operatorname{fst} h(\lambda c{:}C.\operatorname{snd} h(\lambda d{:}D.n \langle c, d \rangle))$.

In each term, the innermost application has the type $\bot$. For $C = p$ and $D = q$, `TypeOf` checks the three terms.
:::

::: solution exr:cuho-glue
1. By induction on $A$. The cases of variables, $\bot$, $\wedge$ and $\vee$ look only at the world $v$, or follow from the induction hypothesis. For $A \to B$, the worlds $u \geq v$ of $K$ are all in $K_w$, since $u \geq v \geq w$, and they are the worlds $u \geq v$ of $K_w$. So the clause for $\to$ asks the same question in both models, and the induction hypothesis gives the same answers for $A$ and $B$.
2. By @thm:cuho-kripke-complete there is a finite model with a world $w_1 \nVdash A$, and by part 1 the model $K_{w_1}$ is finite, has the root $w_1$, and $w_1 \nVdash A$ in it. This is $K_1$, and $K_2$ comes in the same way. Let $K$ have the worlds of $K_1$, of $K_2$ and $r$, with the orders of $K_1$ and $K_2$, and with $r \leq u$ for each world $u$. This is a partial order, and $V$ is monotone, since $V(r)$ is empty. The worlds above $r_1$ in $K$ are those of $K_1$, so by part 1, $r_1 \nVdash A$ in $K$. If $r \Vdash A$, then $r_1 \Vdash A$ by @lem:cuho-persistence, which is false. So $r \nVdash A$, in the same way $r \nVdash B$, and so $r \nVdash A \vee B$.
3. By @prop:cuho-kripke-sound, every world of every model forces a derivable formula. So $\nvdash_{\mathrm{i}} A \vee B$. This proves @prop:cuho-disjunction in the form: if $\vdash_{\mathrm{i}} A \vee B$, then $\vdash_{\mathrm{i}} A$ or $\vdash_{\mathrm{i}} B$.
:::

::: solution exr:cuho-unravel
1. A sequence in $T$ is a chain $w_0 < \dots < w_k$ of distinct worlds, so $k < |W|$, and $T$ is finite. The relation "is an initial part of" is a partial order. The sequences below a sequence are its initial parts, which form a chain, and $(w)$ is an initial part of each sequence, so the order is a tree with the root $(w)$. If $s$ is an initial part of $s'$, the last world of $s$ is $\leq$ the last world of $s'$, so the map $V$ of $T$ is monotone.
2. By induction on $A$. Let $s$ have the last world $u$. The cases other than $\to$ are direct. Let $u \Vdash A \to B$ in $K$, and let $s' \geq s$ force $A$ in $T$. The last world $u'$ of $s'$ is $\geq u$ and forces $A$ by the induction hypothesis, so it forces $B$, and $s' \Vdash B$. Conversely, let $s \Vdash A \to B$ in $T$, and let $v \geq u$ force $A$ in $K$. If $v = u$, take $s' = s$; otherwise $u < v$, and $s'$ is $s$ followed by $v$. In both cases $s' \geq s$ and $s'$ forces $A$ by the induction hypothesis, so $s' \Vdash B$ and $v \Vdash B$.
3. If $w \nVdash A$ in $K$, then $(w) \nVdash A$ in $T$ by part 2, and $T$ is a finite tree.
:::

::: solution exr:cuho-glivenko
1. By induction on $A$. The only world $v \geq w$ is $w$, so $w \Vdash B \to C$ holds if and only if $w \Vdash B$ implies $w \Vdash C$, which is the truth table of $\to$. The other cases are the truth tables of $\wedge$ and $\vee$, and $\bot$ is false.
2. Start at $w$, and as long as some world is strictly above the current world, go to such a world. The worlds on the way are distinct, so the walk stops after fewer than $|W|$ steps, at a maximal world above $w$.
3. Suppose $\nvdash_{\mathrm{i}} \neg\neg A$. By @thm:cuho-kripke-complete some finite model has a world $w \nVdash \neg\neg A$, so some $v \geq w$ forces $\neg A$. Let $u$ be a maximal world above $v$. Then $u \Vdash \neg A$ by persistence, so $u \nVdash A$, and by part 1 the formula $A$ is false under the valuation $V(u)$. So $A$ is not a tautology.
4. For $A = \neg\neg p \to p$, Glivenko gives $\neg\neg(\neg\neg p \to p)$, and the translation is $\neg\neg\neg\neg p \to \neg\neg p$. For $A = p \vee \neg p$, Glivenko gives $\neg\neg(p \vee \neg p)$, and the translation is $\neg(\neg\neg\neg p \wedge \neg\neg\neg\neg p)$. Glivenko puts one double negation in front of the whole formula, and the translation puts double negations at the variables and the disjunctions. For first-order logic only the translation works: for the classical theorem $\forall x.(P x \vee \neg P x)$, the formula $\neg\neg \forall x.(P x \vee \neg P x)$ is not derivable intuitionistically, while the translation of Gödel and Gentzen extends with $(\forall x.A)^{\mathrm{N}} = \forall x.A^{\mathrm{N}}$.
:::

::: solution exr:cuho-linear
1. Let $w$ be a world, and suppose $w \nVdash p \to q$ and $w \nVdash q \to p$. Then some $v \geq w$ forces $p$ and not $q$, and some $u \geq w$ forces $q$ and not $p$. The order is linear, so $v \leq u$ or $u \leq v$. If $v \leq u$, then $u \Vdash p$ by persistence, which is false. If $u \leq v$, then $v \Vdash q$, which is false. So $w$ forces one of the two implications.
2. Let $w \nVdash \neg p$. Then some $v \geq w$ forces $p$. For each $u \geq w$, the model has a world $t$ above $u$ and $v$, and $t \Vdash p$ by persistence, so $u \nVdash \neg p$. So no world above $w$ forces $\neg p$, and $w \Vdash \neg\neg p$.
3. The left model is linear, and so directed. The middle and the right models are not linear and not directed, since their two upper worlds have no common world above them. The middle model refutes $\neg p \vee \neg\neg p$, so by part 2 it cannot be directed.
:::

::: solution exr:cuho-howard1980
1. In each rule, $x$ is an individual variable and $t$ a term of the language:
$$ \dfrac{\Gamma \vdash M : A}{\Gamma \vdash \lambda x.M : \forall x.A}\ {\forall}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : \forall x.A}{\Gamma \vdash M t : A[x := t]}\ {\forall}\mathrm{E} $$
$$ \dfrac{\Gamma \vdash M : A[x := t]}{\Gamma \vdash \langle t, M \rangle : \exists x.A}\ {\exists}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : \exists x.A \quad \Gamma, y : A \vdash N : C}{\Gamma \vdash \operatorname{let} \langle x, y \rangle = M \operatorname{in} N : C}\ {\exists}\mathrm{E} $$
In ${\forall}\mathrm{I}$, $x$ is not free in the formulas of $\Gamma$. In ${\exists}\mathrm{E}$, $x$ is not free in $C$ or in the formulas of $\Gamma$. These are the eigenvariable conditions.
2. The detours are $(\lambda x.M) t \to M[x := t]$, of the kind $\forall$, and $\operatorname{let} \langle x, y \rangle = \langle t, M \rangle \operatorname{in} N \to N[x := t][y := M]$, of the kind $\exists$. An elimination of a $\operatorname{let}$ gives a commuting conversion, as for case. The proofs use a lemma: if $\Gamma \vdash M : A$, then $\Gamma[x := t] \vdash M[x := t] : A[x := t]$, where $\Gamma[x := t]$ puts $t$ for $x$ in each formula of $\Gamma$. It holds by induction on the derivation, since each rule stays a rule after $t$ is put for $x$. For $\forall$, $x$ is not free in $\Gamma$, so the premise $\Gamma \vdash M : A$ of ${\forall}\mathrm{I}$ and the lemma give $\Gamma \vdash M[x := t] : A[x := t]$. For $\exists$, the lemma applied to $\Gamma, y : A \vdash N : C$ gives $\Gamma, y : A[x := t] \vdash N[x := t] : C$, since $x$ is not free in $\Gamma$ or $C$, and @prop:stlc-substitution with $\Gamma \vdash M : A[x := t]$ gives $\Gamma \vdash N[x := t][y := M] : C$.
3. A proof $M$ of $\forall x.A$ is a function that takes a term $t$ to a proof of $A[x := t]$, and the type of the result changes with the argument. This is the type of dependent functions, the $\Pi$ type of Chapter 7. A proof $\langle t, M \rangle$ of $\exists x.A$ is a pair in which the type $A[x := t]$ of the second part depends on the first part, the $\Sigma$ type of Chapter 7. In Lean, `∀ x, A x` is a $\Pi$ type, and the constructor `Exists.intro` of `∃ x, A x` takes such a pair.
:::

::: solution exr:cuho-statman1979
For a valuation $v$ of the variables bound above an occurrence $\varphi$, let $\Delta_v$ contain $t_p$ if $v(p)$ is true and $f_p$ if $v(p)$ is false. These variables include the free variables of $\varphi$. We prove that $\varphi$ is true under $v$ if and only if $\Gamma, \Delta_v \vdash_{\mathrm{i}} a_\varphi$, by induction on $\varphi$. For $\varphi = \Phi$, $\Delta_v$ is empty, and this is the claim.

If $\varphi$ is true under $v$: for a variable $p$, $t_p \in \Delta_v$, and the formula $t_p \to a_\varphi$ gives $a_\varphi$; $\neg p$ is the same with $f_p$. For $\psi \wedge \chi$ and $\psi \vee \chi$, use the induction hypothesis and the formulas of the case. For $\forall p.\psi$, $\psi$ is true under $v$ with $p$ true and with $p$ false, so the induction hypothesis gives $\Gamma, \Delta_v, t_p \vdash a_\psi$ and $\Gamma, \Delta_v, f_p \vdash a_\psi$. Then ${\to}\mathrm{I}$ gives $t_p \to a_\psi$ and $f_p \to a_\psi$, and the formula of the case gives $a_\varphi$. For $\exists p.\psi$, one of the two is enough.

If $\Gamma, \Delta_v \vdash a_\varphi$: by @thm:cuho-normalization there is a normal term of $a_\varphi$. The type is an atom and there is no $\wedge$, $\vee$ or $\bot$, so by @lem:cuho-normal-shape the term is a spine $x\,N_1 \cdots N_k$, and the path in the type of $x$ ends at $a_\varphi$. A path of an implication ends at the implication or at the right side of one of its arrows. The atom $a_\varphi$ is the last atom only of the formulas of $\Gamma$ for the occurrence $\varphi$, and it occurs in other formulas only to the left of an arrow. So $x$ is one of the formulas for $\varphi$, and the $N_i$ are its arguments. If $\varphi = p$, then $N_1$ is a term of $t_p$. No formula of $\Gamma$ ends in $t_p$, so the head of $N_1$ is in $\Delta_v$, and $t_p \in \Delta_v$: $p$ is true. The case $\neg p$ is the same. For $\wedge$ and $\vee$, the arguments give terms of $a_\psi$, or of $a_\chi$, or of both, and the induction hypothesis applies. For $\forall p.\psi$, the arguments have the types $t_p \to a_\psi$ and $f_p \to a_\psi$. Applied to a new variable, they give $\Gamma, \Delta_v, t_p \vdash a_\psi$ and $\Gamma, \Delta_v, f_p \vdash a_\psi$. Since $p$ is bound once, $\Delta_v$ has neither $t_p$ nor $f_p$, so these are the sets $\Delta$ of the two valuations that extend $v$. The induction hypothesis says that $\psi$ is true under both, so $\varphi$ is true. The case $\exists p.\psi$ is the same with one argument.

The set $\Gamma$ has at most two formulas for each occurrence of a subformula, each with at most five atoms. Hence the formula $C_1 \to \dots \to C_m \to a_\Phi$, with the formulas $C_i$ of $\Gamma$, has a size linear in the size of $\Phi$. This formula is inhabited if and only if $\Phi$ is true. Each quantified Boolean formula can be brought to the form of the exercise in polynomial time, by renaming the bound variables and moving $\neg$ inwards. The truth of quantified Boolean formulas is PSPACE-complete, so the inhabitation problem for $\to$ is PSPACE-hard.
:::
