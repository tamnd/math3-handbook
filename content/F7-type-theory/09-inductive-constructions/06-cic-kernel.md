---
title: "A small kernel"
---

The Go package `examples/F7/cic` checks the calculus of @def:cic-judgement with numbers for the universe levels. It takes the terms and the parser of `examples/F7/dept`, adds constants, and reads inductive declarations with the parser of `examples/F7/indt`, whose test of strict positivity it uses. It writes the recursors with all their arguments explicit, as the kernel of Lean does. @fig:cic-kernel shows the flow of data.

::: figure fig:cic-kernel {fig=f7-cic-kernel width=1.0}
The data flow of the kernel. A declaration is parsed and checked against @def:cic-inductive, and then its type former, constructors and recursor enter the environment. A definition is checked and enters with its height. A judgement $t : A$ is checked by inference, which calls weak head normalization and the conversion test, and both of these read the environment.
:::

::: algorithm alg:cic-kernel (A kernel for the calculus) {lean="none: the kernel in Lean covers only a fragment with simple types, without sorts, Π-types and the test of conversion by weak head normal form, so the algorithm of the book is not written in Lean yet"}
Input: a well-formed environment $\mathcal{E}$, a context $\Gamma$ and a term $t$. Output: a type of $t$, or the first rule that fails, with each judgement printed.

1. If $t = \mathrm{Sort}\,u$, return $\mathrm{Sort}\,(u+1)$.
2. If $t$ is a variable of $\Gamma$, return its type. If $t$ is a constant of $\mathcal{E}$, print and return its type; a recursor $T.\mathrm{rec}.\{u\}$ gets the type of @def:cic-inductive with the motive into $\mathrm{Sort}\,u$.
3. If $t = \Pi x{:}A.B$, find the levels $u$ of $A$ and $v$ of $B$, with $x : A$ added, and return $\mathrm{Sort}\,(\mathrm{imax}(u, v))$.
4. If $t = \lambda x{:}A.b$, check that $A$ has a sort, infer the type $B$ of $b$ with $x : A$ added, and return $\Pi x{:}A.B$.
5. If $t = f\,a$, reduce the type of $f$ by @alg:cic-whnf to $\Pi x{:}A.B$, infer the type $A'$ of $a$, test $A' \equiv A$ by @alg:cic-defeq, and return $B[x := a]$.

To check $t : A$, find that $A$ has a sort, infer a type of $t$, and test that it is convertible with $A$. To add a declaration, test the five conditions of @def:cic-inductive in order. To add a definition $c : A := d$, check $d : A$ and give $c$ the height one more than the greatest height of a definition in $d$.
:::

Step 5 is the only place where the kernel compares types, in the region `cic-infer-app` of `kernel.go`.

::: algorithm alg:cic-whnf (Weak head normal form)
Input: a term $t$. Output: a term $t'$ with $t \twoheadrightarrow t'$ whose head is not a redex, and the list of steps.

1. Split $t$ into its head $h$ and arguments $a_1, \dots, a_n$.
2. If $h$ is a λ-term and $n \ge 1$, take a β-step and go to 1.
3. If $h$ is a definition, unfold it by a δ-step and go to 1. In the variant without δ at the head, used by @alg:cic-defeq, skip this step.
4. If $h$ is $T.\mathrm{rec}$ with enough arguments, put the major premise in weak head normal form. If it is a constructor $c_j$ of $T$ applied to all its arguments, take the ι-step of @def:indt-recursor and go to 1.
5. Otherwise return $t$.
:::

::: lean alg:cic-whnf
:::

::: algorithm alg:cic-defeq (Conversion with the steps printed) {lean="none: only the answer yes is proved correct; that the answer no means the terms are not convertible needs confluence, which is not yet in Lean"}
Input: two terms $a$ and $b$. Output: whether $a \equiv b$, and the list of steps used.

1. If $a$ and $b$ are equal up to the names of bound variables, return yes.
2. Put both in weak head normal form without δ at the head.
3. If both heads are definitions, unfold the one of greater height, or both if the heights are equal. If the heads are the same definition, first compare the arguments one by one, and unfold only if this fails. If only one head is a definition, unfold it. Go to 2.
4. Compare the parts: two sorts by their levels, two Π-types or two λ-terms by their domains and bodies, two applications with the same variable or constant at the head by their arguments. If one side is a λ-term $\lambda x{:}A.c$ and the other a term $f$ that is not, compare $c$ with $f\,x$; this is η. Otherwise answer no.
:::

Unfolding the greater height first is the lazy δ-reduction of Lean. For `double 2 ≡ Nat.add 2 2`, where `double n` is defined as `Nat.add n n`, the kernel unfolds `double`, takes one β-step, and the two sides are then equal. It prints the steps `δ double, β` and never unfolds `Nat.add`. The function `Conv` in the region `cic-conv` of `defeq.go` runs these steps.

The environment of the chapter holds `Nat`, `Bool`, `Eq`, `List`, `Vec`, `TF`, the definition `Nat.add` of @eq:cic-add and `double`. For `Nat` the kernel prints

```text
inductive Nat : Type
  constructor Nat.zero : Nat
  constructor Nat.succ : Nat → Nat
  recursor Nat.rec.{1} : Π(motive : Nat → Type). motive 0 → (Π(n : Nat). motive n → motive (Nat.succ n)) → Π(t : Nat). motive t
```

where a numeral $k$ stands for `Nat.succ` applied $k$ times to `Nat.zero`. With the implicit arguments made explicit and `Sort u` in place of `Type`, the type of `Nat.rec` is the one that `#print Nat.rec` gives in Lean 4.36.0, which lists also the two ι-rules.

::: proposition prop:cic-nat-add (n + 0 = n by conversion)
In the environment of the chapter, $\lambda (n : \mathrm{Nat}).\,\mathrm{Eq.refl}\,\mathrm{Nat}\,n : \Pi (n : \mathrm{Nat}).\,\mathrm{Eq}\,\mathrm{Nat}\,(\mathrm{Nat.add}\,n\,0)\,n$, and the kernel accepts it with the trace below. The kernel refuses the judgement with $\mathrm{Nat.add}\,0\,n$ in place of $\mathrm{Nat.add}\,n\,0$.
:::

::: proof
The kernel prints, from the innermost judgement out,

```text
      Eq.refl : Π(α : Type). Π(x : α). Eq α x x
      Nat : Type
    Eq.refl Nat : Π(x : Nat). Eq Nat x x
  Eq.refl Nat n : Eq Nat n n
λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat n n
Π(n : Nat). Eq Nat n n ≡ Π(n : Nat). Eq Nat (Nat.add n 0) n by δ Nat.add, β, β, ι Nat.rec
⊢ λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat (Nat.add n 0) n
```

Each line is a rule of @def:cic-judgement: const twice, app twice, λ, and the conversion rule at the end, with the steps that justify $\mathrm{Nat.add}\,n\,0 \equiv n$. For the second judgement, the type inferred is the same, and the conversion test reaches $\mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,0\,(\lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih})\,n$ against $n$. The first is a recursor whose major premise is the variable $n$, so both are weak head normal forms, with different heads, and the test answers no.
:::

::: lean prop:cic-nat-add
:::

@fig:cic-trace draws the trace as a tree. Without η, the two terms are distinct normal forms, so by part 1 of @thm:cic-confluence they are not convertible, and the second judgement does not hold. The kernel stops with the message `Π(n : Nat). Eq Nat n n ≢ Π(n : Nat). Eq Nat (Nat.add 0 n) n`. The proposition still holds, by induction: a term with $\mathrm{Nat.rec}.\{0\}$ and `Eq.rec` proves it, and the kernel accepts it in 65 lines of trace. In Lean, `example (n : Nat) : n + 0 = n := rfl` is accepted, and the same with `0 + n` fails with a type mismatch.

::: figure fig:cic-trace {fig=f7-cic-trace width=1.0}
The trace of the kernel on $n + 0 = n$. The tree of the judgements, read from the leaves up: two constants, two applications and a λ. At the root, the conversion rule changes the type, with the steps δ, β, β and ι of the conversion test.
:::

::: proposition prop:cic-kernel-sound (The kernel is sound) {lean="none: soundness is proved in Lean only for the kernel of a fragment with simple types, and the kernel of the full calculus is not in Lean yet"}
If the kernel accepts the declarations of an environment $\mathcal{E}$ and then accepts $t : A$, then $\mathcal{E}$ is well formed and $\mathcal{E}; \cdot \vdash t : A$.
:::

::: proof
First, each step that @alg:cic-whnf takes is a step of $\to$. Each answer yes of @alg:cic-defeq comes from equality up to bound names, from steps of $\to$, from congruence on the parts, or from η. So $a \equiv b$ whenever the test says yes. Next, by induction on the calls of @alg:cic-kernel, a type $B$ returned for $t$ in $\Gamma$ gives $\mathcal{E}; \Gamma \vdash t : B$. The contexts that arise are well formed, since a binding $x : A$ is added only after $A$ has a sort. Steps 1 to 3 are the rules for sorts, variables, constants and Π. In step 4 the type $B$ of the body is a sort or has a sort, by the typing of types, so $\Pi x{:}A.B$ has a sort and the rule for λ applies. In step 5 the type of $f$ converts to $\Pi x{:}A.B$, and the type of $a$ converts to $A$. The Π-type has a sort by subject reduction, and two uses of the conversion rule and the rule for application give $f\,a : B[x := a]$. A check of $t : A$ adds one more use of the conversion rule, with the sort of $A$ found first. For the environment, each definition is checked before it enters. Each declaration is accepted only when its former and constructors have sorts, when strict positivity holds with uniform parameters, as `indt.Positive` tests, and when the levels satisfy condition 5, so it is admissible.
:::

The converse is completeness: the kernel accepts every judgement that holds. It needs normalization, so that each call ends, and it fails for Lean, as @sec:cic-limits shows.

::: check chk:cic-kernel
1. Which steps does the kernel print for `double 2 ≡ 4`?
2. Why does the kernel compare the arguments before unfolding, when both heads are the same definition?
:::
