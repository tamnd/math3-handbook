---
title: Solutions
---

## Check yourself

::: answer chk:lkern-role
1. The kernel. The elaborator hands the term to `addDecl`, the kernel infers its type and compares it with the stated type, the comparison fails, and the declaration does not enter the environment.
2. Every declaration passes the kernel, so a bug in the kernel can let a false statement through. A bug in the elaborator can only make a proof fail. The smaller the kernel, the less code a reader must check and trust.
:::

::: answer chk:lkern-expressions
1. `lam a (sort zero) (lam b (sort zero) (bvar 1))`. `Prop` is `Sort 0`, and `a` is `bvar 1` because one binder, that of `b`, lies between it and its own binder.
2. It refuses it. Before the check the kernel tests that the type and the value contain no `mvar`, and the declaration does not enter the environment.
:::

::: answer chk:lkern-checking
1. Step 3: `whnf_core` takes the β-step on the left, and the quick test then finds the same term `OfNat.ofNat Nat 3 (instOfNatNat 3)` on both sides. The second is step 9, η for structures: the left side is the constructor `Prod.mk` applied to two projections, and the right side is the variable `p`.
2. The answer of step 4 depends only on the types: if $h_1$ and $h_2$ have equal types that are propositions, the proofs are equal, whatever they are. Comparing them would only cost time, since a proof can be a large term.
:::

::: answer chk:lkern-quotients
1. `Quot.ind` builds a proof of the proposition $P\,q$. Any two proofs of one proposition are already definitionally equal by step 4 of @def:lkern-defeq, so the rule never changes an answer of the check.
2. `Quot.sound` is used once, to build $\mathrm{Quot.sound}\,h$, the proof to which `congrArg e` is applied; it takes no part in the comparison of types. The rule of `Quot.lift` is step 3 of the list in the proof.
:::

::: answer chk:lkern-axioms
1. `propext`, for $U\,x = V\,x$, and `Quot.sound`, through function extensionality, for $U = V$. `Classical.choice` is not used in this step.
2. After the rewrite of $U$ to $V$, the term $\mathrm{choose}\,h_U$ becomes $\mathrm{choose}\,h'$, where $h'$ is $h_U$ carried along the equation, a different term from $h_V$. The proof needs this element to be $v = \mathrm{choose}\,h_V$. Both $h'$ and $h_V$ prove $\exists x,\ V\,x$, so proof irrelevance, step 4 of @def:lkern-defeq, makes them definitionally equal, and `rfl` closes the goal.
:::

::: answer chk:lkern-print-axioms
1. Its type `(N → N) → N → N` names `N`, and the type of a declaration is one of its uses. `N` is an axiom, and an axiom reaches itself by a chain of zero uses.
2. $D(d)$ is empty, so the declarations with no axioms form an environment that the kernel accepts and that contains $d$: the theorem holds in the type theory of Lean with no axiom at all.
:::

::: answer chk:lkern-trust
1. `native_decide` puts a new axiom into the term of the proof, and `#print axioms` finds every axiom that the term reaches. `debug.skipKernelTC` changes nothing in the term: the declaration enters the environment with its value, unchecked, and `#print axioms` reads the term, not the history of the check.
2. Part 4: the check decides a relation that is not transitive, so a well-typed term whose type needs a chain of conversions can be refused. Part 3 says that no decidable check could avoid this.
:::

## Solutions

::: solution exr:lkern-expr-succ
With `set_option pp.all true`, Lean 4.36.0 prints the term as

```text
fun (x : Nat) =>
  @HAdd.hAdd.{0, 0, 0} Nat Nat Nat (@instHAdd.{0} Nat instAddNat) x
    (@OfNat.ofNat.{0} Nat (nat_lit 1) (instOfNatNat (nat_lit 1)))
```

So the tree is `lam x (const Nat [])` over a spine of six applications with the head `const HAdd.hAdd [0, 0, 0]`. Its arguments are `const Nat []` three times, the instance `app (app (const instHAdd [0]) (const Nat [])) (const instAddNat [])`, the variable `bvar 0`, and the numeral `app (app (app (const OfNat.ofNat [0]) (const Nat [])) (lit (natVal 1))) (app (const instOfNatNat []) (lit (natVal 1)))`. The nodes `Nat`, `HAdd.hAdd`, `instHAdd`, `instAddNat`, `OfNat.ofNat` and `instOfNatNat` are `const`, the one `bvar` is `x`, and the two `lit` nodes are the raw literal 1, printed `nat_lit 1`.
:::

::: solution exr:lkern-beta-rfl
The first is the β-step, step 1 of @def:lkern-whnf, and the second the ζ-step, step 2. Both belong to `whnf_core`, so the check of @def:lkern-defeq uses them at step 3. There the left side reduces to `OfNat.ofNat Nat 3 (instOfNatNat 3)`, the same term as the right side, and the quick test accepts it.
:::

::: solution exr:lkern-print-small
`t1` is `Or.inl hp`. Its constants are `Or` and `Or.inl`, an inductive type and its constructor, whose types name no axiom, so `'t1' does not depend on any axioms`. `t2` uses `Classical.em`, so it inherits its three axioms, and the other constants, `Or.elim`, `id` and `absurd`, add none: `'t2' depends on axioms: [propext, Classical.choice, Quot.sound]`. Lean 4.36.0 prints these two lines.
:::

::: solution exr:lkern-heights
In Lean 4.36.0, `a` has the height 2: its value `OfNat.ofNat Nat 1 (instOfNatNat 1)` names `instOfNatNat`, of height 1, and `OfNat.ofNat`, an `abbrev`, which does not count. `b` has the height 3, from `a` and from `instAddNat`, both of height 2, and `c` has the height 4. So `c` has the greatest height.

In the check of `c ≡ b`, steps 1 to 4 do not answer: the constants differ, and `Nat` is not a proposition. At step 5 both heads are regular definitions, and `c` has the greater height, so the kernel unfolds `c` to `b`. The quick test then finds `b` and `b` equal. The kernel never unfolds `b`, and so never `a`. Lean accepts `example : c = b := rfl`.
:::

::: solution exr:lkern-eta-pair
The source `p.1` is `Prod.fst p`, a definition whose value is the projection `proj Prod 0 p`. For `p ≡ (p.1, p.2)`, steps 1 to 8 do not answer: `p` is a variable, the right side has the constructor `Prod.mk` at its head, and no δ-step applies at either head. Step 9, η for structures, compares `Prod.fst p` with `proj Prod 0 p` and `Prod.snd p` with `proj Prod 1 p`, and each comparison succeeds after one δ-step.

For the two functions, the quick test of step 1 compares two λ-terms part by part. The domains are both `Nat × Nat`, and the bodies are `q` and `(q.1, q.2)` for a new variable `q`, which is the first check again. So both checks use η for structures, and neither uses η for functions, since both sides of the second are λ-terms. The rule η for functions is needed when one side is not a λ-term, as in `f ≡ fun x => f x` with a variable `f`.
:::

::: solution exr:lkern-axioms-std
`Nat.add_comm` is proved by recursion on the second argument, with the lemmas `Nat.zero_add` and `Nat.succ_add`, also proved by recursion. The recursion compiles to the recursor of `Nat`, and the rewrites become `Eq.mpr` and `congrArg`. None of these constants reaches an axiom, so the list is empty.

In `Classical.em`, `Classical.choice` enters through `choose` and `choose_spec`, which define $u$, $v$ and their properties. `propext` enters in `hpred`, where it makes $U\,x = V\,x$ from the two implications. `Quot.sound` enters through `funext`, which turns these equations into $U = V$ (@thm:lkern-funext).
:::

::: solution exr:lkern-funext-steps
They are not definitionally equal. The check compares the bodies `0 + n` and `n` for a variable `n`, and `Nat.add 0 n` is stuck, since `Nat.add` recurses on its second argument. Lean refuses `rfl` for `f = g`.

The proof is the term of @thm:lkern-funext with $E\,k\,k' := \forall x,\ k\,x = k'\,x$, $e := \lambda q\,x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\lambda k\,k'\,p.\,p\,x)\,q$ and $h := \mathrm{Nat.zero\_add}$, which has the type $\forall n,\ 0 + n = n$, that is $E\,f\,g$ after β-steps. The term $\mathrm{congrArg}\,e\,(\mathrm{Quot.sound}\,h)$ has the type $e\,(\mathrm{Quot.mk}\,E\,f) = e\,(\mathrm{Quot.mk}\,E\,g)$, and the kernel compares it with $f = g$. Both have the head `Eq`, so step 7 compares the arguments. On the left, a β-step turns $e\,(\mathrm{Quot.mk}\,E\,f)$ into the λ-term $\lambda x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\ldots)\,(\mathrm{Quot.mk}\,E\,f)$. Here $f$ is a λ-term too, so the quick test compares the bodies, with no η for functions. The ι-step of `Quot.lift` gives $(\lambda k.\,k\,x)\,f$, and two β-steps give $0 + x$, the body of $f$. The right side is the same with $g$ and $x$. In Lean, with the `let`s of the library written out:

```lean
theorem funext' {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}
    (h : ∀ x, f x = g x) : f = g :=
  let eqv (f g : (x : α) → β x) : Prop := ∀ x, f x = g x
  let extfunApp (q : Quot eqv) (x : α) : β x :=
    Quot.lift (fun (f : (x : α) → β x) => f x) (fun _ _ h => h x) q
  congrArg extfunApp (Quot.sound h)

theorem zfun : (fun n : Nat => 0 + n) = (fun n => n) := funext Nat.zero_add
```

`#print axioms` gives `[Quot.sound]` for both.
:::

::: solution exr:lkern-quot-iota
$F\,(\mathrm{Quot.mk}\,r\,7)$ is $\mathrm{Quot.lift}\,(\lambda n.\,n \% 2)\,h\,(\mathrm{Quot.mk}\,r\,7)$. The ι-step of @eq:lkern-quot-iota gives $(\lambda n.\,n \% 2)\,7$, and a β-step gives $7 \% 2$. This is `HMod.hMod 7 2`, which δ-steps unfold to `Nat.mod 7 2`, and the arithmetic of @prop:lkern-nat-literals gives the literal 1. The right side `1` unfolds to the same literal, so `rfl` succeeds.

For a variable `q`, the term $\mathrm{Quot.lift}\,(\lambda n.\,n \% 2)\,h\,q$ is in weak head normal form: the ι-step needs `Quot.mk` in the last argument, and `q` is a variable. No step of @def:lkern-defeq relates it to the literal 1, so Lean refuses `rfl`. Nor can `F q = 1` be proved for every `q`, by `Quot.ind` or otherwise, since $F\,(\mathrm{Quot.mk}\,r\,8) = 0$.
:::

::: solution exr:lkern-read-export
The expressions 19 to 21 are `s z`, `s (s z)` and `P (s (s z))`, and 23 is `P two`. Line 24 is the Π-type with the binder `h`, the name 16, of type 21 and body 23. The body does not use `bvar 0`, so this is the arrow `P (s (s z)) → P two`. Line 25 is `fun h : P (s (s z)) => h`, with the body `bvar 0`. The last line is the theorem with the name 15, of type 24 and value 25: it is `two_eq`. The tables are separate, so the name 16 and the expression 16 are different objects. To check it, the kernel infers the type `P (s (s z)) → P (s (s z))` of the value and compares it with 24, which needs `P (s (s z)) ≡ P two`: δ `two`, δ `twice`, β and β, the trace of @sec:lkern-print-axioms.
:::

::: solution exr:lkern-native-decide
For `theorem nd : (12345 : Nat) * 6789 = 83810205 := by native_decide`, Lean 4.36.0 prints `'nd' depends on axioms: [nd._native.native_decide.ax_1_1]`. The axiom has the type `decide (12345 * 6789 = 83810205) = true`, and the value of `nd` is `of_decide_eq_true` applied to the instance `instDecidableEqNat` and to the axiom. `checkaxioms` refuses `nd` because the axiom is not one of the three (@prop:m3l-axioms-check). The statement is true, but its proof rests on a run of the compiler, which the kernel did not check. A false statement: with `def liar (n : Nat) : Bool := true` and `@[implemented_by liar] def g (n : Nat) : Bool := false`, `native_decide` proves `g 0 = true`, while `rfl` proves `g 0 = false`, and the two give `False`. The attribute `implemented_by` makes it possible.
:::

::: solution exr:lkern-compute-axioms
Take the file

```lean
theorem c1 : 2 + 2 = 4 := rfl
theorem c2 (f : Nat → Nat) : (fun x => f x + 0) = f := funext fun _ => rfl
theorem c3 (p : Prop) : p ∨ ¬p := Classical.em p
```

Compile it with `lean Cmp.lean -o Cmp.olean` and export it with `LEAN_PATH=. leanexport Cmp -- c1 c2 c3 > cmp.ndjson`, which writes 3,672 lines with 160 declarations. Then `lkern -axioms -only c1,c2,c3 cmp.ndjson` prints

```text
read 3672 lines, 160 declarations
'c1' does not depend on any axioms
'c2' depends on axioms: [Quot.sound]
'c3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

and `#print axioms` in Lean 4.36.0 prints the same three lines. `c1` is checked by arithmetic on literals, `c2` uses `funext` and so `Quot.sound`, and `c3` uses `Classical.em`. `lkern -check cmp.ndjson` stops at once with `stopped: Eq has universe parameters`. The export lists the dependencies first, and `Eq` is the first declaration outside the fragment of @alg:lkern-check, which has no universe parameters and no inductive types.
:::

::: solution exr:lkern-diaconescu-lean
This proof uses `Classical.choose` and `Classical.choose_spec` in place of `Classical.em`:

```lean
theorem diaconescu (p : Prop) : p ∨ ¬p := by
  let U : Prop → Prop := fun x => x = True ∨ p
  let V : Prop → Prop := fun x => x = False ∨ p
  have exU : ∃ x, U x := ⟨True, Or.inl rfl⟩
  have exV : ∃ x, V x := ⟨False, Or.inl rfl⟩
  have hu : U (Classical.choose exU) := Classical.choose_spec exU
  have hv : V (Classical.choose exV) := Classical.choose_spec exV
  -- if p holds, U = V, so the two choices are equal
  have same : p → Classical.choose exU = Classical.choose exV := by
    intro hp
    have hUV : U = V := funext fun x =>
      propext ⟨fun _ => Or.inr hp, fun _ => Or.inr hp⟩
    have hch : ∀ (eU : ∃ x, U x) (eV : ∃ x, V x),
        Classical.choose eU = Classical.choose eV := by
      rw [hUV]; intro _ _; rfl
    exact hch exU exV
  rcases hu with hu | hp
  · rcases hv with hv | hp
    · right
      intro hp
      have e := same hp
      rw [hu, hv] at e
      exact e ▸ trivial
    · exact Or.inl hp
  · exact Or.inl hp
```

Lean 4.36.0 accepts it, and `#print axioms diaconescu` prints `[propext, Classical.choice, Quot.sound]`. The `rfl` after `rw [hUV]` is proof irrelevance: both sides are `choose` of a proof of $\exists x,\ V\,x$. The last line turns $\mathrm{True} = \mathrm{False}$ into a proof of `False`.
:::

::: solution exr:lkern-diaconescu-bool
Let $U\,b := (b = \mathrm{true}) \vee p$ and $V\,b := (b = \mathrm{false}) \vee p$. They hold of `true` and of `false` by their left sides, and choice gives $u$ and $v$ with $U\,u$ and $V\,v$. If $p$ holds, $U\,b \leftrightarrow V\,b$ for each $b$, `propext` gives $U\,b = V\,b$, function extensionality gives $U = V$, and as in the proof of @thm:lkern-diaconescu, proof irrelevance gives $u = v$. If the right side of $U\,u$ or of $V\,v$ holds, then $p$. Otherwise $u = \mathrm{true}$ and $v = \mathrm{false}$, and $u \neq v$, so $\neg p$.

Only the step $u \neq v$ changes: `true` and `false` are different constructors of `Bool`, and `Bool.noConfusion` refutes `true = false`, with no detour through a proof of `False`. This proof still uses `propext`: $U\,b$ and $V\,b$ are different propositions, not definitionally equal, and $U = V$ needs them equal; we do not show that every proof needs it. In Lean 4.36.0 this version depends on `[propext, Classical.choice, Quot.sound]`.
:::

::: solution exr:lkern-funext-proof
In the proof of @thm:lkern-funext, the kernel turns $e\,(\mathrm{Quot.mk}\,E\,f)$ by β-, ι- and β-steps into $\lambda x.\,f\,x$, and the same steps turn $e\,(\mathrm{Quot.mk}\,E\,g)$ into $\lambda x.\,g\,x$. Two λ-terms are compared by their bodies, so with no η for functions the type of the term is definitionally equal to $(\lambda x.\,f\,x) = (\lambda x.\,g\,x)$, and the term proves this equation.

Assume $f = \lambda x.\,f\,x$ is provable for each $f$. Then $f = \lambda x.\,f\,x = \lambda x.\,g\,x = g$, by the term above and by symmetry and transitivity, so `funext` holds. Conversely, assume `funext`. Since $(\lambda y.\,f\,y)\,x$ reduces to $f\,x$ by a β-step, $\lambda x.\,\mathrm{rfl}$ proves $\forall x,\ f\,x = (\lambda y.\,f\,y)\,x$, and `funext` gives $f = \lambda x.\,f\,x$.
:::

::: solution exr:lkern-axiom-closure-go
Let $G$ be the graph whose edges are the uses of @def:lkern-axiom-dependency, which `Deps` lists. Then $D(d)$ is the set of axioms reachable from $d$ in $G$. Tarjan's method outputs the strongly connected components so that a component comes after each component it has an edge to. For a component $C$, the program sets $S(C)$ to the axioms in $C$ together with $S(C')$ for each component $C'$ with an edge from $C$.

We show $S(C) = D(d)$ for each $d$ in $C$, by induction on the order of output. Each $C'$ with an edge from $C$ comes before $C$, so $S(C') = D(d')$ for its members $d'$. A path from $d$ either stays in $C$ or leaves it by an edge to some $C'$. So an axiom reachable from $d$ is in $C$ or in some $D(d')$, and is in $S(C)$. Conversely, members of $C$ reach each other, and through the edge they reach each $C'$, so each element of $S(C)$ is reachable from $d$. An axiom is in its own component and reaches itself. The program sorts each set with `Cmp`, which is `Name.lt` (@prop:lkern-print-axioms), and prints it in the same form.
:::

::: solution exr:lkern-eta-structure-proof
Let $s = S.\mathrm{mk}\,\vec{p}\,(\mathrm{proj}\,S\,0\,t) \dots (\mathrm{proj}\,S\,(n-1)\,t)$. First let the head of $t$ be a definition. At step 5 the head of $s$ is a constructor and the head of $t$ is a definition, so the kernel unfolds $t$. Let $t_0 = t$, and let $t_{j+1}$ be $t_j$ after a δ-step and `whnf_core`, up to $t_k$, whose head is not a definition. We show by induction on $k - j$ that the check proves $t_j \equiv s$. For $j = k$, the check reaches step 9 with $t_k$, and compares $\mathrm{proj}\,S\,i\,t$ with $\mathrm{proj}\,S\,i\,t_k$. These are two projections of the same field, and step 6 compares $t$ with $t_k$, which the same $k$ δ-steps join. For $j < k$, the check of $t_j \equiv s$ takes one δ-step to the check of $t_{j+1} \equiv s$, which succeeds by induction.

Now let the weak head normal form of $t$ be $S.\mathrm{mk}\,\vec{p}\,\vec{a}$. After the δ-steps both sides have the head $S.\mathrm{mk}$, and step 7 compares the arguments. The parameters are equal. The field $i$ of $s$ is $\mathrm{proj}\,S\,i\,t$, which the same δ-steps and the projection step of @def:lkern-whnf reduce to $a_i$. So the arguments are equal, and the check succeeds.
:::

::: solution exr:lkern-diaconescu1975
Both sets are subsets of $\{0, 1\}$, made by separation with the formula $p$. $0 \in A$ and $1 \in B$, so both are nonempty, and the axiom of choice gives $f$ on $\{A, B\}$ with $f(A) \in A$ and $f(B) \in B$. If $f(A) = 1$, then $1 = 0 \vee p$, so $p$. If $f(B) = 0$, then $p$ in the same way. Otherwise $f(A) = 0$ and $f(B) = 1$. If $p$ held, then $A = \{0, 1\} = B$ by extensionality, and $f(A) = f(B)$, a contradiction; so $\neg p$. In each case $p \vee \neg p$, and the argument uses no excluded middle: each case split is on the equality of two elements of $\{0, 1\}$, which is decidable.

The axiom of extensionality of sets takes the place of both `propext` and `funext`: it makes $A$ and $B$ equal when they have the same elements, as `propext` and `funext` make $U$ and $V$ equal. Since $f$ is a function on sets, $f(A)$ depends only on $A$; in Lean this step needed proof irrelevance. Goodman and Myhill gave this proof for constructive set theory [@goodman1978].
:::

::: solution exr:lkern-carneiro2019
Take the term $\mathrm{id}_\alpha\,(\mathrm{id}_\beta\,e)$, where $\mathrm{id}_\tau : \tau \to \tau$. The check accepts $\mathrm{id}_\beta\,e$ at the type $\beta$, since $e : \gamma$ and $\gamma \Leftrightarrow \beta$. It then accepts $\mathrm{id}_\alpha\,(\mathrm{id}_\beta\,e)$ at the type $\alpha$, since $\beta \Leftrightarrow \alpha$. The term reduces by a δ-step and a β-step to $\mathrm{id}_\alpha\,e$. For this term the check needs $\gamma \Leftrightarrow \alpha$, which fails, so it refuses the term at the type $\alpha$, and at every type. So reduction does not keep types for the relation that the kernel decides, though it does for definitional equality, which is transitive. This is the example of Carneiro's Section 3.1.2 [@carneiro2019], and @sec:cic-limits gives types $\alpha$, $\beta$ and $\gamma$ of this kind.
:::
