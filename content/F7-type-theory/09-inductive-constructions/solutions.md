---
title: Solutions
---

## Check yourself

::: answer chk:cic-rules
1. $\mathrm{Prop}$ has the type $\mathrm{Sort}\,1$ and $A : \mathrm{Prop}$ has the sort $\mathrm{Sort}\,0$, so $\Pi A{:}\mathrm{Prop}.\,A$ has the sort $\mathrm{Sort}\,(\mathrm{imax}(1, 0)) = \mathrm{Prop}$. $\mathrm{Type}$ has the type $\mathrm{Sort}\,2$ and $A : \mathrm{Type}$ has the sort $\mathrm{Sort}\,1$, so $\Pi A{:}\mathrm{Type}.\,A$ has the sort $\mathrm{Sort}\,(\mathrm{imax}(2, 1)) = \mathrm{Type}\,1$.
2. A δ-step unfolds $\mathrm{add}$, two β-steps give $\mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,2\,(\lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih})\,0$, and one ι-step gives $2$.
:::

::: answer chk:cic-inductives
1. Yes. $W\,\alpha : \mathrm{Type}\,1 = \mathrm{Sort}\,2$, so $\ell = 2$. The argument type $\alpha \to \mathrm{Type}$ has the sort $\mathrm{Sort}\,(\mathrm{imax}(1, 2)) = \mathrm{Sort}\,2$, and $2 \le 2$, so condition 5 holds. The other conditions hold since $W$ does not occur in the argument.
2. `RoseList.nil : RoseList` and `RoseList.cons : Rose → RoseList → RoseList`, the constructors of `List` with the parameter set to `Rose` and `List Rose` replaced by `RoseList`.
:::

::: answer chk:cic-kernel
1. `δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec, β, β, ι Nat.rec`. One δ-step and one β-step give `Nat.add 2 2`. Since `4` is a constructor, the kernel unfolds `Nat.add`, and three rounds of β, β and ι take the recursor through $2 = \mathrm{Nat.succ}\,(\mathrm{Nat.succ}\,0)$, the last ι-step at the inner comparison of the arguments.
2. Convertible arguments make the two sides convertible with no unfolding, and this test is often much shorter than the computation. If it fails, the kernel still unfolds, so no answer is lost.
:::

## Solutions

::: solution exr:cic-which-rule
1. The rule const gives $\mathrm{Nat.succ} : \mathrm{Nat} \to \mathrm{Nat}$ and $\mathrm{Nat.zero} : \mathrm{Nat}$, and the rule app at the root gives $\mathrm{Nat.succ}\,\mathrm{Nat.zero} : \mathrm{Nat}$.
2. The rule var gives $x : \mathrm{Nat}$ in the context $x : \mathrm{Nat}$. For the second premise of λ, the rule Π applied to const for `Nat` twice, with the level $\mathrm{imax}(1, 1) = 1$, gives $\mathrm{Nat} \to \mathrm{Nat} : \mathrm{Type}$. The rule λ at the root gives $\lambda x{:}\mathrm{Nat}.\,x : \mathrm{Nat} \to \mathrm{Nat}$.
3. The rule sort gives $\mathrm{Prop} : \mathrm{Sort}\,1$, and the rule var gives $A : \mathrm{Prop}$ in the context $A : \mathrm{Prop}$. The rule Π at the root gives the level $\mathrm{imax}(1, 0) = 0$, so the type is $\mathrm{Prop}$.
:::

::: solution exr:cic-delta-step
The δ-step is $\mathrm{double} \to_\delta \lambda (n : \mathrm{Nat}).\,\mathrm{Nat.add}\,n\,n$. Then $\mathrm{double}\,1$ goes by δ and β to $\mathrm{Nat.add}\,1\,1$, by δ and two β-steps to $\mathrm{Nat.rec}\,M\,1\,S\,1$ with $M = \lambda \_.\,\mathrm{Nat}$ and $S = \lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih}$, by one ι-step to $S\,0\,(\mathrm{Nat.rec}\,M\,1\,S\,0)$, and by two β-steps to
$$ \mathrm{Nat.succ}\,(\mathrm{Nat.rec}\,M\,1\,S\,0), $$
a weak head normal form, since its head is a constructor. One more ι-step inside gives $\mathrm{Nat.succ}\,1 = 2$. `cic -conv 'double 1' -with 2` prints `true` and the steps `δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec`: the test compares $\mathrm{Nat.succ}\,(\ldots)$ with $\mathrm{Nat.succ}\,1$ by their arguments, and the last step reduces the argument.
:::

::: solution exr:cic-is-nested
1. Nested, since `List Tm` has `Tm` as the parameter of `List`. It is admissible: the translation replaces `List Tm` by a type with the constructors `nil` and `cons : Tm → L → L`, and the two types are strictly positive.
2. Not nested. It is a plain declaration, and `T` is strictly positive in `Nat → T`.
3. Not nested, since `List Nat` does not contain `T`. It is a plain declaration.
4. Nested, with `Option T`. It is admissible, since `Option` uses its parameter only in the argument of `some`.
5. Nested by @def:cic-nested, since the argument type contains `List T`. It is not admissible: after the translation, `mk` has the argument `L → Nat`, where `L` occurs to the left of an arrow, so the mutual declaration fails condition 4.
:::

::: solution exr:cic-universe-check
1. Yes. $\mathrm{Box} : \mathrm{Type}\,1 = \mathrm{Sort}\,2$, and the argument type `Type` has the sort $\mathrm{Sort}\,2$.
2. Yes. $P$ is in `Prop`, where condition 5 does not apply. Then `P.rec` has a motive into `Prop` only.
3. No. $S : \mathrm{Type} = \mathrm{Sort}\,1$, and the argument type `Type` of $\alpha$ has the sort $\mathrm{Sort}\,2$. The second argument, of type $\alpha$, has the sort $\mathrm{Sort}\,1$ and is not the problem.
4. Yes. The parameter is not checked, and the argument type $\alpha$ has the sort $\mathrm{Type}\,1 = \mathrm{Sort}\,2 \le 2$.
:::

::: solution exr:cic-even-odd
In Lean 4.36.0:

```lean
inductive EO : Bool → Nat → Prop
  | zero : EO true 0
  | esucc : (n : Nat) → EO false n → EO true (n + 1)
  | osucc : (n : Nat) → EO true n → EO false (n + 1)

def Ev (n : Nat) : Prop := EO true n
def Od (n : Nat) : Prop := EO false n
example : Ev 2 := EO.esucc 1 (EO.osucc 0 EO.zero)
```

`#check @EO.rec` prints

```text
@EO.rec : ∀ {motive : (a : Bool) → (a_1 : Nat) → EO a a_1 → Prop},
  motive true 0 EO.zero →
    (∀ (n : Nat) (a : EO false n), motive false n a → motive true (n + 1) ⋯) →
      (∀ (n : Nat) (a : EO true n), motive true n a → motive false (n + 1) ⋯) →
        ∀ {a : Bool} {a_1 : Nat} (t : EO a a_1), motive a a_1 t
```

The one motive takes the Boolean index first. Its value at `true` is `motive_1` of `Even.rec`, and its value at `false` is `motive_2`. As in the proof of @prop:cic-mutual, the motive of the recursor of the family `EO` is defined from the two by `Bool.rec` on the first index.
:::

::: solution exr:cic-rose-rec
With the minor premises in the order that Lean prints them:

```lean
noncomputable def Rose.size : Rose → Nat :=
  @Rose.rec (fun _ => Nat) (fun _ => Nat) (fun _ s => s + 1) 0 (fun _ _ a b => a + b)

example : Rose.size (Rose.node [Rose.node [], Rose.node []]) = 3 := rfl
```

Write $R_1$ for the recursor at `Rose` and $R_2$ for its companion at `List Rose`. Then $R_1\,(\mathrm{node}\,l) \to_\iota R_2\,l + 1$, $R_2\,[\,] \to_\iota 0$ and $R_2\,(h :: t) \to_\iota R_1\,h + R_2\,t$. So $R_1\,(\mathrm{node}\,[\,]) \to 0 + 1 = 1$, and
$$ R_1\,(\mathrm{node}\,[a, b]) \to R_2\,[a, b] + 1 \to R_1\,a + R_2\,[b] + 1 \to 1 + (1 + 0) + 1 = 3. $$
Lean 4.36.0 accepts the proof by `rfl`. The definition is `noncomputable` since the compiler of Lean does not compile recursors.
:::

::: solution exr:cic-four-reductions
The rules const and app give $\mathrm{Eq.refl}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ} : \mathrm{Eq}\,(\mathrm{Nat} \to \mathrm{Nat})\,\mathrm{Nat.succ}\,\mathrm{Nat.succ}$. The conversion rule changes the last argument. Write $M$ and $S$ as in @exr:cic-delta-step. Then:

1. η: $\mathrm{Nat.succ} \equiv \lambda x{:}\mathrm{Nat}.\,\mathrm{Nat.succ}\,x$, so it is enough to show $\mathrm{Nat.succ}\,x \equiv \mathrm{Nat.add}\,x\,1$ for a variable $x$;
2. δ: $\mathrm{Nat.add}\,x\,1 \to_\delta (\lambda (n\,m : \mathrm{Nat}).\,\ldots)\,x\,1$;
3. β, β: the result is $\mathrm{Nat.rec}\,M\,x\,S\,1$;
4. ι: $\mathrm{Nat.rec}\,M\,x\,S\,(\mathrm{Nat.succ}\,0) \to_\iota S\,0\,(\mathrm{Nat.rec}\,M\,x\,S\,0)$;
5. β, β: the result is $\mathrm{Nat.succ}\,(\mathrm{Nat.rec}\,M\,x\,S\,0)$;
6. ι, on the argument: $\mathrm{Nat.rec}\,M\,x\,S\,0 \to_\iota x$.

All four kinds occur. @alg:cic-defeq uses η first, when it meets a λ-term against `Nat.succ`, then unfolds `Nat.add` and computes. The kernel prints `η, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec`.
:::

::: solution exr:cic-guard-fail
1. It passes. The pattern `S (S k)` is a `match` on `n` and then a `match` on its part, and `k` is bound to the recursive argument of the second, so it is structurally smaller than `n`.
2. It fails: the argument `pred (S k)` of the call is an application of `pred`, not a variable bound in a branch. Yet $\mathrm{pred}\,(S\,k) \twoheadrightarrow k$, and `f n` ends on each input, after $n$ calls, with the value 0. The guard of @def:cic-guard is a test on the syntax, so it refuses this fixpoint, and it accepts the same function written with `f k`.
3. It passes. The recursive argument is the first, by `{struct n}`, and the call `g k (S m)` has `k`, bound in the branch `S k` of the `match` on `n`. The second argument may grow.
4. It fails: the argument of the call is `n` itself, not a part of it. The fixpoint would not end.
:::

::: solution exr:cic-imax
1. $\mathrm{Type} : \mathrm{Sort}\,2$, and $A \to A : \mathrm{Sort}\,(\mathrm{imax}(1, 1)) = \mathrm{Sort}\,1$, so the sort is $\mathrm{Sort}\,(\mathrm{imax}(2, 1)) = \mathrm{Type}\,1$.
2. $\mathrm{Prop} : \mathrm{Sort}\,1$, and $P \to P : \mathrm{Sort}\,(\mathrm{imax}(0, 0)) = \mathrm{Prop}$, so the sort is $\mathrm{Sort}\,(\mathrm{imax}(1, 0)) = \mathrm{Prop}$.
3. $\mathrm{Nat} : \mathrm{Sort}\,1$ and the body is a proposition, so the sort is $\mathrm{Sort}\,(\mathrm{imax}(1, 0)) = \mathrm{Prop}$.
4. $\mathrm{Nat} : \mathrm{Sort}\,1$ and $\mathrm{Prop} : \mathrm{Sort}\,1$, so the sort is $\mathrm{Sort}\,1 = \mathrm{Type}$.
5. $\mathrm{Type}\,1 : \mathrm{Sort}\,3$, and $\alpha \to \mathrm{Prop} : \mathrm{Sort}\,(\mathrm{imax}(2, 1)) = \mathrm{Sort}\,2$, so the sort is $\mathrm{Sort}\,3 = \mathrm{Type}\,2$.

With $\max$, items 2 and 3 change: they get the sort $\mathrm{Sort}\,1 = \mathrm{Type}$, and `Prop` is no longer impredicative. Items 1, 4 and 5 have a body of a level above 0, where $\mathrm{imax}$ and $\max$ agree.
:::

::: solution exr:cic-lazy-delta
`Nat.add` has the height 1, `double` the height 2, since its value uses `Nat.add`, and `quad` the height 3. On $\mathrm{quad}\,1 \equiv \mathrm{double}\,(\mathrm{double}\,1)$ the heads are different definitions, and `quad` is higher. The kernel unfolds it and takes one β-step, and the two sides are then equal. The steps are `δ quad, β`. On $\mathrm{double}\,(\mathrm{double}\,1) \equiv \mathrm{Nat.add}\,(\mathrm{double}\,1)\,(\mathrm{double}\,1)$, the kernel unfolds `double` at the head of the left side, of height 2, and takes one β-step, which gives the right side: `δ double, β`. The kernel of the chapter, with `quad` added, prints these steps.

On $\mathrm{quad}\,1 \equiv 4$ the right side is a constructor, so the kernel must compute the left side, and there are no two applications of one definition to compare.
:::

::: solution exr:cic-compute
Declare `Vec` and `TF` in Lean with the constructors of the chapter. Lean 4.36.0 prints the recursors of `cic -env` up to these points:

1. Lean has a universe variable, `Nat.rec.{u}` with the motive into `Sort u`, where the kernel of the chapter prints one level, `Nat.rec.{1}` with the motive into `Type`. `List` takes `α : Type u` in Lean.
2. Lean makes the parameters, the motive and the indices implicit, and names each minor premise after its constructor, as `(zero : motive Nat.zero)`.
3. Lean prints `Nat.zero` and `n.succ` where the kernel prints `0` and `Nat.succ n`, and `[]` for `List.nil α`.
4. Lean's `Eq.rec.{u, u_1}` takes `α : Sort u_1`, and its motive lands in `Sort u`: `Eq` eliminates into every sort, and `#print` says that it supports K-like reduction. The kernel of the chapter gives `Eq.rec` a motive into `Prop` only.

Of the refused declarations, Lean refuses `D` with the message that `D.lam` has a non-positive occurrence, `Big` with the universe message of @sec:cic-inductives, and `V` because the parameter `α` is not fixed. It accepts `Rose`, by the translation of @thm:cic-nested-reduction.
:::

::: solution exr:cic-lean
`#print Nat.rec` gives `recursor Nat.rec.{u} {motive : Nat → Sort u} (zero : motive Nat.zero) (succ : (n : Nat) → motive n → motive n.succ) (t : Nat) : motive t`, with the rules `Nat.rec zero succ Nat.zero ==> zero` and `Nat.rec zero succ n.succ ==> succ n (Nat.rec zero succ n)`. `#check @Nat.add` gives `Nat.add : Nat → Nat → Nat`.

```lean
example (n : Nat) : Nat.add n 0 = n := rfl

theorem zero_add2 (n : Nat) : Nat.add 0 n = n :=
  Nat.rec (motive := fun m => Nat.add 0 m = m) rfl (fun _ ih => congrArg Nat.succ ih) n
```

`Nat.add` recurses on its second argument. With `0` there, the recursor meets a constructor and computes, so both sides reduce to `n`. With the variable `n` there, the recursor is stuck, as in @prop:cic-nat-add, and the two sides are different normal forms. The case for `Nat.succ k` holds since `Nat.add 0 (Nat.succ k)` reduces to `Nat.succ (Nat.add 0 k)`.
:::

::: solution exr:cic-vec-iota
Write $M$ for the motive, of type $\Pi (a : \mathrm{Nat}).\,\mathrm{Vec}\,\alpha\,a \to \mathrm{Type}$, $z : M\,0\,(\mathrm{Vec.nil}\,\alpha)$, and
$$ s : \Pi (a : \alpha).\,\Pi (n : \mathrm{Nat}).\,\Pi (v : \mathrm{Vec}\,\alpha\,n).\,M\,n\,v \to M\,(\mathrm{Nat.succ}\,n)\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v). $$
Let $i : \mathrm{Nat}$ be the index argument, and let $\mathrm{Vec.cons}\,\alpha\,a\,n\,v : \mathrm{Vec}\,\alpha\,i$. Generation gives $\mathrm{Vec}\,\alpha\,(\mathrm{Nat.succ}\,n) \equiv \mathrm{Vec}\,\alpha\,i$, so $i \equiv \mathrm{Nat.succ}\,n$ by part 1 of @thm:cic-confluence. The left side $\mathrm{Vec.rec}\,\alpha\,M\,z\,s\,i\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v)$ has the type $M\,i\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v)$. The ι-step gives
$$ s\,a\,n\,v\,(\mathrm{Vec.rec}\,\alpha\,M\,z\,s\,n\,v). $$
Here $\mathrm{Vec.rec}\,\alpha\,M\,z\,s\,n\,v : M\,n\,v$, which is the type of the fourth argument of $s$, so the right side has the type $M\,(\mathrm{Nat.succ}\,n)\,(\mathrm{Vec.cons}\,\alpha\,a\,n\,v)$. Since $i \equiv \mathrm{Nat.succ}\,n$, congruence makes it convertible with the type of the left side.
:::

::: solution exr:cic-defeq-ends
Let $\succ^+$ be the transitive closure of $\succ$, and order the pairs by $(a, b) > (a', b')$ when $a \succ^+ a'$ or $a = a'$, and $b \succ^+ b'$ or $b = b'$, and the pairs differ. Since $a$ and $b$ are strongly normalizing, so are their reducts and parts, and a descending chain from $(a, b)$ gives a descending chain from $a$ or from $b$, so it is finite. We show that each call of @alg:cic-defeq on $(a, b)$ makes finitely many calls and loops, each on a smaller pair, which proves by induction on this order that the call ends.

Step 2 ends, since it takes steps of $\to$ from a strongly normalizing term. Each pass of step 3 that unfolds replaces $a$, or $b$, or both, by a term reached in one or more steps of $\to$, which is smaller. When the heads are the same definition, the test of the arguments calls the algorithm on pairs of proper parts of $a$ and $b$, which are smaller, and there are finitely many. Step 4 compares parts of the weak head normal forms $a^*$ and $b^*$, with $a \twoheadrightarrow a^*$ and $b \twoheadrightarrow b^*$. A part of $a^*$ is smaller than $a$, since $a \twoheadrightarrow a^*$ and then one proper part follows. The bodies of λ-terms and Π-types are compared after a renaming of the bound variable, which keeps strong normalization and the order. With no η, no other call arises.
:::

::: solution exr:cic-nested-twice
The mutual declaration is
```text
T'  | node' : L2 → T'
L1  | nil1 : L1 | cons1 : T' → L1 → L1
L2  | nil2 : L2 | cons2 : L1 → L2 → L2
```
and the three types occur in each other, so they form one mutual block. Define $\varphi_1$ and $\varphi_2$ with the mutual recursor, and the inverses with `List.rec`:
$$ \varphi_1\,\mathrm{nil1} = [\,], \quad \varphi_1\,(\mathrm{cons1}\,t\,l) = t :: \varphi_1\,l, \qquad \varphi_2\,\mathrm{nil2} = [\,], \quad \varphi_2\,(\mathrm{cons2}\,l\,r) = \varphi_1\,l :: \varphi_2\,r, $$
$$ \psi_1\,[\,] = \mathrm{nil1}, \quad \psi_1\,(t :: l) = \mathrm{cons1}\,t\,(\psi_1\,l), \qquad \psi_2\,[\,] = \mathrm{nil2}, \quad \psi_2\,(l :: r) = \mathrm{cons2}\,(\psi_1\,l)\,(\psi_2\,r). $$
For $\psi_2\,(\varphi_2\,x) = x$, use the mutual recursor into `Prop` with the motives $\lambda l.\,\psi_1\,(\varphi_1\,l) = l$ at `L1`, $\lambda r.\,\psi_2\,(\varphi_2\,r) = r$ at `L2`, and the true proposition at `T'`. The cases `nil1` and `nil2` hold by conversion. In the case `cons1 t l`, ι-steps give $\psi_1\,(\varphi_1\,(\mathrm{cons1}\,t\,l)) \equiv \mathrm{cons1}\,t\,(\psi_1\,(\varphi_1\,l))$, and the hypothesis at $l$ gives $\mathrm{cons1}\,t\,l$. In the case `cons2 l r`, $\psi_2\,(\varphi_2\,(\mathrm{cons2}\,l\,r)) \equiv \mathrm{cons2}\,(\psi_1\,(\varphi_1\,l))\,(\psi_2\,(\varphi_2\,r))$, and the hypotheses at $l$ and at $r$ give $\mathrm{cons2}\,l\,r$. The equation at `L2` needs the one at `L1`, which is why the two levels of nesting are proved together. Then `node : List (List T') → T'` is `node'` after $\psi_2$.
:::

::: solution exr:cic-kernel-complete
Call the types built from `Nat` and $\to$ simple. A simple type has no redex and no constant other than `Nat`. So by part 1 of @thm:cic-confluence two simple types are convertible exactly when they are equal, and step 1 of @alg:cic-defeq answers yes on them. Let $\Gamma$ give simple types to its variables.

We show by induction on $t$ that if $t$ has a type in $\Gamma$, then the kernel returns a simple type $A'$ with $\mathcal{E}; \Gamma \vdash t : A'$. A variable gets its type in $\Gamma$, `Nat.zero` gets `Nat`, and `Nat.succ` gets $\mathrm{Nat} \to \mathrm{Nat}$. For $\lambda x{:}A_0.b$, the kernel finds the sort of $A_0$ by const and Π, and a simple type $B$ of $b$ by the induction hypothesis, and returns $\Pi x{:}A_0.B$, which is $A_0 \to B$ since $B$ has no variable. For $f\,a$, the induction hypothesis gives simple types $T_f$ of $f$ and $A_2$ of $a$. Generation gives a Π-type $\Pi x{:}A_1.B_1$ of $f$ with $a : A_1$. By @prop:cic-unique-type, $T_f \equiv \Pi x{:}A_1.B_1$, so $T_f$ is an arrow $A_3 \to B_3$, with $A_3 \equiv A_1$ by Π-injectivity. Then $A_2 \equiv A_1 \equiv A_3$, so $A_2 = A_3$, and the test at step 5 answers yes at step 1 of @alg:cic-defeq. The kernel returns $B_3$. Each call is on a proper part, so the kernel ends. Last, if $\mathcal{E}; \Gamma \vdash t : A$ with $A$ simple, then $A \equiv A'$ by @prop:cic-unique-type, so $A = A'$, and the final test answers yes at step 1.

With $\mathrm{Nat.rec}.\{1\}$, the types that arise contain the motive applied to terms, such as $(\lambda \_.\,\mathrm{Nat})\,n$, so they are no longer normal, and the conversion test must compute. The proof then needs that @alg:cic-whnf and @alg:cic-defeq end on these types, which follows from the normalization of System T (@thm:indt-system-t-sn) when the motive is constant.
:::

::: solution exr:cic-coquand1990
(1) Let $0 = \lambda X\,z\,s.\,z$ and $S = \lambda n\,X\,z\,s.\,s\,(n\,X\,z\,s)$. With pairs $A \times A$ coded in $*$, iterate $\lambda \langle x, y \rangle.\,\langle y, S\,y \rangle$ from $\langle 0, 0 \rangle$, and take the first part: $\mathrm{pred}\,n = \pi_1\,(n\,(N \times N)\,\langle 0, 0 \rangle\,(\lambda p.\,\langle \pi_2\,p, S\,(\pi_2\,p) \rangle))$. On the numeral $n$ the step function is applied $n$ times, and leftmost reduction contracts each of these $n$ redexes, so it takes at least $n$ β-steps. With `Nat.rec`, $\mathrm{pred} = \mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,0\,(\lambda k\,\_.\,k)$, and $\mathrm{pred}\,(\mathrm{Nat.succ}\,k)$ takes one ι-step and two β-steps, whatever $k$ is.

(2) Let $P = \mathrm{Nat.rec}.\{1\}\,(\lambda \_.\,\mathrm{Prop})\,\mathrm{True}\,(\lambda \_\,\_.\,\mathrm{False})$, so that $P\,0 \equiv \mathrm{True}$ and $P\,1 \equiv \mathrm{False}$ by ι-steps. From $h : \mathrm{Eq}\,\mathrm{Nat}\,0\,1$, `Eq.rec` with the motive $\lambda m\,\_.\,P\,m$ sends the proof of `True` to a proof of $P\,1 \equiv \mathrm{False}$. In Lean 4.36.0:

```lean
theorem zero_ne_one2 : (0 : Nat) = 1 → False := fun h =>
  @Eq.rec Nat 0 (fun m _ => Nat.rec (motive := fun _ => Prop) True (fun _ _ => False) m) True.intro 1 h
```

The motive $\lambda \_.\,\mathrm{Prop}$ of $P$ lands in `Type`. This is the large elimination.

(3) Interpret $*$ as the set $\{\emptyset, \{\emptyset\}\}$ and a type $A : *$ as one of these two sets. Interpret each term whose type $A$ is in $*$ as $\emptyset$, the one element of $\{\emptyset\}$, and $\square$ and the types of $\square$ as sets of sets in the usual way. Then $\Pi x{:}A.B$ with $B : *$ is $\{\emptyset\}$ when $B$ is $\{\emptyset\}$ for every $x$ and $\emptyset$ otherwise. The rules are sound for this model, and a model of this kind, in which proofs carry no information, proves the consistency of the calculus of constructions. Here $N : *$ is inhabited, so both $0$ and $1$ are $\emptyset$, and $\mathrm{Eq}\,N\,0\,1 = \Pi P{:}N \to *.\,P\,0 \to P\,1$ is $\{\emptyset\}$. So $\neg(\mathrm{Eq}\,N\,0\,1)$ is the empty set, and no closed term has this type. The inductive `Nat` lives in `Type`, outside $*$, and its large elimination breaks the model.
:::

::: solution exr:cic-werner1994
(1) Let $\mathrm{El} = \mathrm{U.rec}\,(\lambda \_.\,\mathrm{Prop})\,(\lambda A.\,A)$. The motive $\lambda \_.\,\mathrm{Prop}$ has the type $U \to \mathrm{Type}$, and the ι-rule gives $\mathrm{El}\,(\mathrm{mk}\,A) \to_\iota (\lambda A.\,A)\,A \to_\beta A$.

(2) The terms $\mathrm{mk}\,\mathrm{True}$ and $\mathrm{mk}\,\mathrm{False}$ are proofs of the proposition `U`, so they are equal by definition, and by congruence
$$ \mathrm{True} \equiv \mathrm{El}\,(\mathrm{mk}\,\mathrm{True}) \equiv \mathrm{El}\,(\mathrm{mk}\,\mathrm{False}) \equiv \mathrm{False}. $$
The conversion rule then gives $\mathrm{True.intro} : \mathrm{False}$.

(3) The constructor `mk` takes an argument of type `Prop`, the sort $*$ of the calculus of constructions, which is a type in $\square$. So `U` is not small, and @thm:cic-sn gives it no recursor into $\square$. Lean 4.36.0 gives `U.rec` the motive `U → Prop`. A proposition eliminates into every sort only when it has at most one constructor, and each argument of that constructor is a proof or occurs in the indices of the result. The argument `A : Prop` is neither.
:::
