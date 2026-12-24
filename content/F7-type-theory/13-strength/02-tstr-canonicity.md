---
title: "Normalization and canonicity"
---

Normalization also says what a closed term of an inductive type is: a constructor applied to arguments. For `Nat`, it is a numeral. This section proves this for the calculus of Chapter 9, and shows how the axioms of Lean break it.

## Canonicity

Write $\underline{k}$ for the numeral $\mathrm{Nat.succ}\,(\cdots(\mathrm{Nat.succ}\,\mathrm{Nat.zero}))$ with $k$ copies of $\mathrm{Nat.succ}$.

::: definition def:tstr-canonicity (Canonicity)
A type theory has **canonicity** for `Nat` when each closed term $t : \mathrm{Nat}$ is definitionally equal to a numeral $\underline{k}$. More generally, it has canonicity for an inductive type $T$ when each closed term of type $T$ is definitionally equal to a constructor of $T$ applied to arguments.
:::

::: lean def:tstr-canonicity
:::

With canonicity, a function $f : \mathrm{Nat} \to \mathrm{Nat}$ is a program: reduction finds the numeral of $f\,\underline{k}$.

::: theorem thm:tstr-canonicity (Canonicity of the calculus of Chapter 9) {lean="none: the proof needs the strong normalization of the calculus, which is not yet in Lean"}
In the calculus of @thm:cic-sn, with no axioms in the environment, each closed term $t : \mathrm{Nat}$ is definitionally equal to exactly one numeral.
:::

::: proof
By @thm:cic-sn, $t$ reduces to a normal form $t'$, which is closed. By @thm:cic-subject-reduction, $t' : \mathrm{Nat}$. We show the shape lemma: a closed normal term $u$ whose type is an inductive type $T$ is a constructor $c$ of $T$ applied to arguments. The proof is by induction on the size of $u$.

Write $u = h\,a_1 \cdots a_k$, where $h$ is not an application. The head $h$ is not a variable, since $u$ is closed. It is not a sort or a Π-type, since their types are sorts. It is not an inductive type, since then the type of $u$ is a sort or a Π-type, which is not convertible with $T$ by part 1 of @thm:cic-confluence. It is not a λ: if $k > 0$ then $u$ is a β-redex, and if $k = 0$ then the type of $u$ is a Π-type, which is not convertible with $T$ by part 1 of @thm:cic-confluence. It is not a definition, since a δ-step would apply, and it is not an axiom, since there are none. If $h$ is a recursor $T'.\mathrm{rec}$, its type is a Π-type until all its arguments are given, so the major premise $a_j$ is present. It is a closed normal term of an inductive type, and smaller than $u$. By induction, it is a constructor applied to arguments, so an ι-step applies to $u$, against normality. So $h$ is a constructor.

For $T = \mathrm{Nat}$, either $t' = \mathrm{Nat.zero}$ or $t' = \mathrm{Nat.succ}\,a$ with $a$ a closed normal term of type `Nat`. By induction on the size, $t'$ is a numeral. Two different numerals are distinct normal forms, so by @thm:cic-confluence they are not definitionally equal.
:::

The same proof gives the properties of closed proofs that Chapter 3 found for the simply typed calculus (@prop:cuho-disjunction). A closed proof of $A \vee B$ normalizes to $\mathrm{Or.inl}\,a$ or $\mathrm{Or.inr}\,b$, so $A$ or $B$ has a closed proof. This is the disjunction property. A closed proof of $\exists n : \mathrm{Nat},\ P\,n$ normalizes to $\mathrm{Exists.intro}\,m\,p$ with $p : P\,m$, and $m$ is a numeral $\underline{k}$ by canonicity. This is the existence property: a closed proof of an existence statement contains a witness, which a computation finds.

## The axioms of Lean

Lean adds three axioms to its kernel: `propext`, `Quot.sound` and `Classical.choice` (@sec:lkern-axioms). An axiom is a constant with no rule of reduction. So the proof above fails at one step: the head $h$ can be an axiom. A term with an axiom at its head is normal, and the shape lemma does not hold for it.

::: proposition prop:tstr-choice-breaks-canonicity (The axioms of Lean break canonicity) {lean="none: the statement is about the definitional equality that Lean checks, which a statement in Lean cannot express"}
In Lean with its axioms, these closed terms of type `Nat` are not definitionally equal to a numeral:

1. `Classical.choice ⟨0⟩`, where `⟨0⟩ : Nonempty Nat`;
2. `@Eq.rec Prop (True ∧ True) (fun _ _ => Nat) 5 True h`, where `h : (True ∧ True) = True` is a proof with `propext`.
:::

::: proof
For part 1, the head of the term is the axiom `Classical.choice`, applied to all its arguments. No rule of reduction has this constant at its head, so each reduct of the term is `Classical.choice` applied to reducts of the arguments. Each reduct of a numeral is the numeral itself. Axioms add no rules, so part 1 of @thm:cic-confluence still holds, and the term has no common reduct with a numeral. Proof irrelevance and η for structures do not apply, since `Nat` is neither a proposition nor a structure. So the term is not definitionally equal to a numeral.

For part 2, an ι-step on `Eq.rec` needs the major premise `h` to reduce to `Eq.refl`. The head of `h` is `propext`, an axiom, so it does not. Lean also accepts an ι-step when the type of the major premise has equal indices, that is, when `True ∧ True ≡ True`. These two terms are normal, with the different heads `And` and `True`, so they are not definitionally equal. So the term is stuck, and as in part 1 it is not a numeral.
:::

In Lean 4.36.0, with the two terms named `c0` and `e`, `#reduce` prints `Classical.choice c0._proof_1` and `tt ▸ 5`, where `tt` is the proof by `propext`. Both `rfl` and `decide` fail on `e = 5`. The proposition is still true, and `simp [e]` proves it: a cast into a constant family keeps the value. The axioms break canonicity, but not consistency: @sec:tstr-set-model gives a model in which all three axioms hold. @fig:tstr-canonicity shows a term that computes and a term that stops.

::: figure fig:tstr-canonicity {fig=f7-tstr-canonicity width=1.0}
Two closed terms of type `Nat` in the kernel of Chapter 9 with the axiom `choice`. Top, `double 2` reduces in five rounds of weak head normal form to the numeral $4$. Bottom, `Nat.add (choice Nat p) 1`, with $p$ the proof `Nonempty.intro Nat 0`, gives one `Nat.succ`, and then its argument is the axiom `choice` applied to its arguments, which no rule reduces.
:::

## Running closed terms

The next algorithm reads off the numeral of a closed term of type `Nat`, or finds the place where an axiom stops it.

::: algorithm alg:tstr-canonical (The numeral of a closed term)
Input: an environment and a closed term $t : \mathrm{Nat}$. Output: a numeral $\underline{k}$ with $t \equiv \underline{k}$, or the number of $\mathrm{Nat.succ}$ found and the term that does not reduce.

1. Set $k := 0$.
2. Put $t$ in weak head normal form with @alg:cic-whnf.
3. If the result is $\mathrm{Nat.zero}$, output $\underline{k}$.
4. If it is $\mathrm{Nat.succ}\,a$, set $k := k + 1$ and $t := a$, and go to step 2.
5. Otherwise output $k$ and the result. If its head is a recursor, the constant that blocks it is the head of its major premise.
:::

::: lean alg:tstr-canonical
:::

```go file=examples/F7/tstr/canonical.go region=tstr-canonical
// Canonical evaluates a closed term of type Nat in the kernel k: it puts
// the term in weak head normal form, counts a Nat.succ and goes on with its
// argument, and ends at Nat.zero or at a head that is neither.
func Canonical(k *cic.Kernel, t cic.Term) Result {
    var r Result
    for round := 1; ; round++ {
        var steps []string
        w := k.Whnf(t, &steps)
        name, as := head(w)
        if len(steps) == 0 {
            steps = []string{"no step"}
        }
        shape := cic.Show(w)
        switch {
        case name == "Nat.zero" && len(as) == 0:
            r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  Nat.zero", round, strings.Join(steps, ", ")))
            r.Done = true
            return r
        case name == "Nat.succ" && len(as) == 1:
            r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  Nat.succ ·", round, strings.Join(steps, ", ")))
            r.N++
            t = as[0]
        default:
            r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  %s", round, strings.Join(steps, ", "), shape))
            r.Stuck, r.Blocked = w, blocker(k, w)
            return r
        }
    }
}
```

By @thm:tstr-canonicity, in an environment with no axioms the loop ends at step 3. Each round removes one $\mathrm{Nat.succ}$, and @thm:cic-sn bounds the steps of each round. The environment of Chapter 9 with `double`, extended by an inductive `Nonempty` in `Prop` and the axiom `choice : Π(α : Type). Nonempty α → α`, gives two runs. The command `tstr -canon 'double 2'` prints

```text
1  δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
2  ι Nat.rec, β, β  ⇒  Nat.succ ·
3  ι Nat.rec  ⇒  Nat.succ ·
4  no step  ⇒  Nat.succ ·
5  no step  ⇒  Nat.zero
numeral 4
```

and for `Nat.add (choice Nat (Nonempty.intro Nat 0)) 1` it prints

```text
1  δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
2  ι Nat.rec  ⇒  choice Nat (Nonempty.intro Nat 0)
stuck after 1 succ: choice blocks the reduction
```

The recursor of `Nonempty` eliminates only into `Prop`, so no term without the axiom can take the number out of the proof `Nonempty.intro Nat 0`.

::: check chk:tstr-canonicity
1. In the proof of @thm:tstr-canonicity, where does the proof use that the environment has no axioms?
2. The term `(λ(x : Nat). 3) (choice Nat (Nonempty.intro Nat 0))` contains the axiom `choice`. Is it definitionally equal to a numeral?
:::
