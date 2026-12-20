---
title: Solutions
---

## Check yourself

::: answer chk:tstr-ways
1. Condition 1 says that all closed terms normalize, and with conditions 2 and 3 it gives $\mathrm{Con}_T$ by a proof that Peano arithmetic can check. If $T$ proved condition 1, it would prove $\mathrm{Con}_T$, against @prop:tstr-second-incompleteness. So $S$ must prove more than $T$.
2. Yes, if $S$ interprets Peano arithmetic. The sentence $\neg\mathrm{Con}_T$ says that a derivation exists. Peano arithmetic proves that if this sentence is true, then $S$ proves it, and it proves that $S$ proves $\mathrm{Con}_T$. So it proves that $\neg\mathrm{Con}_T$ makes $S$ inconsistent, which is $\mathrm{Con}_S \to \mathrm{Con}_T$.
:::

::: answer chk:tstr-canonicity
1. In the case of the head $h$: it is not an axiom, since there are none. With an axiom, $h$ can be a constant with no rule, and the term is normal.
2. Yes. One β-step gives the numeral $\underline{3}$, and `tstr -canon` prints `numeral 3`. An axiom stops a computation only when a rule needs its value, as the major premise of a recursor does.
:::

::: answer chk:tstr-set-model
1. Each proposition has the value $\emptyset$ or $\{\emptyset\}$, a set with at most one member. Two proofs of it are members of this set, so they are the same member $\emptyset$.
2. $n = 1$. With $k = 1$ the conditions are $0 \ge 0$ and $1$ divides $n$, so each $n$ works. Over one element there is one function, the identity, and $f^0 = f^1$.
:::

::: answer chk:tstr-strength
1. The constructor `PSet.mk` takes a type `α : Type 0` as an argument. A type `α : Type 0` is a term of `Type 1`, and an inductive type must live in a universe that holds the types of its arguments. So `PSet.{0}` and its quotient `ZFSet.{0}` live in `Type 1`.
2. Part 1 with $n = 3$ builds the model of $\mathrm{CIC}_3$ in $\mathsf{ZFC}_2$, so it uses two inaccessibles $\kappa_0 < \kappa_1$.
:::

::: answer chk:tstr-weak
1. The index of $\mathrm{sup}$ must range over a type. The collection of all types is not a type, since $\mathrm{Type} : \mathrm{Type}$ is inconsistent, so $A$ ranges over the small types in $U$. Then $V$ is a type, but not in $U$.
2. The condition for equality has two parts: each $f\,a$ is equal to some $g\,b$, and each $g\,b$ to some $f\,a$. There is no $a : \bot$ and no $b : \bot$, so both parts hold with no case to check.
:::

::: answer chk:tstr-link-f3
1. In F3, $V_\alpha \subseteq V_\beta$ for $\alpha < \beta$, so a set at a low stage is a member of each higher stage. In Lean each term has one type, so a type `A : Type 0` is not a term of `Type 1`. The map `ULift` makes a copy of it in `Type 1`.
2. Yes. By @prop:tstr-lean-zfc, which is stated, Lean with three universes proves $\mathrm{Con}_{\mathsf{ZFC}_1}$ by an encoding of $\mathsf{ZFC}_1$, and the encoding needs no axiom beyond the three of Lean. The universes of Lean take the place of the inaccessible.
:::

## Solutions

::: solution exr:tstr-two-sets
Write a function $f$ on $X$ as the list $f(0)\,f(1)$. Then $[\![o \to o]\!]$ has the four members $00$, $10$, $01$ and $11$: the constant $0$, the swap, the identity and the constant $1$. The set $[\![o \times o]\!]$ has the four pairs $(0, 0)$, $(0, 1)$, $(1, 0)$ and $(1, 1)$. Then $|[\![(o \to o) \times o]\!]| = 4 \cdot 2 = 8$. The set $[\![o + o]\!]$ has the four members $\mathrm{inl}\,0$, $\mathrm{inl}\,1$, $\mathrm{inr}\,0$ and $\mathrm{inr}\,1$, so $|[\![o \to o + o]\!]| = 4^2 = 16$.
:::

::: solution exr:tstr-stuck-double
The command `tstr -canon 'double (choice Nat (Nonempty.intro Nat 1))'` prints

```text
1  δ double, β, δ Nat.add, β, β  ⇒  Nat.rec.{1} (λ(_ : Nat). Nat) (choice Nat (Nonempty.intro Nat 1)) (λ(k : Nat). λ(ih : Nat). Nat.succ ih) (choice Nat (Nonempty.intro Nat 1))
stuck after 0 succ: choice blocks the reduction
```

Round 1 stops, and it counts no `Nat.succ`. The term `double n` unfolds to `Nat.add n n`, and `Nat.add` recurses on its second argument. Here the second argument is `choice Nat (Nonempty.intro Nat 1)`, the major premise of `Nat.rec`, and its head is the axiom `choice`. In `Nat.add (choice Nat p) 1` of @sec:tstr-canonicity the major premise was the numeral $1$, which gave one `Nat.succ` before the stop.
:::

::: solution exr:tstr-stronger
$\mathsf{PA}_2$ is stronger than Peano arithmetic. As @fig:girsn-strength of Chapter 6 shows, Peano arithmetic proves that the normalization of all terms of System T implies $\mathrm{Con}_{\mathsf{PA}}$. Tait's proof of this normalization (@exr:stlc-tait1967) uses the sets $\mathrm{Red}_A$ for all types $A$ at once, which comprehension gives in $\mathsf{PA}_2$ as one set of pairs. So $\mathsf{PA}_2$ proves $\mathrm{Con}_{\mathsf{PA}}$.

$\mathsf{ZFC}_1$ is stronger than ZFC. By @thm:cum-inaccessible-model, $V_\kappa$ is a model of ZFC for an inaccessible $\kappa$, so $\mathsf{ZFC}_1$ proves $\mathrm{Con}_{\mathsf{ZFC}}$.

Lean is stronger than ZFC, by @prop:tstr-lean-zfc, which is stated.

$\mathrm{CIC}_3$, with the excluded middle and TTDA, encodes $\mathsf{ZFC}_1$ by Theorem 20 of Werner with $n = 1$, which Werner anticipates, so it would be at least as strong as $\mathsf{ZFC}_1$. Carneiro reads the encoding as a proof of $\mathrm{Con}_{\mathsf{ZFC}_1}$ in $\mathrm{CIC}_3$, and this claim makes $\mathrm{CIC}_3$ stronger [@carneiro2019]. Part 1 with $n = 3$ bounds it from above: it is consistent if $\mathsf{ZFC}_2$ is.
:::

::: solution exr:tstr-count-functionals
$|[\![(o \to o) \to o]\!]| = 2^4 = 16$ and $|[\![(o \to o) \to o \to o]\!]| = 4^4 = 256$, which `tstr -card '(o->o)->o'` and `tstr -card '(o->o)->o->o'` print. A closed term of type $N$ has the value of its normal form by @thm:tstr-set-model. By @lem:stlc-closed-normal its normal form is a numeral $\overline{n}$ or $\lambda f{:}o \to o.f$, and the last has the value $f \mapsto f$ of $\overline{1}$. The value of $\overline{n}$ is $f \mapsto f^n$, which is the row $n$ of the table of @sec:tstr-set-model. That table has three different rows: the row of $0$, the rows of the odd numbers, and the rows of the even numbers from $2$. So three of the 256 members are values of closed terms.
:::

::: solution exr:tstr-canonicity-bool
Let $t : \mathrm{Bool}$ be closed. By @thm:cic-sn and @thm:cic-subject-reduction, $t$ reduces to a closed normal term $t' : \mathrm{Bool}$. By the shape lemma in the proof of @thm:tstr-canonicity, $t'$ is a constructor of `Bool` applied to arguments. The constructors $\mathrm{Bool.true}$ and $\mathrm{Bool.false}$ take no arguments, so $t'$ is one of them, and $t \equiv t'$. The two constructors are different normal forms, so by @thm:cic-confluence they are not definitionally equal, and $t$ is equal to exactly one of them.
:::

::: solution exr:tstr-propext-model
The type is a Π-type into a proposition, so by the reading of @sec:tstr-set-model its value is $\{\emptyset\}$ exactly when $[\![(a \leftrightarrow b) \to a = b]\!]$ is not empty for all $a, b \in \{\emptyset, \{\emptyset\}\}$. This inner type is again a Π-type into a proposition, with the value $\{\emptyset\}$ if $[\![a \leftrightarrow b]\!]$ is empty or $[\![a = b]\!]$ is not empty. If $[\![a \leftrightarrow b]\!]$ is not empty, then $a$ and $b$ are both empty or both not empty, so $a = b$ and $[\![a = b]\!] = \{\emptyset\}$. So each inner type has the value $\{\emptyset\}$, and so has the type of `propext`.

For the second type, take $a \in \{\emptyset, \{\emptyset\}\}$. Here $[\![\mathrm{True}]\!] = \{\emptyset\}$ and $[\![\mathrm{False}]\!] = \emptyset$. If $a = \{\emptyset\}$, then $[\![a = \mathrm{True}]\!] = \{\emptyset\}$, and the left side of the disjunction has a member. If $a = \emptyset$, the right side has one. So the disjunction is not empty for each $a$, and the Π-type has the value $\{\emptyset\}$. The proof in the model splits on two cases, which the classical logic of ZFC allows.
:::

::: solution exr:tstr-uip-model
UIP says that for all $A$, all $a, b : A$ and all $p, q : \mathrm{Id}_A(a, b)$, the type $\mathrm{Id}(p, q)$ has a member. In the model, $p$ and $q$ are members of $[\![\mathrm{Id}_A(a, b)]\!] \subseteq \{\emptyset\}$, so $p = q = \emptyset$, and $[\![\mathrm{Id}(p, q)]\!] = \{\emptyset\}$. Each factor of the product has a member, so the product has one. The rules of identity types hold: $\mathrm{refl}_a$ has the value $\emptyset$, and J needs a value only at a member of $\mathrm{Id}_A(a, b)$, where $a = b$ and the proof is $\emptyset$, the value of $\mathrm{refl}_a$. So J takes the value of its argument at $\mathrm{refl}$.

The negation of UIP is the Π-type from UIP into $\bot$. The value of UIP is not empty and $[\![\bot]\!] = \emptyset$, so the negation has the value $\emptyset$, and no closed term has this type. By @thm:idty-hofmann-streicher, UIP has no proof either. So UIP is independent of the rules: neither UIP nor its negation can be proved. A theory may add UIP, as Lean does, or a principle that contradicts it, such as univalence in Chapter 11.
:::

::: solution exr:tstr-separate-k3
With $k = 3$, the conditions are $m \ge 2$ and that $1$, $2$ and $3$ divide $n - m$, that is, $6$ divides $n - m$. With $m < n \le 10$ the pairs are $(2, 8)$, $(3, 9)$ and $(4, 10)$. For the cycle $f : 0 \mapsto 1 \mapsto 2 \mapsto 0$, $f^3$ is the identity, so $f^8 = f^2$. For $g(x) = \min(x + 1, 2)$, $g^2$ sends each point to $2$, and so does $g^8$. In both cases $f^2 = f^8$, as the proposition says.
:::

::: solution exr:tstr-existence
By @thm:cic-sn, $p$ reduces to a closed normal term of the same type. By the shape lemma in the proof of @thm:tstr-canonicity, it is $\mathrm{Exists.intro}\,m\,q$ with $m : \mathrm{Nat}$ and $q : \mathrm{Nat.add}\,m\,m = \underline{6}$. The term $m$ is closed and normal, so it is a numeral $\underline{j}$. The proof $q$ is a closed normal term of type `Eq`, so it is $\mathrm{Eq.refl}$, and its type forces $\mathrm{Nat.add}\,\underline{j}\,\underline{j} \equiv \underline{6}$. By canonicity this holds only for $j = 3$. So the program normalizes $p$ and reads the first argument of `Exists.intro`, which is $\underline{3}$.

The program runs outside the calculus: the recursor of `Exists` eliminates only into `Prop`, so no term of the calculus extracts $m$. With `Classical.choice`, the normal form of $p$ can be stuck at an axiom, as in @prop:tstr-choice-breaks-canonicity: a recursor whose major premise has the axiom at its head. Then it is not $\mathrm{Exists.intro}\,m\,q$, and the program has no witness to read.
:::

::: solution exr:tstr-sound-compute
The test `TestSound` runs `Sound` on each term of `tstr.Terms` with $k = 1, 2, 3$, and checks that each term and its normal form have equal values at each environment. The command `tstr -k 2 -sound` prints the table of @sec:tstr-set-model, and `go test ./F7/tstr/` passes.

At $k = 2$, the terms `2` and `mult 2 2` have the normal forms $\overline{2}$ and $\overline{4}$, which are different, but they get the same value. The proposition predicts this: $m = 2 \ge k - 1 = 1$, and $1$ and $2$ divide $n - m = 2$. The function `Predicted(2, 2, 4)` returns true, and the rows of $2$ and $4$ in the table of `tstr -k 2 -table 5` are equal. The pairs $(2, 16)$ and $(4, 16)$, from the term `2 2 2`, also get equal values, as the rule predicts. The test `TestPredicted` checks the rule against the computed values for $k \le 3$, $m \le 14$ and $n \le 16$.
:::

::: solution exr:tstr-lean-zfset
The two commands print

```text
ZFSet.{u} : Type (u + 1)
Cardinal.IsInaccessible.univ : Cardinal.univ.{u_1, u_2}.IsInaccessible
```

So `ZFSet.{u}` lives in `Type (u + 1)`, one universe above the types `α : Type u` that `PSet.mk` takes as branches. The theorem says that `Cardinal.univ.{u_1, u_2}` is inaccessible. This cardinal is the cardinal of `Cardinal.{u_1}`, lifted to a higher universe. The proof uses the theorem at the levels 0 and 1, and `Cardinal.mk_cardinal`:

```lean
import Mathlib

example : Type 1 := ZFSet.{0}

example : Cardinal.IsInaccessible Cardinal.univ.{0, 1} :=
  Cardinal.IsInaccessible.univ

example : Cardinal.mk Cardinal.{0} = Cardinal.univ.{0, 1} :=
  Cardinal.mk_cardinal
```

Lean 4.36.0 with Mathlib accepts the three examples. In the set model, `Type 0` is $V_{\kappa_0}$, and the cardinals of `Type 0` are the cardinals below $\kappa_0$. So `Cardinal.univ.{0, 1}` is read as $\kappa_0$ of @fig:tstr-universes, a member of `Type 1`, and Lean proves that it is inaccessible.
:::

::: solution exr:tstr-system-t
Let $u$ be a closed normal term of type $\mathbb{N}$, and write $u = h\,a_1 \cdots a_k$ with $h$ not an application. The head $h$ is not a variable, since $u$ is closed. If $h$ is a λ, then $k = 0$ would give an arrow type, and $k > 0$ would give a β-redex. If $h = R_A$, then all its arguments are present, and the last one, $a_3$, is a closed normal term of type $\mathbb{N}$, smaller than $u$. By induction on the size it is $0$ or $S\,n$, so a step of $R_A$ applies to $u$, against normality. So $h$ is $0$, with $k = 0$, or $S$, with $k = 1$ and $a_1$ a closed normal term of type $\mathbb{N}$. By induction, $u$ is a numeral.

Each typed term of System T is strongly normalizing by @exr:stlc-tait1967, and reduction keeps types and closedness. So each closed term of type $\mathbb{N}$ reduces to a numeral. Confluence of System T makes the numeral unique.

For one closed term $t$, Peano arithmetic proves the reducibility of each subterm of $t$, since $t$ has finitely many types and the sets $\mathrm{Red}_A$ for these types are given by fixed formulas. So it proves that $t$ reduces to a numeral. Suppose it proved this for all closed terms at once. Then the function $d$ that sends $i$ to one more than the numeral of $t_i\,\underline{i}$, where $t_i$ is the closed term of type $\mathbb{N} \to \mathbb{N}$ with the code $i$, would be provably total. By @thm:indt-system-t-pa, some $t_j$ defines $d$, and then $d(j)$ is both the numeral of $t_j\,\underline{j}$ and one more than it.
:::

::: solution exr:tstr-set-model-sums
Read $[\![A \times B]\!] = [\![A]\!] \times [\![B]\!]$ and $[\![A + B]\!] = (\{0\} \times [\![A]\!]) \cup (\{1\} \times [\![B]\!])$. The values are $[\![\langle M, N \rangle]\!]\rho = ([\![M]\!]\rho, [\![N]\!]\rho)$, with $[\![\mathrm{fst}\,M]\!]\rho$ and $[\![\mathrm{snd}\,M]\!]\rho$ the first and second component of $[\![M]\!]\rho$, $[\![\mathrm{inl}\,M]\!]\rho = (0, [\![M]\!]\rho)$ and $[\![\mathrm{inr}\,M]\!]\rho = (1, [\![M]\!]\rho)$. For $\mathrm{case}\,M\,\mathrm{of}\,\mathrm{inl}\,x \Rightarrow N_1 \mid \mathrm{inr}\,y \Rightarrow N_2$, the value is $[\![N_1]\!]\rho[x \mapsto a]$ if $[\![M]\!]\rho = (0, a)$, and $[\![N_2]\!]\rho[y \mapsto b]$ if $[\![M]\!]\rho = (1, b)$.

Part 1 extends by the same induction: each new term has its value in the set of its type. The substitution lemma extends by induction too. For the new forms, both sides apply the same operation to the values of the parts, and in a case the bound variables $x$ and $y$ are handled as for λ. The β-rules then hold: $[\![\mathrm{fst}\,\langle M, N \rangle]\!]\rho$ is the first component of $([\![M]\!]\rho, [\![N]\!]\rho)$, which is $[\![M]\!]\rho$, and the same for $\mathrm{snd}$. For a case on $\mathrm{inl}\,M$, the value is $[\![N_1]\!]\rho[x \mapsto [\![M]\!]\rho]$, which by the substitution lemma is $[\![N_1[x := M]]\!]\rho$. The case on $\mathrm{inr}\,M$ is the same. A step inside a term keeps the value, as in the proof of the theorem.
:::

::: solution exr:tstr-em-model
Take $p \in \{\emptyset, \{\emptyset\}\}$. If $p = \{\emptyset\}$, the left side of $p \vee \neg p$ has the member $\emptyset$. If $p = \emptyset$, then $\neg p$ is the Π-type $p \to \bot$ into a proposition over the empty set $[\![p]\!]$, so its value is $\{\emptyset\}$, and the right side has a member. So $p \vee \neg p$ is not empty for each $p$, and the Π-type has the value $\{\emptyset\}$.

This agrees with Diaconescu's theorem. By @thm:lkern-diaconescu, `propext`, `Classical.choice` and function extensionality prove the excluded middle. The first two hold in the model by @prop:tstr-axioms-sound, and function extensionality holds since functions are read as set functions. A sound model of the axioms must then also validate the excluded middle. The direct proof uses the case split on $p$, which is classical logic in ZFC.
:::

::: solution exr:tstr-quot-stuck
The term has the type `Nat`, since the motive `fun _ _ => Nat` is constant, and it is closed. An ι-step on `Eq.rec` needs the major premise `h` to reduce to `Eq.refl`. The head of `h` is `Quot.sound`, an axiom with no rule of reduction, so `h` does not reduce to `Eq.refl`. Lean also accepts the ι-step when the two indices are definitionally equal, that is, when `Quot.mk r true ≡ Quot.mk r false`. `Quot.mk` has no rule of reduction, so these two terms are equal only if `true ≡ false`. They are different constructors of `Bool`, so they are not equal by part 1 of @thm:cic-confluence. So the term is stuck with `Eq.rec` at its head, and as in the proof of @prop:tstr-choice-breaks-canonicity, it has no common reduct with a numeral.

In Lean 4.36.0, with the term named `q`, `#reduce q` prints `h ▸ 5`, and `#print axioms q` lists `[Quot.sound]`. The proof `rfl` of `q = 5` fails with a type mismatch, and `decide` gets stuck at `q.beq 5`. As in @sec:tstr-canonicity, the proposition is still true:

```lean
def r : Bool → Bool → Prop := fun _ _ => True

theorem h : Quot.mk r true = Quot.mk r false := Quot.sound trivial

def q : Nat := @Eq.rec (Quot r) (Quot.mk r true) (fun _ _ => Nat) 5 (Quot.mk r false) h

example : q = 5 := by simp [q]
```
:::

::: solution exr:tstr-infinite-faithful
Let $x_0, x_1, x_2, \ldots$ be different members of $X$, which exist since $X$ is infinite. Let $f(x_i) = x_{i+1}$ for each $i$, and $f(x) = x$ for the other members. Then $f^m(x_0) = x_m$ and $f^n(x_0) = x_n$, and $x_m \ne x_n$ for $m \ne n$. So the values $f \mapsto f^m$ and $f \mapsto f^n$ differ at $f$.

If two closed terms of type $N$ are βη-equal, they have the same value over each $X$ by @thm:tstr-set-model. For the converse, by @lem:stlc-closed-normal each closed term of type $N$ is β-equal to a numeral $\overline{n}$ or to $\lambda f{:}o \to o.f$, and the last is the η-reduct of $\overline{1}$. So each term is βη-equal to a numeral. Let the two terms be βη-equal to $\overline{m}$ and $\overline{n}$ with $m < n$. Over a set of $k = m + 2$ members, $m < k - 1$, so by @prop:tstr-finite-model the two values differ. So terms with the same value over each finite $X$ are βη-equal.
:::

::: solution exr:tstr-werner1997
Define $x \approx y$ by recursion on $x$, and inside it by recursion on $y$: for $x = \mathrm{sup}\,A\,f$ and $y = \mathrm{sup}\,B\,g$,
$$ x \approx y \;:=\; (\forall a{:}A.\ \exists b{:}B.\ f\,a \approx g\,b) \wedge (\forall b{:}B.\ \exists a{:}A.\ f\,a \approx g\,b) , \qquad z \in \mathrm{sup}\,B\,g \;:=\; \exists b{:}B.\ z \approx g\,b . $$
Reflexivity, by induction on $x$: for each $a$, take $b = a$, and $f\,a \approx f\,a$ by the induction hypothesis. Symmetry, by induction on $x$ for all $y$: the definition with $x$ and $y$ swapped swaps its two parts, and the induction hypothesis turns $f\,a \approx g\,b$ into $g\,b \approx f\,a$. Transitivity, by induction on $x$ for all $y$ and $z$: let $x \approx y$, $y \approx z$ and $z = \mathrm{sup}\,C\,h$. For $a : A$ there is $b$ with $f\,a \approx g\,b$ and then $c$ with $g\,b \approx h\,c$, so $f\,a \approx h\,c$ by the induction hypothesis on $f\,a$. The other part is the same. With transitivity and symmetry, $z \approx z'$ and $z \in y$ give $z' \in y$.

Extensionality: let $z \in x \leftrightarrow z \in y$ for all $z$, with $x = \mathrm{sup}\,A\,f$ and $y = \mathrm{sup}\,B\,g$. For $a : A$, $f\,a \in x$ by reflexivity, so $f\,a \in y$, which gives $b$ with $f\,a \approx g\,b$. The other part is the same, so $x \approx y$. The empty set is $\mathrm{sup}\,\bot\,e$, with $e$ the function from the empty type, and $z \in \mathrm{sup}\,\bot\,e$ asks for a member of $\bot$, so it never holds. For pairing, given $x$ and $y$, let $p = \mathrm{sup}\,\mathrm{Bool}\,g$ with $g\,\mathrm{true} = x$ and $g\,\mathrm{false} = y$. Then $z \in p$ holds exactly when $z \approx x$ or $z \approx y$.
:::

::: solution exr:tstr-aczel1978
Define the successor $s(x)$ of $x = \mathrm{sup}\,A\,f$ as $\mathrm{sup}\,(A + 1)\,f'$, with $f'\,(\mathrm{inl}\,a) = f\,a$ and $f'\,(\mathrm{inr}\,\ast) = x$. Its members are the members of $x$ and $x$ itself, so $s(x) = x \cup \{x\}$. Equal sets have equal successors: if $x \approx y$ with $y = \mathrm{sup}\,B\,g$, then each branch $\mathrm{inl}\,a$ of $s(x)$ matches a branch $\mathrm{inl}\,b$ of $s(y)$ by $x \approx y$, and the branch $\mathrm{inr}\,\ast$ matches $\mathrm{inr}\,\ast$, since $x \approx y$. The other direction is the same. Then $\mathrm{en}\,0 = \mathrm{sup}\,\bot\,e$ and $\mathrm{en}\,(n + 1) = s(\mathrm{en}\,n)$, by the recursor of `Nat` into $V$.

For $\emptyset \in \omega$, take the branch $0$: $\emptyset \approx \mathrm{en}\,0$ by reflexivity. Let $x \in \omega$, so $x \approx \mathrm{en}\,n$ for some $n$. Then $s(x) \approx s(\mathrm{en}\,n) = \mathrm{en}\,(n + 1)$, so $s(x) \in \omega$ by the branch $n + 1$.

The proof uses $\mathrm{Nat} : U$ in the definition of $\omega$, since $\mathrm{sup}$ takes a type of $U$ as its type of branches. It also uses $\bot : U$ for the empty set and that $U$ is closed under $A + 1$ for the successor.
:::
