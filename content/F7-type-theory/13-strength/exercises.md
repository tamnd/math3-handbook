---
title: Exercises
---

::: exercise exr:tstr-two-sets {level=1}
Let $X = \{0, 1\}$. List the members of $[\![o \to o]\!]$ and of $[\![o \times o]\!]$, and count the members of $[\![(o \to o) \times o]\!]$ and of $[\![o \to o + o]\!]$ (@sec:tstr-set-model).
:::

::: exercise exr:tstr-stuck-double {level=1}
Run @alg:tstr-canonical by hand on `double (choice Nat (Nonempty.intro Nat 1))`. Which round stops, how many `Nat.succ` does it count, and which constant blocks it?
:::

::: exercise exr:tstr-stronger {level=1}
For each pair, say which theory is stronger, or that they are equiconsistent. Name the result that you use. The pairs are Peano arithmetic and $\mathsf{PA}_2$; ZFC and $\mathsf{ZFC}_1$; ZFC and Lean; $\mathsf{ZFC}_1$ and $\mathrm{CIC}_3$.
:::

::: exercise exr:tstr-count-functionals {level=2}
Over $X = \{0, 1\}$, count the members of $[\![(o \to o) \to o]\!]$ and of $[\![(o \to o) \to o \to o]\!]$. How many of the 256 members of the second set are values of closed terms of type $N$ of Chapter 2? Check the counts with `tstr -card`.
:::

::: exercise exr:tstr-canonicity-bool {level=2}
Prove canonicity for `Bool` in the calculus of @thm:cic-sn with no axioms: each closed term $t : \mathrm{Bool}$ is definitionally equal to exactly one of $\mathrm{Bool.true}$ and $\mathrm{Bool.false}$.
:::

::: exercise exr:tstr-propext-model {level=2}
Show that the type `∀ a b : Prop, (a ↔ b) → a = b` of `propext` has the value $\{\emptyset\}$ in the set model. Then show that `∀ a : Prop, a = True ∨ a = False` has a member in the model too.
:::

::: exercise exr:tstr-uip-model {level=2}
Take Martin-Löf type theory with identity types in `Type`, with no proof irrelevance, as in Chapter 11. In its set model, read $\mathrm{Id}_A(a, b)$ as $\{\emptyset\}$ if $a = b$ and as $\emptyset$ otherwise. Show that UIP has a member in this model, and conclude that the negation of UIP has no proof. With @thm:idty-hofmann-streicher, what does this say about UIP?
:::

::: exercise exr:tstr-separate-k3 {level=2}
By @prop:tstr-finite-model, over $X = \{0, 1, 2\}$, which pairs of numerals $\overline{m}, \overline{n}$ with $m < n \le 10$ have the same value? For $\overline{2}$ and $\overline{8}$, check the rule on the cycle of length 3 and on the function $x \mapsto \min(x + 1, 2)$.
:::

::: exercise exr:tstr-existence {level=2}
In the calculus of @thm:cic-sn with `Exists` and `Eq`, let $p$ be a closed proof of $\exists n : \mathrm{Nat},\ \mathrm{Nat.add}\,n\,n = \underline{6}$. Explain how a program finds the witness, and what it is. Why does this fail for a proof that uses `Classical.choice`?
:::

::: exercise exr:tstr-sound-compute {level=2 compute=true}
Run the finite set model on every typed term of Chapter 2 in `tstr.Terms`, with $k = 1, 2, 3$, and check that each term and its normal form get equal values. Then find two terms with different normal forms that get the same value at $k = 2$, and check that @prop:tstr-finite-model predicts it.
:::

::: exercise exr:tstr-lean-zfset {level=2 lean=true}
In Lean with Mathlib, run `#check ZFSet` and `#check @Cardinal.IsInaccessible.univ`. Read the universe levels in the output: in which universe does `ZFSet.{u}` live, and which cardinal does the theorem say is inaccessible? Prove with Mathlib that `Cardinal.univ.{0, 1}` is inaccessible and is the cardinal of `Cardinal.{0}`, and relate it to $\kappa_0$ of @fig:tstr-universes.
:::

::: lean exr:tstr-lean-zfset
:::

::: exercise exr:tstr-system-t {level=3}
In Gödel's System T of @exr:stlc-tait1967, prove that each closed normal term of type $\mathbb{N}$ is a numeral $S(\cdots(S\,0))$. With the normalization of System T, deduce canonicity for System T. Then explain why Peano arithmetic proves, for each closed term of type $\mathbb{N}$, that it reduces to a numeral, but does not prove this for all closed terms at once (@thm:indt-system-t-pa).
:::

::: exercise exr:tstr-set-model-sums {level=3}
Extend @thm:tstr-set-model to products and sums. Define the values of $\langle M, N \rangle$, $\mathrm{fst}\,M$, $\mathrm{snd}\,M$, $\mathrm{inl}\,M$, $\mathrm{inr}\,M$ and $\mathrm{case}$, and prove that each β-rule keeps the value.
:::

::: exercise exr:tstr-em-model {level=3}
Show directly that `∀ p : Prop, p ∨ ¬p` has a member in the set model, with no use of @prop:tstr-axioms-sound. Explain why this agrees with Diaconescu's theorem (@thm:lkern-diaconescu) and the axioms of the model.
:::

::: exercise exr:tstr-quot-stuck {level=3}
Let `r : Bool → Bool → Prop` be the relation that holds of all pairs, and `h := Quot.sound (r := r) trivial : Quot.mk r true = Quot.mk r false`. Show that `@Eq.rec _ (Quot.mk r true) (fun _ _ => Nat) 5 _ h` is a closed term of type `Nat` that is not definitionally equal to a numeral, as in @prop:tstr-choice-breaks-canonicity.
:::

::: exercise exr:tstr-infinite-faithful {level=3}
Show that in the model over an infinite set $X$, different numerals $\overline{m} \ne \overline{n}$ have different values. Then show with @prop:tstr-finite-model that two closed terms of type $N$ have the same value over every finite $X$ if and only if they are βη-equal.
:::

::: exercise exr:tstr-werner1997 {level=4 source=werner1997}
Werner encodes a set as a term of the inductive type `Set` with the one constructor `sup : Π(A : Type). (A → Set) → Set`. Define equality and membership on `Set` as in @sec:tstr-weak, prove that equality is an equivalence relation, and prove the axioms of extensionality, the empty set and pairing for this encoding.
:::

::: exercise exr:tstr-aczel1978 {level=4 source=aczel1978}
In Aczel's interpretation, let $\mathrm{en}\,0 = \emptyset$ and $\mathrm{en}\,(n + 1) = \mathrm{en}\,n \cup \{\mathrm{en}\,n\}$, and let $\omega = \mathrm{sup}\,\mathrm{Nat}\,\mathrm{en}$. Prove that $\omega$ satisfies the axiom of infinity: $\emptyset \in \omega$, and $x \cup \{x\} \in \omega$ for each $x \in \omega$. Where does the proof use that `Nat` is in the universe $U$?
:::
