---
title: "Candidates in Lean"
---

The definition of a candidate quantifies over terms, and the interpretation of $\forall X.A$ quantifies over all candidates. In Lean, a set of terms is a predicate `R : T → Prop`, and the quantifier over all candidates is a term of the form `∀ R : T → Prop, ...`. This section writes the conditions in Lean and shows where the impredicativity of `Prop` (@sec:sysf-impredicative) carries the proof.

The code below works for any type `T` of terms with a one-step reduction `Step` and a predicate `Neutral`. SN is an inductive predicate: a term is in SN when all its one-step reducts are, which is the form of the proof of CR3 in @prop:girsn-sn-candidate. A candidate is a structure with one field for each condition.

```lean
namespace Girsn
universe u
variable {T : Type u} (Step : T → T → Prop) (Neutral : T → Prop)

inductive SN : T → Prop where
  | intro {m : T} : (∀ n, Step m n → SN n) → SN m

structure Candidate (R : T → Prop) : Prop where
  cr1 : ∀ m, R m → SN Step m
  cr2 : ∀ m n, R m → Step m n → R n
  cr3 : ∀ m, Neutral m → (∀ n, Step m n → R n) → R m

theorem sn_candidate : Candidate Step Neutral (SN Step) where
  cr1 := fun _ h => h
  cr2 := fun _ _ h hs => match h with | .intro k => k _ hs
  cr3 := fun _ _ k => .intro k
```

The intersection of @prop:girsn-forall is the clause for $\forall X.A$ of @def:girsn-interpretation, with `F R` the interpretation of $A$ when $X$ is read as `R`:

```lean
def Inter (F : (T → Prop) → T → Prop) : T → Prop :=
  fun m => ∀ R, Candidate Step Neutral R → F R m

theorem inter_candidate (F : (T → Prop) → T → Prop)
    (hF : ∀ R, Candidate Step Neutral R → Candidate Step Neutral (F R)) :
    Candidate Step Neutral (Inter Step Neutral F) where
  cr1 := fun m h => (hF _ (sn_candidate Step Neutral)).cr1 m (h _ (sn_candidate Step Neutral))
  cr2 := fun m n h hs R hR => (hF R hR).cr2 m n (h R hR) hs
  cr3 := fun m hn k R hR => (hF R hR).cr3 m hn (fun n hs => k n hs R hR)
end Girsn
```

The proof of `cr1` uses the candidate SN, as the proof of @thm:girsn-candidates does: the family must have a member. With Lean 4.36.0 the file checks, and `#print axioms Girsn.inter_candidate` reports that it does not depend on any axioms.

The type of `Inter` shows the impredicativity. `#check @Girsn.Inter` gives

```text
{T : Type u_1} → (T → T → Prop) → (T → Prop) → ((T → Prop) → T → Prop) → T → Prop
```

The value `Inter Step Neutral F m` quantifies over all `R : T → Prop`, a type in `Type u`, and it is still a `Prop`. So `Inter Step Neutral F` is again a predicate `T → Prop`, one of the `R` over which it quantifies, and a later proof can feed it to `hF`. This is the step of the case ${\forall}\mathrm{E}$ in @thm:girsn-adequacy, where the candidate $[\![C]\!]\rho$ may be built by the same intersection. With sets of terms of the sort `Type` the same definition leaves the universe:

```lean
def InterT (F : (Nat → Type) → Nat → Type) (m : Nat) := ∀ R : Nat → Type, F R m
#check @InterT   -- ((Nat → Type) → Nat → Type) → Nat → Type 1
```

The result is in `Type 1`, so `InterT F` is not one of the `R : Nat → Type` and cannot be passed back to `F`. A predicative theory, with a hierarchy of universes and no impredicative sort, cannot state the interpretation of $\forall X.A$ in this form. The full proof of @thm:girsn-girard in Lean adds the terms of System F with de Bruijn indices, the substitution lemmas, and the induction of @thm:girsn-adequacy, and @exr:girsn-lean-cr2 starts it.
