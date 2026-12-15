---
title: What the kernel checks
---

Lean is a large program, and its tactics are larger. `simp`, `linarith` and `omega` are long programs written by many people, and a program of that size has bugs. So why trust a proof that a tactic found? The answer is that Lean does not trust the tactic either. This section shows where the trust goes: to the kernel, which checks each proof term, and to three axioms.

## From source to term

The text of a proof goes through several stages before it becomes a theorem. @fig:tac-pipeline shows them.

::: figure fig:tac-pipeline {fig=f4-tac-pipeline width=1.0}
The path from source text to a theorem. The parser turns the text into syntax, and the elaborator turns the syntax into a term: it fills in implicit arguments, finds instances and runs the tactics. The kernel checks the type of the term, and only then does the theorem go into the environment. Only the kernel is trusted.
:::

::: definition def:tac-elaboration (Elaboration) {lean="none: a stage of the Lean system, not a declaration"}
**Elaboration** is the stage of Lean that turns the syntax of a declaration into a term of the type theory. It fills in implicit arguments by unification, finds instances of type classes, inserts coercions, unfolds notation, and runs tactics. Its output for a theorem is a proof term with no metavariables.
:::

The elaborator does most of the work, and most of Lean is the elaborator. All the tactics of this chapter run inside it. When a tactic has a bug, its output is a wrong term, or a term whose type is not the statement. The elaborator does not have to notice this, since its output goes to the kernel.

::: definition def:tac-proof-kernel (Kernel) {lean="none: a part of the Lean system, not a declaration"}
The **kernel** of Lean is the program that checks each declaration before it enters the environment. For a theorem, it computes the type of the proof term by the rules of the type theory of Chapter 2, and checks that this type is the statement, up to definitional equality. It knows the rules for the forms of term, the inductive types with their recursors, quotients, and the declarations in the environment. It does not know tactics, notation or type classes.
:::

The kernel is a small part of Lean, written in C++, and it is not changed often. Its rules are the rules of @alg:typ-type-check, with dependent types, universes, inductive types and definitional unfolding added. A tool called `lean4checker` runs the declarations of a project through the kernel again, from the compiled files, and other people have written independent checkers for the same terms. A wrong term that a tactic built fails the check, and Lean reports an error at the declaration.

::: remark rem:tac-de-bruijn (The de Bruijn criterion)
A proof assistant satisfies the **de Bruijn criterion** when each proof that it accepts can be checked by a small program that is independent of the rest of the system. Barendregt and Wiedijk named the criterion after de Bruijn, whose Automath of the late 1960s already worked in this way [@barendregt2005; @debruijn1970]. Lean satisfies it, with the kernel as the small program. Then a user has to trust the kernel and the axioms, and not the elaborator, the tactics or the automation. New tactics can be added to Lean without risk to the proofs.
:::

## A small engine that need not be trusted

A tactic engine for the small language of Chapter 2 shows the criterion at work. The program `examples/F4/goals` keeps a list of goals, each with its hypotheses, its target and a numbered hole. Its tactics fill holes with pieces of term, as in Section 3.1, and the type checker of @alg:typ-type-check is its kernel.

::: algorithm alg:tac-goal-engine (A tactic engine)
1. start with one goal: the empty context, the statement $B$ as target, and the hole $0$; the term is the hole $0$
2. for each tactic, act on the first goal $\Gamma \vdash A$ with hole $n$:
3. | `intro x`: if $A$ is $A_1 \to A_2$, fill $n$ with `fun (x : A₁) => ?m`, for a new hole $m$, and replace the goal by $\Gamma, x : A_1 \vdash A_2$ with hole $m$
4. | `apply f`: if $f : A_1 \to \dots \to A_k \to A$ in $\Gamma$, fill $n$ with $f\,?m_1 \dots ?m_k$, and replace the goal by the $k$ goals $\Gamma \vdash A_i$
5. | `exact t`: if $t$ has the type $A$ in $\Gamma$, fill $n$ with $t$, and remove the goal
6. when no goal is left, put the pieces into their holes, starting from the hole $0$, and return the term
7. check the term with the type checker, and compare its type with $B$
:::

The two tactics that change the shape of the goal are a few lines each. `Intro` moves the left side of an arrow into the context. `Apply` peels the arrows off the type of `f` until the rest is the target, and makes a goal for each argument.

```go file=examples/F4/goals/goals.go region=intro-apply
// Intro turns a goal A -> B into the goal B with x : A in the context.
// The hole gets fun (x : A) => ?new.
func (s *State) Intro(x string) error {
    g, err := s.first()
    if err != nil {
        return err
    }
    if g.Target.Kind != "->" {
        return fmt.Errorf("intro: the target %s is not an implication", g.Target)
    }
    hyps := append(append([]Hyp{}, g.Hyps...), Hyp{x, g.Target.Left})
    ng, h := s.newGoal(hyps, g.Target.Right)
    s.fill[g.Hole] = stlc.Fun(x, g.Target.Left, h)
    s.Goals = append([]Goal{ng}, s.Goals[1:]...)
    return nil
}

// Apply uses a hypothesis f : A1 -> ... -> An -> B on a goal B. The hole
// gets f ?1 ... ?n, and the goals A1, ..., An take the place of the goal.
func (s *State) Apply(f string) error {
    g, err := s.first()
    if err != nil {
        return err
    }
    t, ok := g.lookup(f)
    if !ok {
        return fmt.Errorf("apply: unknown hypothesis %s", f)
    }
    term := stlc.Var(f)
    var goals []Goal
    for !stlc.Equal(t, g.Target) {
        if t.Kind != "->" {
            return fmt.Errorf("apply: %s does not end in %s", f, g.Target)
        }
        ng, h := s.newGoal(g.Hyps, t.Left)
        goals = append(goals, ng)
        term = stlc.App(term, h)
        t = t.Right
    }
    s.fill[g.Hole] = term
    s.Goals = append(goals, s.Goals[1:]...)
    return nil
}
```

Here is the proof of @fig:tac-opening, run in the engine. It prints the state after the three introductions, then the term, then the result of the check.

```go file=examples/F4/goals/goals_test.go region=run
target := stlc.Arrow(stlc.Arrow(p, q), stlc.Arrow(stlc.Arrow(q, r), stlc.Arrow(p, r)))
s := Start(target)
s.Intro("hpq")
s.Intro("hqr")
s.Intro("hp")
fmt.Println(s)
s.Apply("hqr")
s.Apply("hpq")
s.Exact(stlc.Var("hp"))
term, _ := s.Term()
fmt.Println(Show(term))
a, err := stlc.Check(stlc.Context{}, term)
fmt.Println(a, err, stlc.Equal(a, target))
```

```text
hpq : (p -> q)
hqr : (q -> r)
hp : p
⊢ r
fun hpq => fun hqr => fun hp => hqr (hpq hp)
((p -> q) -> ((q -> r) -> (p -> r))) <nil> true
```

The state looks like the infoview, and the term is the term of Lean. The engine also has a tactic `Trust`, which closes a goal with a hypothesis and checks nothing. It is a bug on purpose. Used on the goal `r` with the hypothesis `hq : q`, it gives a term that is well typed, but whose type is not the statement:

```go file=examples/F4/goals/goals_test.go region=trust
target := stlc.Arrow(p, stlc.Arrow(q, r))
s := Start(target)
s.Intro("hp")
s.Intro("hq")
s.Trust("hq") // closes the goal r with hq : q, a bug
term, _ := s.Term()
a, err := stlc.Check(stlc.Context{}, term)
accepted := err == nil && stlc.Equal(a, target)
```

The term is `fun hp => fun hq => hq`, of type $p \to q \to q$. The check finds this type, compares it with $p \to q \to r$, and rejects the proof. Both parts of the check matter. A kernel that only asked whether the term is well typed would accept this term, since the bug made a proof of the wrong statement.

## The three axioms

The kernel checks a term against the rules and the environment. The environment holds definitions, which the kernel checks, and axioms, which it takes on trust. Mathlib uses three axioms, and Lean declares them in its core library:

```lean
#check @propext
#check @Quot.sound
#check @Classical.choice
```

```text
@propext : ∀ {a b : Prop}, (a ↔ b) → a = b
@Quot.sound : ∀ {α : Sort u_1} {r : α → α → Prop} {a b : α}, r a b → Quot.mk r a = Quot.mk r b
@Classical.choice : {α : Sort u_1} → Nonempty α → α
```

::: definition def:tac-standard-axioms (The standard axioms) {lean="none: three declarations of Lean core, checked by #check above"}
The **standard axioms** of Lean are the three axioms that Mathlib uses. `propext` says that two equivalent statements are equal. `Quot.sound` says that two terms related by $r$ have equal classes in the quotient by $r$. `Classical.choice` takes a proof that a type is not empty and gives a term of the type.
:::

The first two are true in the reading of types as sets, and they make equality behave as in set theory. Function extensionality, which @sec:tac-rewrite used, is a theorem proved from `Quot.sound`. The third is the axiom of choice in a strong form: it picks an element of each nonempty type, with no other information. It is the source of all classical logic in Lean.

::: proposition prop:tac-em-from-choice (Diaconescu) {lean="none: Lean core proves it as Classical.em; the proof is in F7"}
From `Classical.choice`, `propext` and function extensionality, the excluded middle follows: for each statement $p$, $p \vee \neg p$.
:::

The proof uses choice to pick an element from each of two sets of statements that depend on $p$, and compares the two picks. F7 gives it in full, and @exr:tac-diaconescu follows it in Lean. Lean proves `Classical.em` in this way, so the excluded middle is not an axiom of Lean: it is a theorem of the three axioms.

## Reading #print axioms

The command `#print axioms t` lists the axioms that the theorem `t` uses, through all the lemmas of its proof. F1, @sec:what-lean-checks used it to find `sorry`. Here it is on some theorems of this chapter and of Mathlib:

```lean
theorem F4.and_swap2 (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
#print axioms F4.and_swap2
theorem F4.funext_use : (fun x : ℕ => 0 + x) = (fun x => x) := by
  funext x
  simp
#print axioms F4.funext_use
#print axioms Nat.add_comm
#print axioms Nat.Prime.two_le
#print axioms Classical.em
#print axioms irrational_sqrt_two
```

```text
'F4.and_swap2' does not depend on any axioms
'F4.funext_use' depends on axioms: [propext, Quot.sound]
'Nat.add_comm' does not depend on any axioms
'Nat.Prime.two_le' depends on axioms: [propext]
'Classical.em' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

@fig:tac-axioms puts these results in a table. The proof of `F4.funext_use` uses `Quot.sound` through `funext`, and `propext` through a lemma that `simp` uses. A proof that uses no axiom is constructive in the strict sense: it is a computation. Most of Mathlib uses all three, because Mathlib uses the excluded middle freely, as F1 did. The list says which proofs are constructive, and it shows `sorry` and any other axiom that a proof brings in. It does not say whether the statement is the one that you meant.

::: figure fig:tac-axioms {fig=f4-tac-axioms width=1.0}
The axioms used by eight theorems, as `#print axioms` reports them. A filled dot means that the theorem uses the axiom. Two proofs use none, and four use all three. The last row, a proof by `native_decide`, also uses an axiom that stands for compiled code.
:::

## decide and native_decide

Some statements can be decided by a computation: a statement about small numbers, or about a finite set. The tactic `decide` finds the `Decidable` instance of the statement, and the kernel evaluates it to `true`. The kernel is slow at this, since it computes with terms, and it works only for small inputs. The tactic `native_decide` compiles the same computation to machine code and runs it.

```lean
theorem F4.prime_97 : Nat.Prime 97 := by decide
theorem F4.prime_big : Nat.Prime 1000003 := by native_decide
theorem F4.prime_norm : Nat.Prime 1000003 := by norm_num
#print axioms F4.prime_97
#print axioms F4.prime_big
#print axioms F4.prime_norm
```

```text
'F4.prime_97' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4.prime_big' depends on axioms: [propext, Classical.choice, Quot.sound, F4.prime_big._native.native_decide.ax_1_1]
'F4.prime_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The proof by `native_decide` has a new axiom. The kernel cannot run machine code, so Lean adds an axiom that says the compiled computation returned `true`, and the proof uses it. This axiom moves the compiler, and the code that it calls, into the trusted part of @fig:tac-pipeline. The proof by `norm_num` has no such axiom: it builds a certificate that the kernel checks, so it needs only the three standard axioms. Mathlib does not accept `native_decide` in its proofs.

::: check chk:tac-kernel
1. A new tactic has a bug, and it makes a wrong proof term. What happens when you use it?
2. Why does the engine compare the type of the term with the statement, and not only check that the term has a type?
3. A theorem uses `Classical.choice`. Does it follow that its proof is not constructive?
:::
