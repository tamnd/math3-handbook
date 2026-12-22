---
title: Exercises
---

::: exercise exr:cic-which-rule {level=1}
In the environment of the chapter, write the derivation of each judgement by @def:cic-judgement, and name the rule at each node.

1. $\mathcal{E}; \cdot \vdash \mathrm{Nat.succ}\,\mathrm{Nat.zero} : \mathrm{Nat}$
2. $\mathcal{E}; \cdot \vdash \lambda x{:}\mathrm{Nat}.\,x : \mathrm{Nat} \to \mathrm{Nat}$
3. $\mathcal{E}; \cdot \vdash \Pi A{:}\mathrm{Prop}.\,A : \mathrm{Prop}$
:::

::: exercise exr:cic-delta-step {level=1}
The definition `double` is $\lambda (n : \mathrm{Nat}).\,\mathrm{Nat.add}\,n\,n$. Write its δ-step, and the steps that turn $\mathrm{double}\,1$ into its weak head normal form. Then finish the steps to the numeral $2$, and compare the names of the steps with the output of `cic -conv 'double 1' -with 2`.
:::

::: exercise exr:cic-is-nested {level=1}
For each declaration, say whether it is nested in the sense of @def:cic-nested, and if it is, whether it is admissible.

1. `inductive Tm | var : Nat → Tm | app : Tm → List Tm → Tm`
2. `inductive T | mk : (Nat → T) → T`
3. `inductive T | mk : List Nat → T → T`
4. `inductive T | mk : Option T → T`
5. `inductive T | mk : (List T → Nat) → T`
:::

::: exercise exr:cic-universe-check {level=1}
Which of these declarations satisfy condition 5 of @def:cic-inductive?

1. `inductive Box : Type 1 | mk : Type → Box`
2. `inductive P : Prop | mk : Type → P`
3. `inductive S : Type | mk : (α : Type) → α → S`
4. `inductive Wrap (α : Type 1) : Type 1 | mk : α → Wrap α`
:::

::: exercise exr:cic-even-odd {level=2}
Write `Even` and `Odd` of @sec:cic-inductives as one family `EO : Bool → Nat → Prop` with three constructors, as in @prop:cic-mutual with the index `n` kept. Define `Even n` as `EO true n` and `Odd n` as `EO false n`, prove `Even 2` with the constructors, and write the type of `EO.rec`. Which part of it gives the two motives of Lean's `Even.rec`?
:::

::: exercise exr:cic-rose-rec {level=2}
With the recursor `Rose.rec` that @sec:cic-inductives prints, define `size : Rose → Nat`, the number of nodes, with both motives equal to `fun _ => Nat`. Compute `size (Rose.node [Rose.node [], Rose.node []])` by ι-steps, and check the result in Lean by `rfl`.
:::

::: exercise exr:cic-four-reductions {level=2}
Show by hand that
$$ \mathcal{E}; \cdot \vdash \mathrm{Eq.refl}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ} : \mathrm{Eq}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ}\,(\lambda x{:}\mathrm{Nat}.\,\mathrm{Nat.add}\,x\,1), $$
and name each step of the conversion. Which of the four kinds of @def:cic-judgement does it use, and in which order does @alg:cic-defeq use them?
:::

::: exercise exr:cic-guard-fail {level=2}
Which of these fixpoints satisfy the guard condition of @def:cic-guard? For each one that does not, name the call that fails.

1. `fix half (n : nat) : nat := match n with O => O | S O => O | S (S k) => S (half k) end`
2. `fix f (n : nat) : nat := match n with O => O | S k => f (pred (S k)) end`
3. `fix g (n m : nat) {struct n} : nat := match n with O => m | S k => g k (S m) end`
4. `fix loop (n : nat) : nat := loop n`

Does the fixpoint of item 2 terminate on each input?
:::

::: exercise exr:cic-imax {level=2}
Find the sort of each type by the rule for Π in @def:cic-judgement.

1. $\Pi A{:}\mathrm{Type}.\,A \to A$
2. $\Pi P{:}\mathrm{Prop}.\,P \to P$
3. $\Pi n{:}\mathrm{Nat}.\,\mathrm{Eq}\,\mathrm{Nat}\,n\,n$
4. $\mathrm{Nat} \to \mathrm{Prop}$
5. $\Pi \alpha{:}\mathrm{Type}\,1.\,\alpha \to \mathrm{Prop}$

Which answers change if $\mathrm{imax}$ is replaced by $\max$?
:::

::: exercise exr:cic-lazy-delta {level=2}
Add the definition $\mathrm{quad} := \lambda (n : \mathrm{Nat}).\,\mathrm{double}\,(\mathrm{double}\,n)$ to the environment of the chapter. Give the heights of `Nat.add`, `double` and `quad`. Follow @alg:cic-defeq on $\mathrm{quad}\,1 \equiv \mathrm{double}\,(\mathrm{double}\,1)$ and on $\mathrm{double}\,(\mathrm{double}\,1) \equiv \mathrm{Nat.add}\,(\mathrm{double}\,1)\,(\mathrm{double}\,1)$, and write the steps. On $\mathrm{quad}\,1 \equiv 4$ the kernel takes 32 steps. Why can lazy δ-reduction save no step there?
:::

::: exercise exr:cic-compute {level=2 compute=true}
Run `cic -env`, which prints the environment of the chapter and the declarations it refuses. Compare each recursor with the output of `#print T.rec` in Lean 4.36.0 for the same declaration, and explain each difference.
:::

::: exercise exr:cic-lean {level=2 lean=true}
In Lean, run `#print Nat.rec` and `#check @Nat.add`, and read the motive, the minor premises and the two rules. Prove `Nat.add n 0 = n` by `rfl`. Then prove `Nat.add 0 n = n` with `Nat.rec`, and say why `rfl` does not work there.
:::

::: lean exr:cic-lean
:::

::: exercise exr:cic-vec-iota {level=3}
Check the ι case of the proof of @thm:cic-subject-reduction by hand for the recursor `Vec.rec.{1}` that `cic -env` prints, at the major premise `Vec.cons α a n v`. Write the type of each part, the type of the left side, the right side of the ι-step and its type, and the conversion that makes the two types equal.
:::

::: exercise exr:cic-defeq-ends {level=3}
Let $\mathcal{E}$ hold axioms and definitions only, and leave out η. Prove that @alg:cic-defeq ends on two terms $a$ and $b$ that are strongly normalizing. Use the relation $s \succ s'$ when $s \to s'$ or $s'$ is a proper part of $s$, which has no infinite descending chain from a strongly normalizing term.
:::

::: exercise exr:cic-nested-twice {level=3}
Let `T` have the one constructor `node : List (List T) → T`. Write the mutual declaration of `T'`, `L1` and `L2` that replaces `List T` by `L1` and `List (List T)` by `L2`. Define the maps $\varphi_1 : L1 \to \mathrm{List}\,T'$ and $\varphi_2 : L2 \to \mathrm{List}\,(\mathrm{List}\,T')$ and their inverses, and prove one of the four equations of @thm:cic-nested-reduction for them.
:::

::: exercise exr:cic-kernel-complete {level=3}
Let $\mathcal{E}$ hold `Nat` with its constructors and no definitions. Let the fragment be the terms built from variables, `Nat.zero`, `Nat.succ`, λ-terms $\lambda x{:}A.t$ and applications, where each type $A$ is built from `Nat` and $\to$. Prove that @alg:cic-kernel accepts each judgement $\mathcal{E}; \Gamma \vdash t : A$ that holds, with $t$ in the fragment and with $A$ and the types in $\Gamma$ built from `Nat` and $\to$. Why does the proof need more when $\mathrm{Nat.rec}.\{1\}$ is added?
:::

::: exercise exr:cic-coquand1990 {level=4 source=coquand1990}
Coquand and Paulin added inductive types to the calculus of constructions. Compare the two ways to have numbers. Let $N = \Pi X{:}*.\,X \to (X \to X) \to X$ in the calculus of constructions, with zero, successor and iteration. (1) Define the predecessor on $N$ with pairs, and count the steps it takes on the numeral $n$. Define it with `Nat.rec` and count the steps. (2) With `Nat` inductive and $\mathrm{Nat.rec}.\{1\}$, prove $\mathrm{Eq}\,\mathrm{Nat}\,0\,1 \to \mathrm{False}$. (3) Show that the calculus of constructions does not prove $\neg(\mathrm{Eq}\,N\,0\,1)$, with Leibniz equality, by a model in which each type of sort $*$ has at most one element.
:::

::: exercise exr:cic-werner1994 {level=4 source=werner1994}
@thm:cic-sn allows recursors into $\square$ only for inductive types whose constructors take no argument of a type in $\square$. Let `U : Prop` have the one constructor `mk : Prop → U`. (1) Suppose that `U` has a recursor into `Type`. Define $\mathrm{El} : U \to \mathrm{Prop}$ with $\mathrm{El}\,(\mathrm{mk}\,A) \equiv A$. (2) In a theory where two proofs of a proposition are equal by definition, as in Lean, derive a term of type `False` with the conversion rule. (3) Which condition of @thm:cic-sn excludes `U`, and which motive does Lean give `U.rec`?
:::
